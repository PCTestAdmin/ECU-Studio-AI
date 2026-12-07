"""Cache and statistics of published release files (tools/release_assets.py, docs/DOWNLOAD_STATISTICS.md).

A fake GitHub serves metadata and files and counts every file request: a file request is exactly what raises the
public download counter, metadata requests never do. No network access."""
import hashlib
import io
import json
import os
import threading
from pathlib import Path
from urllib.parse import urlsplit

import pytest

from ecu_studio.tools import release_assets as ra

API = 'https://api.github.com/repos/PCTestAdmin/ECU-Studio-AI/releases'
DL = 'https://github.com/PCTestAdmin/ECU-Studio-AI/releases/download'


def _release(tag, files, counts=None, prerelease=False):
    assets = []
    for name, data in files.items():
        assets.append({'name': name, 'size': len(data), 'digest': 'sha256:' + hashlib.sha256(data).hexdigest(),
                       'browser_download_url': f'{DL}/{tag}/{name}', 'download_count': (counts or {}).get(name, 0)})
    return {'tag_name': tag, 'draft': False, 'prerelease': prerelease, 'published_at': '2026-12-03T00:00:00Z',
            'assets': assets}


def _files(version, setup=b'SETUP' * 100, zipdata=b'ZIP' * 200):
    files = {f'ECU-Studio-AI-{version}-setup.exe': setup, f'ECU-Studio-AI-{version}-windows-x64.zip': zipdata}
    for name, data in list(files.items()):
        files[name + '.sha256'] = f'{hashlib.sha256(data).hexdigest()}  {name}\r\n'.encode('ascii')
    return files


class FakeGitHub:
    def __init__(self, releases, served=None):
        self.releases = {r['tag_name']: r for r in releases}
        self.served = served or {}            # url -> bytes actually delivered (may differ from the metadata)
        self.downloads = []                   # file requests = public download counter
        self.api_calls = 0
        self.fail = set()
        self.lock = threading.Lock()

    def add_files(self, tag, files):
        for name, data in files.items():
            self.served.setdefault(f'{DL}/{tag}/{name}', data)

    def __call__(self, url, accept):
        with self.lock:
            if url.startswith(API):
                self.api_calls += 1
                if '/tags/' in url:
                    return io.BytesIO(json.dumps(self.releases[url.rsplit('/', 1)[1]]).encode())
                return io.BytesIO(json.dumps(list(self.releases.values())).encode())
            self.downloads.append(url.rsplit('/', 1)[1])
            if url in self.fail:
                raise OSError('connection reset')
            return io.BytesIO(self.served[url])


def _github(*versions):
    gh = FakeGitHub([_release(f'v{v}', _files(v)) for v in versions])
    for v in versions:
        gh.add_files(f'v{v}', _files(v))
    return gh


def _events(path):
    return [json.loads(l)['event'] for l in Path(path).read_text(encoding='utf-8').splitlines()]


def test_first_fetch_downloads_once_then_the_cache_is_reused(tmp_path):
    gh = _github('1.20.1')
    ledger = tmp_path / 'ledger.jsonl'
    got = ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'a', opener=gh,
                   ledger=ra.Ledger(ledger, 'Installer-QA'))
    assert sorted(gh.downloads) == ['ECU-Studio-AI-1.20.1-setup.exe', 'ECU-Studio-AI-1.20.1-setup.exe.sha256']
    assert set(got) == {'ECU-Studio-AI-1.20.1-setup.exe', 'ECU-Studio-AI-1.20.1-setup.exe.sha256'}
    assert (tmp_path / 'a' / 'ECU-Studio-AI-1.20.1-setup.exe').read_bytes() == b'SETUP' * 100
    for _ in range(5):                                       # five more jobs or runs: no further download
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'b', opener=gh,
                 ledger=ra.Ledger(ledger, 'Installer-QA'))
    assert len(gh.downloads) == 2
    assert _events(ledger).count('download') == 2 and _events(ledger).count('cache-hit') == 10
    entry = json.loads(ledger.read_text(encoding='utf-8').splitlines()[0])
    assert {'tag', 'asset', 'kind', 'event', 'workflow', 'purpose', 'run'} <= set(entry)
    assert entry['purpose'] == 'Installer-QA' and entry['kind'] == 'checksum'


def test_parallel_jobs_share_one_download(tmp_path):
    gh = _github('1.20.1')
    errors = []

    def job(i):
        try:
            ra.fetch('v1.20.1', ['*-setup.exe', '*-windows-x64.zip'], tmp_path / 'cache', tmp_path / f'job{i}',
                     opener=gh)
        except Exception as exc:                              # pragma: no cover - reported below
            errors.append(exc)

    threads = [threading.Thread(target=job, args=(i,)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors and len(gh.downloads) == 4              # 8 jobs, every file exactly once
    assert all((tmp_path / f'job{i}' / 'ECU-Studio-AI-1.20.1-windows-x64.zip').exists() for i in range(8))
    assert not list((tmp_path / 'cache').rglob('*.lock')) and not list((tmp_path / 'cache').rglob('*.part'))


@pytest.mark.skipif(os.name != 'nt', reason='Windows: lock file with pending deletion')
def test_lock_being_deleted_by_another_job_counts_as_busy_on_windows(tmp_path, monkeypatch):
    # Found on a Windows runner: os.open(O_EXCL) on a lock file that another job is just deleting raises
    # PermissionError instead of FileExistsError. The job must wait, not fail.
    real_open, refused = os.open, []

    def flaky_open(path, flags, *args):
        if str(path).endswith('.lock') and len(refused) < 3:
            refused.append(path)
            raise PermissionError(13, 'Permission denied')
        return real_open(path, flags, *args)
    monkeypatch.setattr(ra.os, 'open', flaky_open)
    gh = _github('1.20.1')
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'out', opener=gh)
    assert len(refused) == 3 and len(gh.downloads) == 2
    assert (tmp_path / 'out' / 'ECU-Studio-AI-1.20.1-setup.exe').read_bytes() == b'SETUP' * 100


@pytest.mark.parametrize('damage', [b'', b'SETUP' * 99, b'XETUP' * 100])   # empty, truncated, same size wrong bytes
def test_damaged_cache_entries_are_discarded_and_fetched_again(tmp_path, damage):
    gh = _github('1.20.1')
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    (cached,) = [p for p in (tmp_path / 'cache').rglob('*-setup.exe')]
    cached.write_bytes(damage)
    ledger = tmp_path / 'l.jsonl'
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'out', opener=gh, ledger=ra.Ledger(ledger, ''))
    assert gh.downloads.count('ECU-Studio-AI-1.20.1-setup.exe') == 2
    assert 'cache-discarded' in _events(ledger)
    assert (tmp_path / 'out' / 'ECU-Studio-AI-1.20.1-setup.exe').read_bytes() == b'SETUP' * 100


def test_offline_job_never_downloads_and_refuses_a_damaged_copy(tmp_path):
    gh = _github('1.20.1')
    with pytest.raises(ra.AssetError, match='kein Download erlaubt'):
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'empty', offline=True, opener=gh)   # cache not available
    assert gh.downloads == []
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    gh.downloads.clear()
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'ok', offline=True, opener=gh)
    (cached,) = [p for p in (tmp_path / 'cache').rglob('*-setup.exe')]
    cached.write_bytes(b'damaged')
    with pytest.raises(ra.AssetError):
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'bad', offline=True, opener=gh)
    assert gh.downloads == [] and not (tmp_path / 'bad' / 'ECU-Studio-AI-1.20.1-setup.exe').exists()


def test_wrong_bytes_from_the_server_are_rejected_and_never_cached(tmp_path):
    gh = _github('1.20.1')
    gh.served[f'{DL}/v1.20.1/ECU-Studio-AI-1.20.1-setup.exe'] = b'EVIL' * 125        # same size, other bytes
    ledger = tmp_path / 'l.jsonl'
    with pytest.raises(ra.AssetError, match='Prüfsumme'):
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'out', opener=gh,
                 ledger=ra.Ledger(ledger, ''))
    assert not list((tmp_path / 'cache').rglob('*-setup.exe')) and not (tmp_path / 'out').exists()
    assert _events(ledger)[-1] == 'download-failed'


def test_checksum_file_contradicting_githubs_digest_is_refused(tmp_path):
    files = _files('1.20.1')
    files['ECU-Studio-AI-1.20.1-setup.exe.sha256'] = b'0' * 64 + b'  ECU-Studio-AI-1.20.1-setup.exe\r\n'
    gh = FakeGitHub([_release('v1.20.1', files)])
    gh.add_files('v1.20.1', files)
    with pytest.raises(ra.AssetError, match='widersprechen'):
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', tmp_path / 'out', opener=gh)


def test_failed_download_leaves_nothing_behind(tmp_path):
    gh = _github('1.20.1')
    gh.fail.add(f'{DL}/v1.20.1/ECU-Studio-AI-1.20.1-windows-x64.zip')
    with pytest.raises(OSError):
        ra.fetch('v1.20.1', ['*-windows-x64.zip'], tmp_path / 'cache', opener=gh)
    assert not list((tmp_path / 'cache').rglob('*.zip')) and not list((tmp_path / 'cache').rglob('*.part'))
    assert not list((tmp_path / 'cache').rglob('*.lock'))


def test_a_new_version_is_cached_separately_and_the_key_follows_the_bytes(tmp_path):
    gh = _github('1.20.1', '1.21.0')
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    ra.fetch('v1.21.0', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    assert len(gh.downloads) == 4
    a = ra.cache_key('v1.20.1', ra.select(gh.releases['v1.20.1']['assets'], ['*-setup.exe']))
    b = ra.cache_key('v1.21.0', ra.select(gh.releases['v1.21.0']['assets'], ['*-setup.exe']))
    assert a.startswith('release-assets-v1-v1.20.1-') and a != b
    other = _release('v1.20.1', _files('1.20.1', setup=b'other'))                    # replaced bytes: new key
    assert ra.cache_key('v1.20.1', ra.select(other['assets'], ['*-setup.exe'])) != a


def test_assets_without_githubs_digest_or_checksum_file_are_not_usable(tmp_path):
    files = _files('1.20.1')
    rel = _release('v1.20.1', files)
    rel['assets'][0]['digest'] = None
    gh = FakeGitHub([rel])
    gh.add_files('v1.20.1', files)
    with pytest.raises(ra.AssetError, match='nicht prüfbar'):
        ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh)
    rel2 = _release('v1.20.1', {'ECU-Studio-AI-1.20.1-setup.exe': b'x'})
    with pytest.raises(ra.AssetError, match='Prüfsummendatei fehlt'):
        ra.select(rel2['assets'], ['*-setup.exe'])
    assert gh.downloads == []


def test_verify_published_compares_by_digest_without_downloading(tmp_path):
    files = _files('1.21.0')
    gh = FakeGitHub([_release('v1.21.0', files)])
    dist = tmp_path / 'dist'
    dist.mkdir()
    for name, data in files.items():
        (dist / name).write_bytes(data)
    (dist / 'release-notes.md').write_text('notes', encoding='utf-8')                   # not a release file
    assert len(ra.verify_published('v1.21.0', dist, opener=gh)) == 4 and gh.downloads == []
    (dist / 'ECU-Studio-AI-1.21.0-setup.exe').write_bytes(b'SETUP' * 99 + b'X')
    with pytest.raises(ra.AssetError, match='ABWEICHUNG'):
        ra.verify_published('v1.21.0', dist, opener=gh)
    (dist / 'ECU-Studio-AI-1.21.0-setup.exe').unlink()
    with pytest.raises(ra.AssetError, match='nicht gebaut'):
        ra.verify_published('v1.21.0', dist, opener=gh)
    assert gh.downloads == []


def test_package_statistics_count_only_installer_and_portable_zip():
    counts = {'ECU-Studio-AI-1.20.1-setup.exe': 116, 'ECU-Studio-AI-1.20.1-setup.exe.sha256': 81,
              'ECU-Studio-AI-1.20.1-windows-x64.zip': 78, 'ECU-Studio-AI-1.20.1-windows-x64.zip.sha256': 29,
              'ECU-Studio-AI-1.20.1-windows-x64.zip.sig': 7, 'docs.pdf': 5}
    files = dict.fromkeys(counts, b'x')
    st = ra.package_stats([_release('v1.20.1', files, counts),
                           _release('v1.21.0-rc2', _files('1.21.0-rc2'), {'ECU-Studio-AI-1.21.0-rc2-setup.exe': 14},
                                    prerelease=True),
                           dict(_release('v9.9.9', _files('9.9.9'), {'ECU-Studio-AI-9.9.9-setup.exe': 50}), draft=True)])
    assert st['total'] == {'setup': 130, 'zip': 78, 'packages': 208, 'checksum_files': 110, 'other_files': 12}
    assert [r['tag'] for r in st['releases']] == ['v1.20.1', 'v1.21.0-rc2']        # drafts never count
    text = ra.stats_markdown(st)
    assert 'Package downloads' in text and 'not a number of users or installations' in text
    assert '**208**' in text and 'Checksum files (110) are not counted' in text


def test_kinds():
    assert ra.kind('ECU-Studio-AI-1.21.0-setup.exe') == 'package'
    assert ra.kind('ECU-Studio-AI-1.21.0-windows-x64.zip') == 'package'
    assert ra.kind('ECU-Studio-AI-1.21.0-setup.exe.sha256') == 'checksum'
    assert ra.kind('ECU-Studio-AI-1.21.0-windows-x64.zip.sig') == 'signature'
    assert ra.kind('README.md') == 'other'


def test_ledger_summary_counts_events_per_file(tmp_path):
    gh = _github('1.20.1')
    a, b = tmp_path / 'a.jsonl', tmp_path / 'b.jsonl'
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', opener=gh, ledger=ra.Ledger(a, 'fetch job'))
    ra.fetch('v1.20.1', ['*-setup.exe'], tmp_path / 'cache', offline=True, opener=gh, ledger=ra.Ledger(b, 'test job'))
    s = ra.summarize([a, b])
    assert s['totals'] == {'download': 2, 'cache-hit': 2}
    assert s['files']['v1.20.1/ECU-Studio-AI-1.20.1-setup.exe'] == {'download': 1, 'cache-hit': 1}
    assert '| **Total** | **2** | **0** | **2** |' in ra.summary_markdown(s)   # download, validation, cache hit


STUB_UPDATES = '''
class A:
    def __init__(self, name, digest):
        self.name, self.api_digest = name, digest
class R:
    version = {latest!r}
    archive = A('ECU-Studio-AI-{latest}-windows-x64.zip', {zip_digest!r})
    installer = A('ECU-Studio-AI-{latest}-setup.exe', {setup_digest!r})
def fetch_latest(opener=None):
    return R()
def update_available(current, release, skipped=None):
    return release.version != current
'''


def _old_src(tmp_path, installed, latest, zip_digest, setup_digest):
    pkg = tmp_path / 'old' / 'ecu_studio'
    (pkg / 'core').mkdir(parents=True)
    (pkg / '__init__.py').write_text(f'__version__ = {installed!r}\n', encoding='utf-8')
    (pkg / 'core' / '__init__.py').write_text('', encoding='utf-8')
    (pkg / 'core' / 'updates.py').write_text(STUB_UPDATES.format(latest=latest, zip_digest=zip_digest,
                                                                 setup_digest=setup_digest), encoding='utf-8')
    return tmp_path / 'old'


def _dist(tmp_path, version):
    dist = tmp_path / 'dist'
    dist.mkdir()
    out = {}
    for name in (f'ECU-Studio-AI-{version}-windows-x64.zip', f'ECU-Studio-AI-{version}-setup.exe'):
        (dist / name).write_bytes(name.encode())
        out[name] = 'sha256:' + hashlib.sha256(name.encode()).hexdigest()
    return dist, out


def test_offer_check_uses_the_old_update_logic_and_compares_digests(tmp_path):
    # The update logic of the older version (a stub source tree here) runs in its own interpreter; nothing downloads.
    dist, d = _dist(tmp_path, '9.1.0')
    zd, sd = d['ECU-Studio-AI-9.1.0-windows-x64.zip'], d['ECU-Studio-AI-9.1.0-setup.exe']
    out = ra.offer_check(_old_src(tmp_path / 'a', '9.0.0', '9.1.0', zd, sd), 'v9.1.0', dist)
    assert out == {'installed': '9.0.0', 'latest': '9.1.0', 'offered': True,
                   'archive': ['ECU-Studio-AI-9.1.0-windows-x64.zip', zd],
                   'installer': ['ECU-Studio-AI-9.1.0-setup.exe', sd]}
    with pytest.raises(ra.AssetError, match='stimmt nicht'):                 # published file differs from the build
        ra.offer_check(_old_src(tmp_path / 'b', '9.0.0', '9.1.0', 'sha256:' + '0' * 64, sd), 'v9.1.0', dist)
    with pytest.raises(ra.AssetError, match='nicht angeboten'):              # stable channel still on the old one
        ra.offer_check(_old_src(tmp_path / 'c', '9.0.0', '9.0.0', zd, sd), 'v9.1.0', dist)
    # A release candidate must NOT be offered on the stable channel.
    assert ra.offer_check(_old_src(tmp_path / 'd', '9.0.0', '9.0.0', zd, sd), 'v9.2.0-rc1', dist)['latest'] == '9.0.0'
    with pytest.raises(ra.AssetError, match='Release Candidate'):
        ra.offer_check(_old_src(tmp_path / 'e', '9.0.0', '9.2.0-rc1', zd, sd), 'v9.2.0-rc1', dist)


def test_command_line_uses_the_given_repository_and_works_offline_in_jobs(tmp_path, monkeypatch, capsys):
    # --repo (default: GITHUB_REPOSITORY of the run) reaches the API URL and the ledger; offline jobs never download.
    gh, seen = _github('1.20.1'), []
    fork = 'https://api.github.com/repos/someone/fork/releases'

    def opener(url, accept):
        seen.append(url)
        return gh(url.replace(fork, API), accept)
    monkeypatch.setattr(ra, '_opener', lambda token: opener)
    monkeypatch.setenv('GITHUB_REPOSITORY', 'someone/fork')
    cache, ledger = tmp_path / 'cache', tmp_path / 'ledger.jsonl'
    base = ['--tag', 'v1.20.1', '--pattern', '*-setup.exe']
    assert ra.main(['fetch', *base, '--cache', str(cache), '--dest', str(tmp_path / 'old'), '--offline']) == 1
    assert 'kein Download erlaubt' in capsys.readouterr().err and gh.downloads == []
    assert ra.main(['fetch', *base, '--cache', str(cache), '--ledger', str(ledger), '--purpose', 'QA']) == 0
    assert ra.main(['fetch', *base, '--cache', str(cache), '--dest', str(tmp_path / 'old'), '--offline',
                    '--ledger', str(ledger)]) == 0
    assert len(gh.downloads) == 2 and (tmp_path / 'old' / 'ECU-Studio-AI-1.20.1-setup.exe').is_file()
    assert all(u.startswith(fork) for u in seen if urlsplit(u).hostname == 'api.github.com')
    assert {json.loads(l)['repository'] for l in ledger.read_text(encoding='utf-8').splitlines()} == {'someone/fork'}
    assert ra.main(['key', *base, '--repo', 'someone/fork']) == 0
    assert capsys.readouterr().out.strip().splitlines()[-1].startswith('release-assets-v1-v1.20.1-')


def _dist_of(tmp_path, version, files):
    dist = tmp_path / 'dist'
    dist.mkdir(parents=True)
    for name, data in files.items():
        (dist / name).write_bytes(data)
    return dist


def test_validation_download_is_exactly_one_public_download_of_setup_and_zip(tmp_path):
    files = _files('9.1.0')
    gh = FakeGitHub([_release('v9.1.0', files)])
    gh.add_files('v9.1.0', files)
    ledger = tmp_path / 'ledger.jsonl'
    lines = ra.validate_download('v9.1.0', _dist_of(tmp_path, '9.1.0', files), opener=gh,
                                 meta=gh.releases['v9.1.0'], ledger=ra.Ledger(ledger, 'Validierung'))
    # Exactly setup.exe and the ZIP, once each; checksum files are compared by digest, never downloaded.
    assert sorted(gh.downloads) == ['ECU-Studio-AI-9.1.0-setup.exe', 'ECU-Studio-AI-9.1.0-windows-x64.zip']
    assert len(lines) == 2 and all('öffentlicher Download = Build = GitHub-Digest' in l for l in lines)
    entries = [json.loads(l) for l in ledger.read_text(encoding='utf-8').splitlines()]
    assert [e['event'] for e in entries] == ['validation-download'] * 2
    assert entries[0]['bytes'] == len(files[entries[0]['asset']]) and entries[0]['purpose'] == 'Validierung'
    s = ra.summarize([ledger])
    assert s['totals'] == {'validation-download': 2} and '| validation-download |' in ra.summary_markdown(s)


def test_validation_download_refuses_a_public_file_that_differs_from_the_build(tmp_path):
    files = _files('9.1.0')
    gh = FakeGitHub([_release('v9.1.0', files)], served={f'{DL}/v9.1.0/ECU-Studio-AI-9.1.0-setup.exe': b'X' * 500})
    gh.add_files('v9.1.0', files)
    with pytest.raises(ra.AssetError, match='weicht vom Build'):
        ra.validate_download('v9.1.0', _dist_of(tmp_path, '9.1.0', files), opener=gh, meta=gh.releases['v9.1.0'])
    gh2 = _github('9.1.0')
    gh2.fail.add(f'{DL}/v9.1.0/ECU-Studio-AI-9.1.0-setup.exe')
    ledger = tmp_path / 'l2.jsonl'
    with pytest.raises(ra.AssetError, match='fehlgeschlagen'):
        ra.validate_download('v9.1.0', _dist_of(tmp_path / 'b', '9.1.0', files), opener=gh2,
                             meta=gh2.releases['v9.1.0'], ledger=ra.Ledger(ledger, ''))
    assert 'download-failed' in _events(ledger)
    only_zip = _release('v9.1.0', {k: v for k, v in files.items() if 'setup' not in k})
    with pytest.raises(ra.AssetError, match='genau Setup und ZIP'):
        ra.validate_download('v9.1.0', tmp_path, opener=gh, meta=only_zip)


def test_cache_scenarios_are_refused_offline_without_any_download(tmp_path):
    gh = _github('1.20.1')
    cache = tmp_path / 'cache'
    ra.fetch('v1.20.1', ['*-setup.exe', '*-windows-x64.zip'], cache, opener=gh)
    before = list(gh.downloads)
    lines = ra.cache_check('v1.20.1', ['*-setup.exe', '*-windows-x64.zip'], cache, opener=gh)
    assert lines == ['intakt: verwendet', 'beschädigt (abgeschnitten): abgelehnt',
                     'fremd (gleiche Größe, andere Bytes): abgelehnt', 'abgelaufen/nicht verfügbar (leer): abgelehnt']
    assert gh.downloads == before                                # not a single file request
    # the real cache entry is untouched (the scenarios work on a copy)
    assert ra.fetch('v1.20.1', ['*-setup.exe'], cache, offline=True, opener=gh)
    victim = next(cache.rglob('ECU-Studio-AI-1.20.1-setup.exe'))
    victim.write_bytes(b'broken')
    with pytest.raises(ra.AssetError, match='nicht intakt'):
        ra.cache_check('v1.20.1', ['*-setup.exe'], cache, opener=gh)
    assert gh.downloads == before


def test_snapshot_of_other_releases_ignores_the_new_tag_and_sorts(tmp_path):
    a, b = _release('v1.20.1', _files('1.20.1')), _release('v1.21.0', _files('1.21.0'))
    snap = ra.snapshot([b, a], exclude='v1.21.0')
    assert [r['tag'] for r in snap] == ['v1.20.1']
    assert [x['name'] for x in snap[0]['assets']] == sorted(x['name'] for x in a['assets'])
    assert set(snap[0]['assets'][0]) == {'name', 'size', 'digest', 'updated_at'}
    changed = json.loads(json.dumps(a))
    changed['assets'][0]['digest'] = 'sha256:' + '0' * 64
    assert ra.snapshot([changed]) != ra.snapshot([a])


# ---- validation record (commit statuses) and resume plan ------------------------------------------------------------
class FakeStatuses:
    """GitHub's commit status API: POST /statuses/{sha}, GET /commits/{sha}/statuses (newest first)."""

    def __init__(self):
        self.items = []

    def __call__(self, method, path, body=None):
        if method == 'POST':
            sha = path.rsplit('/', 1)[1]
            self.items.insert(0, dict(body, sha=sha))
            return body
        sha = path.split('/commits/')[1].split('/')[0]
        return [s for s in self.items if s['sha'] == sha] if 'page=1' in path else []


SHA = '0123456789abcdef0123456789abcdef01234567'


def _confirm(api, tag, files, phases=('published',)):
    setup = next(hashlib.sha256(v).hexdigest() for k, v in files.items() if k.endswith('-setup.exe'))
    zipd = next(hashlib.sha256(v).hexdigest() for k, v in files.items() if k.endswith('-windows-x64.zip'))
    ra.mark(tag, SHA, 'all', 'pending', 'begonnen', api=api)
    for phase in phases:
        ra.mark(tag, SHA, phase, 'success', f'setup={setup} zip={zipd}' if phase == 'published' else 'ok', api=api)


def test_record_is_read_per_tag_and_phase_newest_first():
    api = FakeStatuses()
    ra.mark('v9.1.0', SHA, 'all', 'pending', 'x', api=api)
    ra.mark('v9.1.0', SHA, 'download-zip', 'failure', 'kaputt', api=api)
    ra.mark('v9.0.0', SHA, 'offer', 'success', 'anderes Tag', api=api)
    rec = ra.read_record('v9.1.0', SHA, api=api)
    assert {p: e['state'] for p, e in rec.items()} == {'published': 'pending', 'download-setup': 'pending',
                                                        'download-zip': 'failure', 'offer': 'pending'}
    assert ra.mark('v9.1.0', SHA, 'open', 'failure', 'y', api=api) == list(ra.PHASES)
    with pytest.raises(ra.AssetError):
        ra.mark('v9.1.0', SHA, 'irgendwas', 'success', '', api=api)
    assert all(len(s['description']) <= 140 for s in api.items)


def test_resume_plan_decides_by_the_record_never_by_existence():
    files = _files('9.1.0')
    meta = _release('v9.1.0', files)
    api = FakeStatuses()
    with pytest.raises(ra.AssetError, match='keinen Validierungsnachweis'):          # released before the record
        ra.resume_plan('v9.1.0', meta, ra.read_record('v9.1.0', SHA, api=api))
    ra.mark('v9.1.0', SHA, 'all', 'pending', 'begonnen', api=api)
    with pytest.raises(ra.AssetError, match='nicht bestätigt'):                      # publication not confirmed
        ra.resume_plan('v9.1.0', meta, ra.read_record('v9.1.0', SHA, api=api))
    with pytest.raises(ra.AssetError, match='Entwurf'):
        ra.resume_plan('v9.1.0', {'draft': True}, ra.read_record('v9.1.0', SHA, api=api))
    _confirm(api, 'v9.1.0', files)
    assert ra.resume_plan('v9.1.0', meta, ra.read_record('v9.1.0', SHA, api=api)) == {
        'mode': 'resume', 'create': 'false', 'download': 'run', 'offer': 'run'}
    for phase in ('download-setup', 'download-zip'):
        ra.mark('v9.1.0', SHA, phase, 'success', 'ok', api=api)
    assert ra.resume_plan('v9.1.0', meta, ra.read_record('v9.1.0', SHA, api=api))['download'] == 'skip'
    ra.mark('v9.1.0', SHA, 'offer', 'success', 'ok', api=api)
    assert ra.resume_plan('v9.1.0', meta, ra.read_record('v9.1.0', SHA, api=api))['mode'] == 'done'
    changed = _release('v9.1.0', _files('9.1.0', zipdata=b'other' * 99))
    with pytest.raises(ra.AssetError, match='nachträglich verändert'):
        ra.resume_plan('v9.1.0', changed, ra.read_record('v9.1.0', SHA, api=api))


def test_validation_download_with_record_skips_confirmed_files_and_records_each_file(tmp_path):
    files = _files('9.1.0')
    gh = FakeGitHub([_release('v9.1.0', files)])
    gh.add_files('v9.1.0', files)
    api = FakeStatuses()
    _confirm(api, 'v9.1.0', files, phases=('published', 'download-setup'))
    lines = ra.validate_download('v9.1.0', tmp_path / 'no-build', opener=gh, meta=gh.releases['v9.1.0'],
                                 record_sha=SHA, api=api)
    assert gh.downloads == ['ECU-Studio-AI-9.1.0-windows-x64.zip']                 # setup already validated
    assert 'bereits validiert' in lines[0] and 'bestätigter Veröffentlichungsstand' in lines[1]
    assert ra.read_record('v9.1.0', SHA, api=api)['download-zip']['state'] == 'success'
    # a digest that differs from the confirmed one is refused BEFORE any download
    api2 = FakeStatuses()
    _confirm(api2, 'v9.1.0', _files('9.1.0', setup=b'confirmed' * 50))
    with pytest.raises(ra.AssetError, match='nicht heruntergeladen'):
        ra.validate_download('v9.1.0', tmp_path, opener=gh, meta=gh.releases['v9.1.0'], record_sha=SHA, api=api2)
    assert gh.downloads == ['ECU-Studio-AI-9.1.0-windows-x64.zip']


def test_offer_check_accepts_the_confirmed_digests_as_reference(tmp_path):
    dist, d = _dist(tmp_path, '9.1.0')
    zd, sd = d['ECU-Studio-AI-9.1.0-windows-x64.zip'], d['ECU-Studio-AI-9.1.0-setup.exe']
    confirmed = {'zip': zd[7:], 'setup': sd[7:]}
    assert ra.offer_check(_old_src(tmp_path / 'a', '9.0.0', '9.1.0', zd, sd), 'v9.1.0', confirmed)['offered']
    with pytest.raises(ra.AssetError, match='bestätigten'):
        ra.offer_check(_old_src(tmp_path / 'b', '9.0.0', '9.1.0', zd, sd), 'v9.1.0', {'zip': '0' * 64, 'setup': sd[7:]})
