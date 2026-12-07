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
  validate-download --tag TAG --dist DIR [--record SHA] [--ledger FILE] [--purpose TEXT]
                                                     the ONE controlled public download of setup.exe + ZIP of a new
                                                     release, compared with the build (logged as validation-download)
  resume-plan --tag TAG --sha SHA [--out FILE] [--summary FILE]
                                                     an existing release: what its validation record still lacks
  mark       --tag TAG --sha SHA --phase P|all|open --state S [--description TEXT]
                                                     write the validation record (commit status, see below)
  record     --tag TAG --sha SHA [--summary FILE]    show the validation record

Validation record of a release (docs/DOWNLOAD_STATISTICS.md): one commit status per phase on the tag's commit,
context ``release-validation/<tag>/<phase>`` with the phases ``published`` (release created, flags, other releases,
provenance and digests checked; its description holds the confirmed SHA-256 of setup.exe and ZIP),
``download-setup`` and ``download-zip`` (validation download of that file) and ``offer`` (update offer of the previous
stable release). All are set to pending before anything is created. A re-run of the release workflow repeats only the
phases that are not 'success'; it never creates, edits or uploads anything for an existing release and never
downloads a file whose validation is already confirmed.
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
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPOSITORY = 'PCTestAdmin/ECU-Studio-AI'
API_ROOT = 'https://api.github.com'
# Isolated test environment only (tests/test_release_publish_simulation.py): a fake GitHub on this machine.
_SANDBOX = os.environ.get('ECU_RELEASE_SANDBOX_API', '')
if _SANDBOX.startswith(('http://127.0.0.1:', 'http://localhost:')):
    API_ROOT = _SANDBOX.rstrip('/')
API = API_ROOT + '/repos/{repo}/releases'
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


# ---- validation record of a published release (commit statuses on the tag's commit) --------------------------------
RECORD = 'release-validation'
PHASES = ('published', 'download-setup', 'download-zip', 'offer')
STATES = ('pending', 'success', 'failure', 'error')


def package_kind(name: str) -> str:
    """'setup' or 'zip' for the two packages of a release, '' otherwise."""
    return 'setup' if name.endswith('-setup.exe') else 'zip' if name.endswith('-windows-x64.zip') else ''


def _packages(tag: str, meta: dict) -> dict[str, dict]:
    """{'setup': asset, 'zip': asset}; exactly one of each or the release is not usable."""
    packages = [a for a in meta.get('assets', []) if kind(a['name']) == 'package']
    by_kind = {package_kind(a['name']): a for a in packages}
    if len(packages) != 2 or set(by_kind) != {'setup', 'zip'}:
        raise AssetError(f'{tag}: erwartet genau Setup und ZIP, gefunden {[a["name"] for a in packages]}')
    return by_kind


def _api(method: str, path: str, body: dict | None = None):
    """GitHub REST call with the job's token (statuses); returns the decoded JSON."""
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    url = API_ROOT + path
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'ECU-Studio-AI-release-checks'}
    if token and url.startswith('https://api.github.com/'):
        headers['Authorization'] = f'Bearer {token}'
    data = None
    if body is not None:
        data = json.dumps(body).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    request = urllib.request.Request(url, data=data, method=method, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


def _context(tag: str, phase: str) -> str:
    return f'{RECORD}/{tag}/{phase}'


def read_record(tag: str, sha: str, *, repo: str = REPOSITORY, api=None) -> dict[str, dict]:
    """Latest status per phase of this tag on the commit: {phase: {state, description, target_url, time}}."""
    api = api or _api
    latest: dict[str, dict] = {}
    page = 1
    while True:
        batch = api('GET', f'/repos/{repo}/commits/{sha}/statuses?per_page=100&page={page}') or []
        for status in batch:                                       # GitHub lists the newest first
            for phase in PHASES:
                if status.get('context') == _context(tag, phase) and phase not in latest:
                    latest[phase] = {'state': status.get('state', ''), 'description': status.get('description') or '',
                                     'target_url': status.get('target_url') or '',
                                     'time': status.get('created_at') or ''}
        if len(batch) < 100:
            return latest
        page += 1


def _run_url(repo: str) -> str:
    run = os.environ.get('GITHUB_RUN_ID')
    if not run:
        return ''
    server = os.environ.get('GITHUB_SERVER_URL', 'https://github.com')
    return f'{server}/{repo}/actions/runs/{run}/attempts/{os.environ.get("GITHUB_RUN_ATTEMPT", "1")}'


def mark(tag: str, sha: str, phases, state: str, description: str, *, repo: str = REPOSITORY, api=None) -> list[str]:
    """Write the record. `phases`: a phase, a list, 'all', or 'open' (every phase not yet 'success')."""
    api = api or _api
    if state not in STATES:
        raise AssetError(f'Unbekannter Status {state!r}')
    if phases == 'all':
        phases = list(PHASES)
    elif phases == 'open':
        record = read_record(tag, sha, repo=repo, api=api)
        phases = [p for p in PHASES if record.get(p, {}).get('state') != 'success']
    elif isinstance(phases, str):
        phases = [phases]
    for phase in phases:
        if phase not in PHASES:
            raise AssetError(f'Unbekannte Phase {phase!r}')
        body = {'state': state, 'context': _context(tag, phase), 'description': description[:140]}
        if _run_url(repo):
            body['target_url'] = _run_url(repo)
        api('POST', f'/repos/{repo}/statuses/{sha}', body)
    return list(phases)


def confirmed_digests(tag: str, record: dict) -> dict[str, str]:
    """{'setup': sha256, 'zip': sha256} confirmed when the publication was verified (phase 'published')."""
    entry = record.get('published') or {}
    if entry.get('state') != 'success':
        raise AssetError(f'Veröffentlichung von {tag} ist nicht bestätigt (Status {entry.get("state") or "fehlt"})')
    found = dict(part.split('=', 1) for part in entry.get('description', '').split() if '=' in part)
    if set(found) != {'setup', 'zip'} or any(len(v) != 64 for v in found.values()):
        raise AssetError(f'Bestätigter Stand von {tag} ist nicht lesbar: {entry.get("description")!r}')
    return found


def confirm_published(tag: str, sha: str, dist: Path, *, repo: str = REPOSITORY, opener=None, api=None,
                      meta: dict | None = None) -> list[str]:
    """verify_published, then record phase 'published' with the confirmed SHA-256 of setup.exe and ZIP."""
    meta = meta or release(tag, repo, opener)
    lines = verify_published(tag, dist, repo=repo, opener=opener, meta=meta)
    packages = _packages(tag, meta)
    mark(tag, sha, 'published', 'success', f'setup={digest(packages["setup"])} zip={digest(packages["zip"])}',
         repo=repo, api=api)
    return lines + [f'Nachweis {_context(tag, "published")}: success (SHA-256 von Setup und ZIP festgehalten)']


def resume_plan(tag: str, meta: dict, record: dict) -> dict[str, str]:
    """What a re-run does for a release that already exists. Never creates, edits or uploads anything.

    Fully validated -> mode 'done' (nothing to do, no download). Validation download or update offer not confirmed
    -> mode 'resume' with only those checks. Refused (AssetError, nothing changed, nothing downloaded): a draft, no
    record at all (released before the record existed, or tag moved to another commit), publication not confirmed,
    or a package whose GitHub digest differs from the confirmed one."""
    if meta.get('draft'):
        raise AssetError(f'{tag} ist noch ein Entwurf – Veröffentlichung unvollständig. Keine automatische '
                         'Wiederaufnahme; nichts geändert, nichts heruntergeladen (manuell prüfen).')
    if not record:
        raise AssetError(f'Release {tag} existiert, aber dieser Commit hat keinen Validierungsnachweis '
                         f'({RECORD}/{tag}/…): nicht als validiert behandelt. Nichts geändert, nichts heruntergeladen. '
                         'Nachprüfung: docs/DOWNLOAD_STATISTICS.md, „Wiederaufnahme“.')
    if (record.get('published') or {}).get('state') != 'success':
        raise AssetError(f'Veröffentlichung von {tag} wurde nicht bestätigt (Status '
                         f'{(record.get("published") or {}).get("state") or "fehlt"}): Titel, Kennzeichnung, andere '
                         'Releases oder Herkunftsnachweis sind ungeprüft. Keine automatische Wiederaufnahme; nichts '
                         'geändert, nichts heruntergeladen (manuell prüfen).')
    confirmed = confirmed_digests(tag, record)
    for k, asset in _packages(tag, meta).items():
        if digest(asset) != confirmed[k]:
            raise AssetError(f'{asset["name"]}: GitHub-Digest weicht vom bei der Veröffentlichung bestätigten Stand '
                             'ab – Datei wurde nachträglich verändert. Nichts heruntergeladen.')
    download = any((record.get(f'download-{k}') or {}).get('state') != 'success' for k in ('setup', 'zip'))
    offer = (record.get('offer') or {}).get('state') != 'success'
    return {'mode': 'resume' if download or offer else 'done', 'create': 'false',
            'download': 'run' if download else 'skip', 'offer': 'run' if offer else 'skip'}


def record_markdown(tag: str, record: dict) -> str:
    lines = [f'| Nachweis {tag} | Status | Beschreibung | Lauf |', '|---|---|---|---|']
    for phase in PHASES:
        e = record.get(phase) or {}
        desc = e.get('description', '')
        if phase == 'published' and 'setup=' in desc:
            desc = ' '.join(p[:22] + '…' for p in desc.split())
        lines.append(f'| {phase} | {e.get("state") or "–"} | {desc or "–"} | {e.get("target_url") or "–"} |')
    return '\n'.join(lines) + '\n'


def validate_download(tag: str, dist: Path, *, ledger: Ledger | None = None, repo: str = REPOSITORY,
                      opener=None, meta: dict | None = None, record_sha: str | None = None, api=None) -> list[str]:
    """The ONE controlled download per new release: setup.exe and ZIP through the public download path, exactly as
    a user gets them (no token), compared with the built files and GitHub's digest. Logged as 'validation-download';
    nothing is kept. Checksum files are not downloaded (their digests are compared by verify_published).

    With `record_sha` (release workflow): the reference is the SHA-256 confirmed at publication (phase 'published').
    A file whose validation is already confirmed is NOT downloaded again; each validated file is recorded at once,
    so a re-run after a failure only fetches what is still open. The build of this run is compared when it has the
    same bytes; after a rebuild it is only reported (the published, confirmed files are the reference)."""
    opener = opener or _opener(None)
    ledger = ledger or Ledger(None, '')
    meta = meta or release(tag, repo, _opener(os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')))
    packages = _packages(tag, meta)
    record = read_record(tag, record_sha, repo=repo, api=api) if record_sha else None
    confirmed = confirmed_digests(tag, record) if record is not None else None
    lines = []
    for k, asset in sorted(packages.items(), key=lambda item: item[1]['name']):
        name = asset['name']
        if record is not None and (record.get(f'download-{k}') or {}).get('state') == 'success':
            lines.append(f'{name}: bereits validiert ({record[f"download-{k}"].get("target_url") or "früherer Lauf"}) '
                         '– kein erneuter Download')
            continue
        if confirmed is not None and digest(asset) != confirmed[k]:
            raise AssetError(f'{name}: GitHub-Digest weicht vom bei der Veröffentlichung bestätigten Stand ab – '
                             'nicht heruntergeladen')
        local = Path(dist) / name
        build = sha256_file(local) if local.is_file() else None
        if build is None and confirmed is None:
            raise AssetError(f'{name}: nicht gebaut')
        reference = confirmed[k] if confirmed is not None else build
        h, size = hashlib.sha256(), 0
        try:
            with opener(asset['browser_download_url'], 'application/octet-stream') as response:
                for block in iter(lambda: response.read(CHUNK), b''):
                    h.update(block)
                    size += len(block)
        except Exception as exc:
            ledger.add(tag, asset, 'download-failed', f'Validierungsdownload: {exc}'[:300])
            raise AssetError(f'Validierungsdownload {name} fehlgeschlagen: {exc}') from exc
        entry = ledger.add(tag, asset, 'validation-download')
        got = h.hexdigest()
        if not (size == asset.get('size') and got == digest(asset) == reference):
            raise AssetError(f'{name}: über den öffentlichen Downloadweg geladene Datei weicht vom Build bzw. vom '
                             'bestätigten Veröffentlichungsstand ab')
        if build == got:
            text = 'öffentlicher Download = Build = GitHub-Digest'
        else:
            text = ('öffentlicher Download = bestätigter Veröffentlichungsstand = GitHub-Digest (Build dieses Laufs '
                    f'neu gebaut, abweichend: {str(build)[:16]}… – nicht Referenz)')
        lines.append(f'{name}: {text} ({got[:16]}…, {size} Bytes, {entry["time"]})')
        if record_sha:
            mark(tag, record_sha, f'download-{k}', 'success', f'Öffentlicher Download = bestätigter Stand {got[:16]}…',
                 repo=repo, api=api)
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


def offer_check(src: Path, tag: str, reference, *, python: str = sys.executable) -> dict:
    """What the update logic of an installed older version (its source folder) offers now, via the live API only.

    Stable tag: the stable channel must offer exactly this version, with GitHub digests equal to the reference: the
    build folder, or {'setup': sha256, 'zip': sha256} confirmed at publication (validation record).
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
            if isinstance(reference, dict):
                want = reference.get(package_kind(name))
            else:
                local = Path(reference) / name
                want = sha256_file(local) if local.is_file() else None
            if not want or api_digest != 'sha256:' + want:
                raise AssetError(f'Angebotene Datei {name} stimmt nicht mit der gebauten bzw. bestätigten überein')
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
    v.add_argument('--record', metavar='SHA', help='record phase "published" on this commit after the check')
    o = sub.add_parser('offer')
    o.add_argument('--src', type=Path, required=True)
    o.add_argument('--tag', required=True)
    ref = o.add_mutually_exclusive_group(required=True)
    ref.add_argument('--dist', type=Path)
    ref.add_argument('--record', metavar='SHA', help='compare with the confirmed digests and record phase "offer"')
    d = sub.add_parser('validate-download')
    d.add_argument('--tag', required=True)
    d.add_argument('--dist', type=Path, required=True)
    d.add_argument('--record', metavar='SHA', help='reference and record of the release workflow (commit statuses)')
    d.add_argument('--ledger', type=Path)
    d.add_argument('--purpose', default='')
    rp = sub.add_parser('resume-plan')
    mk = sub.add_parser('mark')
    rc = sub.add_parser('record')
    for p in (rp, mk, rc):
        p.add_argument('--tag', required=True)
        p.add_argument('--sha', required=True)
    rp.add_argument('--out', type=Path, help='append key=value lines (GITHUB_OUTPUT)')
    for p in (rp, rc):
        p.add_argument('--summary', type=Path, help='append the record as markdown')
    mk.add_argument('--phase', required=True, help=f'{", ".join(PHASES)}, all or open')
    mk.add_argument('--state', required=True, choices=STATES)
    mk.add_argument('--description', default='')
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
    for p in (k, f, v, o, s, d, c, n, rp, mk, rc):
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
            lines = (confirm_published(a.tag, a.record, a.dist, repo=a.repo) if a.record
                     else verify_published(a.tag, a.dist, repo=a.repo))
            for line in lines:
                print(line)
        elif a.cmd == 'validate-download':
            for line in validate_download(a.tag, a.dist, ledger=Ledger(a.ledger, a.purpose, a.repo), repo=a.repo,
                                          record_sha=a.record):
                print(line)
        elif a.cmd == 'resume-plan':
            record = read_record(a.tag, a.sha, repo=a.repo)
            if a.summary:
                with open(a.summary, 'a', encoding='utf-8') as out:
                    out.write(f'### {a.tag} existiert bereits – Validierungsnachweis\n\n{record_markdown(a.tag, record)}\n')
            try:
                meta = release(a.tag, a.repo)
            except urllib.error.HTTPError as exc:      # the API does not list drafts under /tags/
                if exc.code != 404:
                    raise
                meta = {'draft': True}
            plan = resume_plan(a.tag, meta, record)
            text = ''.join(f'{key}={value}\n' for key, value in plan.items())
            if a.out:
                with open(a.out, 'a', encoding='utf-8') as out:
                    out.write(text)
            print(text, end='')
            if plan['mode'] == 'done':
                print(f'::notice::Release {a.tag} ist vollständig validiert – nichts zu tun, kein Download.')
            else:
                todo = [x for x in ('download', 'offer') if plan[x] == 'run']
                print(f'::notice::Release {a.tag}: Wiederaufnahme nur der offenen Prüfungen ({", ".join(todo)}); '
                      'nichts wird erstellt, geändert oder hochgeladen.')
        elif a.cmd == 'mark':
            done = mark(a.tag, a.sha, a.phase, a.state, a.description, repo=a.repo)
            print(f'{a.tag}: {", ".join(done) or "keine offene Phase"} -> {a.state}')
        elif a.cmd == 'record':
            text = record_markdown(a.tag, read_record(a.tag, a.sha, repo=a.repo))
            if a.summary:
                with open(a.summary, 'a', encoding='utf-8') as out:
                    out.write(text + '\n')
            print(text, end='')
        elif a.cmd == 'cache-check':
            for line in cache_check(a.tag, a.pattern, a.cache, repo=a.repo):
                print(line)
        elif a.cmd == 'snapshot':
            text = json.dumps(snapshot(all_releases(a.repo), a.exclude), indent=1, sort_keys=True)
            a.out.write_text(text + '\n', encoding='utf-8')
        elif a.cmd == 'offer':
            if a.record:
                out = offer_check(a.src, a.tag, confirmed_digests(a.tag, read_record(a.tag, a.record, repo=a.repo)))
            else:
                out = offer_check(a.src, a.tag, a.dist)
            print(f"Installierte Version {out['installed']}: neueste {out['latest']}, angeboten: {out['offered']}")
            if a.record:
                mark(a.tag, a.record, 'offer', 'success', f"{out['installed']} -> neueste {out['latest']}, angeboten: "
                     f"{out['offered']} (erwartet)", repo=a.repo)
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
    except (AssetError, urllib.error.URLError) as exc:
        print(f'Fehler: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
