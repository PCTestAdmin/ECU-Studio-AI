"""Published release files for our own CI and release checks: fetched once, cached by version and SHA-256, logged.

Why (docs/DOWNLOAD_STATISTICS.md): every download of a release file raises GitHub's public download counter. The
installer, update and rollback tests need older published versions; until 1.21.0 every test job downloaded them
again, so most of the public package downloads were our own tests.

Rules of this tool (stdlib only; used by .github/workflows/*.yml and locally):
- Release metadata (asset list, sizes and the SHA-256 digest GitHub computed when the file was uploaded) comes from
  the API. That never counts as a download.
- ``fetch`` keeps one verified copy per file in a cache folder ``<cache>/<tag>/<sha256>/<name>``. A cached file is
  used only if size and SHA-256 equal GitHub's digest, and a package also equals the hash in its published '.sha256'
  file. Anything else (damaged, incomplete, other version) is discarded and, unless ``--offline``, fetched again.
  ``--offline`` never downloads: test jobs use it on the copy the fetch job handed over.
- One writer per file: parallel local runs wait for the first download instead of repeating it.
- Every action is appended to a ledger (JSON lines): our own automated downloads, cache hits, discarded entries and
  failures, with version, file name, workflow and reason. Only our own processes are recorded; nothing about users.

Commands:
  key        --tag TAG --pattern P...                cache key bound to the files' SHA-256 (for actions/cache)
  fetch      --tag TAG --pattern P... --cache DIR [--dest DIR] [--offline] [--ledger FILE] [--purpose TEXT]
  verify-published --tag TAG --dist DIR              published files equal the built ones (digest, no download)
  offer      --src OLD_SRC --tag TAG --dist DIR      update offer of an older version's own update logic (API only)
  validate-download --tag TAG --dist DIR [--ledger FILE] [--purpose TEXT]
                                                     the ONE controlled public download of setup.exe + ZIP of a new
                                                     release, compared with the build (logged as validation-download)
  cache-check --tag TAG --pattern P... --cache DIR   offline test jobs refuse a damaged, foreign or missing cache copy
  snapshot   [--exclude TAG] --out FILE              comparable state of all other releases (API only)
  stats      [--json FILE] [--markdown FILE]         package downloads (setup.exe + Windows ZIP) per release
  summary    LEDGER... [--markdown FILE]             counts per file and event of one or more ledgers
"""
from __future__ import annotations

import argparse
import contextlib
import fnmatch
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPOSITORY = 'PCTestAdmin/ECU-Studio-AI'
API = 'https://api.github.com/repos/{repo}/releases'
# Isolated test environment only (tests/test_release_publish_simulation.py): a fake GitHub on this machine.
_SANDBOX = os.environ.get('ECU_RELEASE_SANDBOX_API', '')
if _SANDBOX.startswith(('http://127.0.0.1:', 'http://localhost:')):
    API = _SANDBOX.rstrip('/') + '/repos/{repo}/releases'
KEY_VERSION = 'v1'
LOCK_TIMEOUT = 600.0         # a parallel local run waits this long for another one's download
STALE_LOCK = 1800.0          # a lock older than this is left over from a crashed run
CHUNK = 1 << 20


class AssetError(RuntimeError):
    """The file cannot be used (missing, not verifiable, wrong bytes, offline without a valid copy)."""


def kind(name: str) -> str:
    """'package' (installer or portable ZIP, what users install), 'checksum', 'signature' or 'other'."""
    if name.endswith('-setup.exe') or name.endswith('-windows-x64.zip'):
        return 'package'
    if name.endswith('.sha256'):
        return 'checksum'
    if name.endswith('.sig'):
        return 'signature'
    return 'other'


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(CHUNK), b''):
            h.update(block)
    return h.hexdigest()


def _opener(token: str | None):
    """Request function: (url, accept) -> response. Token only for api.github.com (rate limit in CI)."""
    def open_url(url: str, accept: str):
        headers = {'Accept': accept, 'User-Agent': 'ECU-Studio-AI-release-checks'}
        if token and url.startswith('https://api.github.com/'):
            headers['Authorization'] = f'Bearer {token}'
        return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120)
    return open_url


def release(tag: str, repo: str = REPOSITORY, opener=None) -> dict:
    """Release metadata from the API (no download is counted)."""
    opener = opener or _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN'))
    with opener(API.format(repo=repo) + f'/tags/{tag}', 'application/vnd.github+json') as response:
        return json.loads(response.read().decode('utf-8'))


def all_releases(repo: str = REPOSITORY, opener=None) -> list[dict]:
    opener = opener or _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN'))
    out, page = [], 1
    while True:
        with opener(API.format(repo=repo) + f'?per_page=100&page={page}', 'application/vnd.github+json') as response:
            batch = json.loads(response.read().decode('utf-8'))
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def digest(asset: dict) -> str:
    value = asset.get('digest') or ''
    if not value.startswith('sha256:') or len(value) != 71:
        raise AssetError(f'Keine SHA-256-Prüfsumme von GitHub für {asset.get("name")}: nicht prüfbar')
    return value[7:].lower()


def select(assets: list[dict], patterns: list[str]) -> list[dict]:
    """Assets matching the patterns; a package always brings its '.sha256' file (needed for the check)."""
    by_name = {a['name']: a for a in assets}
    names = {a['name'] for a in assets if any(fnmatch.fnmatch(a['name'], p) for p in patterns)}
    for name in list(names):
        if kind(name) == 'package':
            if name + '.sha256' not in by_name:
                raise AssetError(f'Prüfsummendatei fehlt im Release: {name}.sha256')
            names.add(name + '.sha256')
    if not names:
        raise AssetError(f'Keine Datei passt zu {patterns}')
    # checksum files first: a package is checked against the published '.sha256' as well
    return sorted((by_name[n] for n in names), key=lambda a: (kind(a['name']) != 'checksum', a['name']))


def cache_key(tag: str, assets: list[dict]) -> str:
    """Key for actions/cache: changes whenever a file of the selection has different bytes."""
    material = '\n'.join(f'{a["name"]}={digest(a)}' for a in sorted(assets, key=lambda a: a['name']))
    return f'release-assets-{KEY_VERSION}-{tag}-{hashlib.sha256(material.encode()).hexdigest()[:16]}'


class Ledger:
    """JSON lines of our own automated actions (download, cache hit, discarded cache entry, failure)."""

    def __init__(self, path: Path | None, purpose: str, repo: str = REPOSITORY):
        self.path, self.purpose, self.repo = path, purpose, repo

    def add(self, tag: str, asset: dict, event: str, detail: str = '') -> dict:
        entry = {'time': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'repository': self.repo,
                 'tag': tag, 'asset': asset['name'], 'kind': kind(asset['name']), 'event': event,
                 'bytes': asset.get('size', 0) if event in ('download', 'validation-download') else 0,
                 'workflow': os.environ.get('GITHUB_WORKFLOW', 'local'), 'job': os.environ.get('GITHUB_JOB', ''),
                 'run': os.environ.get('GITHUB_RUN_ID', ''), 'purpose': self.purpose}
        if detail:
            entry['detail'] = detail
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.path, 'a', encoding='utf-8') as f:
                f.write(json.dumps(entry, ensure_ascii=False) + '\n')
        return entry


@contextlib.contextmanager
def _lock(target: Path):
    lock = target.with_name(target.name + '.lock')
    deadline = time.monotonic() + LOCK_TIMEOUT
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except PermissionError:
            # Windows: a lock file another job is just deleting ("delete pending") refuses access instead of
            # existing; that is a busy lock too. Elsewhere it is a real permission problem.
            if os.name != 'nt':
                raise
            if time.monotonic() > deadline:
                raise AssetError(f'Cache-Eintrag wird von einem anderen Lauf geschrieben: {lock}') from None
            time.sleep(0.05)
        except FileExistsError:
            with contextlib.suppress(OSError):
                if time.time() - lock.stat().st_mtime > STALE_LOCK:
                    lock.unlink(missing_ok=True)
                    continue
            if time.monotonic() > deadline:
                raise AssetError(f'Cache-Eintrag wird von einem anderen Lauf geschrieben: {lock}') from None
            time.sleep(0.2)
    try:
        os.close(fd)
        yield
    finally:
        lock.unlink(missing_ok=True)


def _valid(path: Path, asset: dict, expected: str) -> bool:
    try:
        return path.stat().st_size == asset.get('size', path.stat().st_size) and sha256_file(path) == expected
    except OSError:
        return False


def _download(url: str, target: Path, asset: dict, expected: str, opener) -> None:
    """Download into a temporary file next to the target; only verified bytes replace it."""
    fd, name = tempfile.mkstemp(prefix='.' + target.name + '.', suffix='.part', dir=target.parent)
    tmp = Path(name)
    try:
        h, size = hashlib.sha256(), 0
        with os.fdopen(fd, 'wb') as out, opener(url, 'application/octet-stream') as response:
            for block in iter(lambda: response.read(CHUNK), b''):
                out.write(block)
                h.update(block)
                size += len(block)
        if size != asset.get('size', size) or h.hexdigest() != expected:
            raise AssetError(f'Heruntergeladene Datei stimmt nicht mit GitHubs Prüfsumme überein: {asset["name"]}')
        os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)


def fetch(tag: str, patterns: list[str], cache: Path, dest: Path | None = None, *, offline: bool = False,
          ledger: Ledger | None = None, repo: str = REPOSITORY, opener=None, meta: dict | None = None) -> dict:
    """Verified files of a published release; returns {name: sha256}. Downloads only what no valid copy covers."""
    opener = opener or _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN'))
    ledger = ledger or Ledger(None, '')
    meta = meta or release(tag, repo, opener)
    if meta.get('draft') or meta.get('tag_name') != tag:
        raise AssetError(f'Kein veröffentlichtes Release {tag}')
    chosen = select(meta.get('assets', []), patterns)
    expected_all = {a['name']: digest(a) for a in chosen}      # every file verifiable, before anything is fetched
    result, published, targets = {}, {}, {}
    for asset in chosen:
        expected = expected_all[asset['name']]
        target = Path(cache) / tag / expected / asset['name']
        target.parent.mkdir(parents=True, exist_ok=True)
        with _lock(target):
            if target.exists() and _valid(target, asset, expected):
                ledger.add(tag, asset, 'cache-hit')
            else:
                if target.exists():
                    target.unlink()
                    ledger.add(tag, asset, 'cache-discarded', 'Größe oder SHA-256 falsch')
                if offline:
                    ledger.add(tag, asset, 'cache-missing')
                    raise AssetError(f'Keine gültige Kopie von {asset["name"]} ({tag}) und kein Download erlaubt')
                try:
                    _download(asset['browser_download_url'], target, asset, expected, opener)
                except Exception as exc:
                    ledger.add(tag, asset, 'download-failed', str(exc)[:300])
                    raise
                ledger.add(tag, asset, 'download')
        if kind(asset['name']) == 'checksum':
            published[asset['name'][:-len('.sha256')]] = target.read_text(encoding='ascii').split()[0].lower()
        elif kind(asset['name']) == 'package' and published.get(asset['name']) != expected:
            raise AssetError(f'{asset["name"]}: veröffentlichte .sha256-Datei und GitHubs Prüfsumme widersprechen sich')
        result[asset['name']] = expected
        targets[asset['name']] = target
    if dest:                                                     # only after every file passed its checks
        Path(dest).mkdir(parents=True, exist_ok=True)
        for name, target in targets.items():
            shutil.copyfile(target, Path(dest) / name)
    return result


def verify_published(tag: str, dist: Path, *, repo: str = REPOSITORY, opener=None, meta: dict | None = None) -> list[str]:
    """The release's files equal the built ones, compared by GitHub's digest and size: nothing is downloaded."""
    meta = meta or release(tag, repo, opener)
    published = {a['name']: a for a in meta.get('assets', [])}
    local = {p.name: p for p in Path(dist).iterdir()
             if p.is_file() and (p.name in published or kind(p.name) != 'other')}
    lines, problems = [], []
    for name in sorted(set(published) | set(local)):
        if name not in local:
            problems.append(f'{name}: veröffentlicht, aber nicht gebaut')
        elif name not in published:
            problems.append(f'{name}: gebaut, aber nicht veröffentlicht')
        else:
            a, p = published[name], local[name]
            ok = a.get('size') == p.stat().st_size and digest(a) == sha256_file(p)
            (lines if ok else problems).append(f'{name}: {"gleich" if ok else "ABWEICHUNG"} ({digest(a)[:16]}…)')
    if problems:
        raise AssetError('Veröffentlichte Dateien weichen ab: ' + '; '.join(problems))
    return lines


def snapshot(releases: list[dict], exclude: str = '') -> list[dict]:
    """Comparable state of all releases except `exclude`: flags, title and files (name, size, digest, upload time).
    Taken before and after publishing; any difference means another release was touched."""
    out = []
    for r in releases:
        if r.get('tag_name') == exclude:
            continue
        out.append({'tag': r.get('tag_name'), 'prerelease': r.get('prerelease'), 'draft': r.get('draft'),
                    'name': r.get('name'),
                    'assets': sorted(({'name': a.get('name'), 'size': a.get('size'), 'digest': a.get('digest'),
                                       'updated_at': a.get('updated_at')} for a in r.get('assets', [])),
                                     key=lambda a: a['name'])})
    return sorted(out, key=lambda r: r['tag'] or '')


def validate_download(tag: str, dist: Path, *, ledger: Ledger | None = None, repo: str = REPOSITORY,
                      opener=None, meta: dict | None = None) -> list[str]:
    """The ONE controlled download per new release: setup.exe and ZIP through the public download path, exactly as
    a user gets them (no token), compared with the built files and GitHub's digest. Logged as 'validation-download';
    nothing is kept. Checksum files are not downloaded (their digests are compared by verify_published)."""
    opener = opener or _opener(None)
    ledger = ledger or Ledger(None, '')
    meta = meta or release(tag, repo, _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')))
    packages = [a for a in meta.get('assets', []) if kind(a['name']) == 'package']
    if (len(packages) != 2 or sum(a['name'].endswith('-setup.exe') for a in packages) != 1
            or sum(a['name'].endswith('-windows-x64.zip') for a in packages) != 1):
        raise AssetError(f'{tag}: erwartet genau Setup und ZIP, gefunden {[a["name"] for a in packages]}')
    lines = []
    for asset in sorted(packages, key=lambda a: a['name']):
        local = Path(dist) / asset['name']
        if not local.is_file():
            raise AssetError(f'{asset["name"]}: nicht gebaut')
        h, size = hashlib.sha256(), 0
        try:
            with opener(asset['browser_download_url'], 'application/octet-stream') as response:
                for block in iter(lambda: response.read(CHUNK), b''):
                    h.update(block)
                    size += len(block)
        except Exception as exc:
            ledger.add(tag, asset, 'download-failed', f'Validierungsdownload: {exc}'[:300])
            raise AssetError(f'Validierungsdownload {asset["name"]} fehlgeschlagen: {exc}') from exc
        entry = ledger.add(tag, asset, 'validation-download')
        if not (size == local.stat().st_size and h.hexdigest() == sha256_file(local) == digest(asset)):
            raise AssetError(f'{asset["name"]}: über den öffentlichen Downloadweg geladene Datei weicht vom Build ab')
        lines.append(f'{asset["name"]}: öffentlicher Download = Build = GitHub-Digest ({h.hexdigest()[:16]}…, '
                     f'{size} Bytes, {entry["time"]})')
    return lines


class _NoDownloads:
    """Opener for checks that must never download: metadata passes, any file request is refused and counted."""

    def __init__(self, opener):
        self.opener, self.refused = opener, []

    def __call__(self, url: str, accept: str):
        if accept == 'application/octet-stream':
            self.refused.append(url)
            raise AssetError(f'Download in einer Prüfung ohne Download verlangt: {url}')
        return self.opener(url, accept)


def cache_check(tag: str, patterns: list[str], cache: Path, *, repo: str = REPOSITORY, opener=None) -> list[str]:
    """How the offline test jobs react to an intact, damaged, foreign, expired or unavailable cache, checked on a
    temporary COPY of a verified cache entry. No file is downloaded (enforced): a bad copy must be refused, never
    replaced by a silent download. Returns one line per scenario; raises if any scenario behaves wrongly."""
    guard = _NoDownloads(opener or _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')))
    meta = release(tag, repo, guard)
    chosen = select(meta.get('assets', []), patterns)
    package = next(a for a in chosen if kind(a['name']) == 'package')
    lines, problems = [], []
    with tempfile.TemporaryDirectory() as tmp:
        def scenario(label: str, damage, must_pass: bool):
            work = Path(tmp) / str(len(lines) + len(problems))
            src = Path(cache) / tag
            if src.is_dir():
                shutil.copytree(src, work / tag)
            if damage:
                damage(work / tag / digest(package) / package['name'], work)
            try:
                fetch(tag, patterns, work, offline=True, repo=repo, opener=guard, meta=meta)
                passed = True
            except AssetError:
                passed = False
            ok = passed is must_pass
            (lines if ok else problems).append(f'{label}: {"verwendet" if passed else "abgelehnt"}'
                                               f'{"" if ok else " – FALSCH"}')

        def truncate(path, _work):
            path.write_bytes(path.read_bytes()[: max(1, path.stat().st_size // 2)])

        def foreign(path, _work):
            data = bytearray(path.read_bytes())
            data[len(data) // 2] ^= 0xFF
            path.write_bytes(bytes(data))

        def expired(_path, work):
            shutil.rmtree(work / tag, ignore_errors=True)

        scenario('intakt', None, True)
        if problems:
            raise AssetError(f'Cache-Eintrag {tag} in {cache} ist nicht intakt – Szenarien nicht prüfbar')
        scenario('beschädigt (abgeschnitten)', truncate, False)
        scenario('fremd (gleiche Größe, andere Bytes)', foreign, False)
        scenario('abgelaufen/nicht verfügbar (leer)', expired, False)
    if guard.refused:
        problems.append(f'Download verlangt: {guard.refused}')
    if problems:
        raise AssetError('Cache-Szenarien: ' + '; '.join(problems))
    return lines


OFFER_SNIPPET = r'''
import inspect, json, sys
sys.path.insert(0, sys.argv[1])
from ecu_studio import __version__
from ecu_studio.core import updates as U
kw = {'channel': 'stable'} if 'channel' in inspect.signature(U.fetch_latest).parameters else {}
r = U.fetch_latest(**kw)
out = {'installed': __version__, 'latest': r.version if r else None,
       'offered': bool(U.update_available(__version__, r))}
if r:
    out['archive'] = [r.archive.name, r.archive.api_digest]
    inst = getattr(r, 'installer', None)
    out['installer'] = [inst.name, inst.api_digest] if inst else None
print(json.dumps(out))
'''


def offer_check(src: Path, tag: str, dist: Path, *, python: str = sys.executable) -> dict:
    """What the update logic of an installed older version (its source folder) offers now, via the live API only.

    Stable tag: the stable channel must offer exactly this version, with GitHub digests equal to the built files.
    Release candidate: the stable channel must not offer it. Nothing is downloaded.
    """
    proc = subprocess.run([python, '-I', '-c', OFFER_SNIPPET, str(src)], capture_output=True, text=True, timeout=180)
    if proc.returncode != 0:
        raise AssetError(f'Update-Prüfung der älteren Version fehlgeschlagen: {proc.stderr.strip()[-500:]}')
    out = json.loads(proc.stdout.strip().splitlines()[-1])
    version = tag.lstrip('v')
    if '-rc' in version:
        if out['latest'] == version:
            raise AssetError(f'Stabiler Kanal von {out["installed"]} bietet den Release Candidate {version} an')
        return out
    if out['latest'] != version or not out['offered']:
        raise AssetError(f'{out["installed"]} bekommt {version} nicht angeboten (neueste laut Update-Logik: '
                         f'{out["latest"]}, angeboten: {out["offered"]})')
    for field in ('archive', 'installer'):
        if out.get(field):
            name, api_digest = out[field]
            local = Path(dist) / name
            if not local.is_file() or api_digest != 'sha256:' + sha256_file(local):
                raise AssetError(f'Angebotene Datei {name} stimmt nicht mit der gebauten überein')
    return out


def package_stats(releases: list[dict]) -> dict:
    """Package downloads per release from GitHub's counters: setup.exe + Windows ZIP only.

    Counted are downloads of the files, not users or installations; our own automated tests are included.
    Checksum and signature files and anything else are reported separately and never added in.
    """
    rows, total = [], {'setup': 0, 'zip': 0, 'packages': 0, 'checksum_files': 0, 'other_files': 0}
    for r in releases:
        if r.get('draft'):
            continue
        row = {'tag': r['tag_name'], 'prerelease': bool(r.get('prerelease')), 'published': r.get('published_at', '')[:10],
               'setup': 0, 'zip': 0, 'checksum_files': 0, 'other_files': 0}
        for a in r.get('assets', []):
            n, c = a['name'], int(a.get('download_count', 0))
            if n.endswith('-setup.exe'):
                row['setup'] += c
            elif n.endswith('-windows-x64.zip'):
                row['zip'] += c
            elif kind(n) == 'checksum':
                row['checksum_files'] += c
            else:
                row['other_files'] += c
        row['packages'] = row['setup'] + row['zip']
        for k in total:
            total[k] += row[k]
        rows.append(row)
    return {'as_of': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'releases': rows, 'total': total,
            'note': 'Package downloads = setup.exe + Windows ZIP per GitHub counter; includes our own automated test '
                    'downloads; not a number of users or installations.'}


def stats_markdown(stats: dict) -> str:
    lines = ['| Release | Setup | ZIP | Package downloads |', '|---|---:|---:|---:|']
    for r in stats['releases']:
        lines.append(f'| {r["tag"]}{" (pre-release)" if r["prerelease"] else ""} | {r["setup"]} | {r["zip"]} | '
                     f'{r["packages"]} |')
    t = stats['total']
    lines.append(f'| **Total** | {t["setup"]} | {t["zip"]} | **{t["packages"]}** |')
    lines.append('')
    lines.append(f'As of {stats["as_of"][:10]}. {stats["note"]} Checksum files ({t["checksum_files"]}) are not counted.')
    return '\n'.join(lines) + '\n'


def summarize(paths: list[Path]) -> dict:
    counts: dict[str, dict[str, int]] = {}
    for path in paths:
        for line in Path(path).read_text(encoding='utf-8').splitlines():
            if line.strip():
                e = json.loads(line)
                row = counts.setdefault(f'{e["tag"]}/{e["asset"]}', {})
                row[e['event']] = row.get(e['event'], 0) + 1
    totals: dict[str, int] = {}
    for row in counts.values():
        for event, n in row.items():
            totals[event] = totals.get(event, 0) + n
    return {'files': counts, 'totals': totals}


def summary_markdown(s: dict) -> str:
    events = ('download', 'validation-download', 'cache-hit', 'cache-discarded', 'cache-missing', 'download-failed')
    lines = ['| File | ' + ' | '.join(events) + ' |', '|---|' + '---:|' * len(events)]
    for name, row in sorted(s['files'].items()):
        lines.append(f'| {name} | ' + ' | '.join(str(row.get(e, 0)) for e in events) + ' |')
    lines.append('| **Total** | ' + ' | '.join(f'**{s["totals"].get(e, 0)}**' for e in events) + ' |')
    return '\n'.join(lines) + '\n'


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog='release_assets', description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    k = sub.add_parser('key')
    f = sub.add_parser('fetch')
    for p in (k, f):
        p.add_argument('--tag', required=True)
        p.add_argument('--pattern', action='append', required=True)
    f.add_argument('--cache', type=Path, required=True)
    f.add_argument('--dest', type=Path)
    f.add_argument('--offline', action='store_true')
    f.add_argument('--ledger', type=Path)
    f.add_argument('--purpose', default='')
    v = sub.add_parser('verify-published')
    v.add_argument('--tag', required=True)
    v.add_argument('--dist', type=Path, required=True)
    o = sub.add_parser('offer')
    o.add_argument('--src', type=Path, required=True)
    o.add_argument('--tag', required=True)
    o.add_argument('--dist', type=Path, required=True)
    d = sub.add_parser('validate-download')
    d.add_argument('--tag', required=True)
    d.add_argument('--dist', type=Path, required=True)
    d.add_argument('--ledger', type=Path)
    d.add_argument('--purpose', default='')
    c = sub.add_parser('cache-check')
    c.add_argument('--tag', required=True)
    c.add_argument('--pattern', action='append', required=True)
    c.add_argument('--cache', type=Path, required=True)
    n = sub.add_parser('snapshot')
    n.add_argument('--exclude', default='')
    n.add_argument('--out', type=Path, required=True)
    s = sub.add_parser('stats')
    s.add_argument('--json', type=Path)
    s.add_argument('--markdown', type=Path)
    m = sub.add_parser('summary')
    m.add_argument('ledgers', type=Path, nargs='+')
    m.add_argument('--markdown', type=Path)
    for p in (k, f, v, s, d, c, n):
        p.add_argument('--repo', default=os.environ.get('GITHUB_REPOSITORY') or REPOSITORY)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'key':
            print(cache_key(a.tag, select(release(a.tag, a.repo).get('assets', []), a.pattern)))
        elif a.cmd == 'fetch':
            files = fetch(a.tag, a.pattern, a.cache, a.dest, offline=a.offline, repo=a.repo,
                          ledger=Ledger(a.ledger, a.purpose, a.repo))
            for name, sha in files.items():
                print(f'{a.tag} {name} {sha}')
        elif a.cmd == 'verify-published':
            for line in verify_published(a.tag, a.dist, repo=a.repo):
                print(line)
        elif a.cmd == 'validate-download':
            for line in validate_download(a.tag, a.dist, ledger=Ledger(a.ledger, a.purpose, a.repo), repo=a.repo):
                print(line)
        elif a.cmd == 'cache-check':
            for line in cache_check(a.tag, a.pattern, a.cache, repo=a.repo):
                print(line)
        elif a.cmd == 'snapshot':
            text = json.dumps(snapshot(all_releases(a.repo), a.exclude), indent=1, sort_keys=True)
            a.out.write_text(text + '\n', encoding='utf-8')
        elif a.cmd == 'offer':
            out = offer_check(a.src, a.tag, a.dist)
            print(f"Installierte Version {out['installed']}: neueste {out['latest']}, angeboten: {out['offered']}")
        elif a.cmd == 'stats':
            st = package_stats(all_releases(a.repo))
            if a.json:
                a.json.write_text(json.dumps(st, indent=1), encoding='utf-8')
            text = stats_markdown(st)
            if a.markdown:
                a.markdown.write_text(text, encoding='utf-8')
            print(text, end='')
        elif a.cmd == 'summary':
            existing = [p for p in a.ledgers if p.is_file()]
            text = summary_markdown(summarize(existing))
            if a.markdown:
                with open(a.markdown, 'a', encoding='utf-8') as out:
                    out.write(text)
            print(text, end='')
    except AssetError as exc:
        print(f'Fehler: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
