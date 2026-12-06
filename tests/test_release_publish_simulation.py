"""Isolated test environment for the complete publishing plan of .github/workflows/release.yml (job `publish`).

The real `run:` scripts of the publish job are executed unchanged with bash, against a fake GitHub on this machine:
- a local HTTP server (127.0.0.1) serves the releases API and the public download path and counts every download,
- a fake `gh` (first in PATH) creates, edits and shows releases in the same state and checks attestations,
- `uses:` steps are imitated (attestation = recorded SHA-256, checkout of the previous version = a stub of its
  update logic that asks the fake API).
No real tag, release, download or GitHub request happens: GH_TOKEN is a dummy, GH_CONFIG_DIR is empty, the repository
name does not exist, and the test refuses to start unless `gh` resolves to the fake.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / '.github' / 'workflows' / 'release.yml').read_text(encoding='utf-8')
REPO = 'sandbox-owner/sandbox-ecu-studio'          # does not exist on GitHub


def _bash() -> str | None:
    for candidate in (r'C:\Program Files\Git\bin\bash.exe', shutil.which('bash')):
        if candidate and Path(candidate).is_file() and 'system32' not in candidate.lower():
            return candidate
    return None


BASH = _bash()
pytestmark = pytest.mark.skipif(BASH is None, reason='bash (Git Bash on Windows) not available')


# ---- the publish job as written in release.yml ---------------------------------------------------------------------
def publish_steps() -> list[dict]:
    start = WORKFLOW.index('\n  publish:\n')
    job = WORKFLOW[start:]
    body = job[job.index('\n    steps:\n') + len('\n    steps:\n'):]
    steps = []
    for chunk in re.split(r'\n      - ', '\n' + body)[1:]:
        lines = chunk.split('\n')
        step: dict = {}
        lines[0] = ' ' * 8 + lines[0]
        i = 0
        while i < len(lines):
            line = lines[i]
            m = re.match(r'^ {8}([a-z-]+):\s?(.*)$', line)
            if not m:
                i += 1
                continue
            key, value = m.group(1), m.group(2)
            if key == 'run' and value.strip() == '|':
                block = []
                i += 1
                while i < len(lines) and (lines[i].startswith(' ' * 10) or not lines[i].strip()):
                    block.append(lines[i][10:])
                    i += 1
                step['run'] = '\n'.join(block).rstrip() + '\n'
                continue
            if key in ('with', 'env'):
                sub = {}
                i += 1
                while i < len(lines) and lines[i].startswith(' ' * 10):
                    k, _, v = lines[i].strip().partition(':')
                    sub[k] = v.split('#')[0].strip()
                    i += 1
                step[key] = sub
                continue
            step[key] = value.split('  #')[0].strip()
            i += 1
        steps.append(step)
    return steps


# ---- fake GitHub ----------------------------------------------------------------------------------------------------
FAKE_GH = r'''
import hashlib, json, os, shutil, sys
from datetime import datetime, timezone
state_path, files = os.environ['SIM_STATE'], os.environ['SIM_FILES']
base = os.environ['ECU_RELEASE_SANDBOX_API'].rstrip('/')
state = json.load(open(state_path, encoding='utf-8'))
args = sys.argv[1:]
def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default
def find(tag):
    return next((r for r in state['releases'] if r['tag_name'] == tag), None)
def save():
    json.dump(state, open(state_path, 'w', encoding='utf-8'), indent=1)
def jq(value, expr):
    if expr == '.tag_name' or expr == '.name' or expr == '.body':
        return value.get(expr[1:], '') if isinstance(value, dict) else ''
    raise SystemExit(f'fake gh: --jq {expr} not supported')
def view(r):
    return {'tagName': r['tag_name'], 'isPrerelease': r['prerelease'], 'isDraft': r['draft'], 'name': r['name'],
            'body': r['body']}
state.setdefault('gh_calls', []).append(args)
if args[:2] == ['release', 'view']:
    r = find(args[2])
    if r is None:
        save(); print('release not found', file=sys.stderr); sys.exit(1)
    fields = opt('--json', '').split(',')
    out = {k: v for k, v in view(r).items() if k in fields}
    save()
    print(jq(out, opt('--jq')) if opt('--jq') else json.dumps(out))
elif args[:2] == ['release', 'list']:
    save()
    print(json.dumps([{k: v for k, v in view(r).items() if k in ('tagName', 'isPrerelease', 'isDraft')}
                      for r in state['releases']]))
elif args[0] == 'api' and args[1].endswith('/releases/latest'):
    save()
    if not state.get('latest'):
        sys.exit(1)
    print(state['latest'])
elif args[:2] == ['release', 'create']:
    tag = args[2]
    if find(tag):
        sys.exit('release exists')
    assets, rest, i = [], args[3:], 0
    paths = []
    while i < len(rest):
        if rest[i] in ('--repo', '--title', '--notes-file'):
            i += 2; continue
        if rest[i].startswith('--'):
            i += 1; continue
        paths.append(rest[i]); i += 1
    os.makedirs(os.path.join(files, tag), exist_ok=True)
    now = datetime.now(timezone.utc).isoformat(timespec='seconds')
    for p in paths:
        name = os.path.basename(p)
        shutil.copyfile(p, os.path.join(files, tag, name))
        data = open(p, 'rb').read()
        assets.append({'name': name, 'size': len(data), 'digest': 'sha256:' + hashlib.sha256(data).hexdigest(),
                       'updated_at': now, 'download_count': 0,
                       'browser_download_url': f'{base}/download/{tag}/{name}'})
    state['releases'].insert(0, {'tag_name': tag, 'name': opt('--title'), 'draft': '--draft' in args,
                                 'prerelease': '--prerelease' in args, 'body': open(opt('--notes-file'), encoding='utf-8').read(),
                                 'assets': assets, 'published_at': now})
    if state.get('tamper_other_on_create'):
        state['releases'][-1]['assets'][0]['digest'] = 'sha256:' + '0' * 64
    save()
elif args[:2] == ['release', 'edit']:
    r = find(args[2])
    if '--draft=false' in args:
        r['draft'] = False
    if '--prerelease' in args:
        r['prerelease'] = True
    if '--latest' in args and not r['prerelease'] and not r['draft']:
        state['latest'] = r['tag_name']
    save()
elif args[:2] == ['attestation', 'verify']:
    digest = hashlib.sha256(open(args[2], 'rb').read()).hexdigest()
    save()
    sys.exit(0 if digest in state['attested'] else 'no attestation')
else:
    save()
    sys.exit(f'fake gh: unsupported {args}')
'''

OLD_UPDATES = r'''
import json, os, urllib.request
class _Asset:
    def __init__(self, a):
        self.name, self.api_digest = a['name'], a.get('digest')
class _Release:
    def __init__(self, p):
        self.version = p['tag_name'][1:]
        assets = p['assets']
        self.archive = _Asset(next(a for a in assets if a['name'].endswith('-windows-x64.zip')))
        setup = [a for a in assets if a['name'].endswith('-setup.exe')]
        self.installer = _Asset(setup[0]) if setup else None
def fetch_latest(opener=None):
    base = os.environ['ECU_RELEASE_SANDBOX_API'].rstrip('/')
    with urllib.request.urlopen(f"{base}/repos/{os.environ['GITHUB_REPOSITORY']}/releases/latest") as r:
        return _Release(json.load(r))
def _v(text):
    return tuple(int(x) for x in text.split('-')[0].split('.'))
def update_available(current, release, skipped=None):
    return release is not None and _v(release.version) > _v(current)
'''


class FakeGitHub:
    def __init__(self, work: Path, releases: list[dict], latest: str):
        self.state_path, self.files = work / 'state.json', work / 'files'
        self.files.mkdir(parents=True)
        self.lock = threading.Lock()
        self.serve_instead: dict[str, bytes] = {}
        self._save({'releases': releases, 'latest': latest, 'attested': [], 'downloads': []})
        handler = self._handler()
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        self.base = f'http://127.0.0.1:{self.server.server_address[1]}'
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def _save(self, state):
        self.state_path.write_text(json.dumps(state, indent=1), encoding='utf-8')

    def state(self) -> dict:
        return json.loads(self.state_path.read_text(encoding='utf-8'))

    def _handler(self):
        sim = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _send(self, code, body: bytes, kind='application/json'):
                self.send_response(code)
                self.send_header('Content-Type', kind)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self):
                with sim.lock:
                    state = sim.state()
                    path = self.path
                    if path.startswith('/download/'):
                        _, _, tag, name = path.split('/', 3)
                        target = sim.files / tag / name
                        if not target.is_file():
                            return self._send(404, b'{}')
                        state['downloads'].append(f'{tag}/{name}')
                        for r in state['releases']:
                            for a in r['assets']:
                                if r['tag_name'] == tag and a['name'] == name:
                                    a['download_count'] += 1
                        sim._save(state)
                        return self._send(200, sim.serve_instead.get(name, target.read_bytes()),
                                          'application/octet-stream')
                    m = re.match(r'^/repos/[^/]+/[^/]+/releases(.*)$', path)
                    if not m:
                        return self._send(404, b'{}')
                    rest = m.group(1)
                    if rest.startswith('?'):
                        m_page = re.search(r'[?&]page=(\d+)', rest)
                        page = int(m_page.group(1)) if m_page else 1
                        return self._send(200, json.dumps(state['releases'] if page == 1 else []).encode())
                    if rest == '/latest':
                        r = next((r for r in state['releases'] if r['tag_name'] == state['latest']), None)
                        return self._send(200 if r else 404, json.dumps(r or {}).encode())
                    if rest.startswith('/tags/'):
                        r = next((r for r in state['releases'] if r['tag_name'] == rest[6:]), None)
                        return self._send(200 if r else 404, json.dumps(r or {}).encode())
                    return self._send(404, b'{}')
        return Handler

    def close(self):
        self.server.shutdown()


def _release(base: str, files_dir: Path, tag: str, prerelease=False) -> dict:
    """A published release with real files in the fake GitHub."""
    version = tag[1:]
    assets = []
    (files_dir / tag).mkdir(parents=True, exist_ok=True)
    for name, data in _package_files(version).items():
        (files_dir / tag / name).write_bytes(data)
        assets.append({'name': name, 'size': len(data), 'digest': 'sha256:' + hashlib.sha256(data).hexdigest(),
                       'updated_at': '2026-11-01T10:00:00Z', 'download_count': 7,
                       'browser_download_url': f'{base}/download/{tag}/{name}'})
    title = f'ECU Studio AI {tag}' + (' (Vorabversion / Pre-release)' if prerelease else '')
    return {'tag_name': tag, 'name': title, 'draft': False, 'prerelease': prerelease, 'body': '## English\n',
            'assets': assets, 'published_at': '2026-11-01T10:00:00Z'}


def _package_files(version: str) -> dict[str, bytes]:
    files = {f'ECU-Studio-AI-{version}-setup.exe': f'SETUP {version} '.encode() * 300,
             f'ECU-Studio-AI-{version}-windows-x64.zip': f'ZIP {version} '.encode() * 500}
    for name, data in list(files.items()):
        files[name + '.sha256'] = f'{hashlib.sha256(data).hexdigest()}  {name}'.encode('ascii')
    return files


def _dist(work: Path, tag: str) -> Path:
    """The workflow artifact `package` as the build job leaves it."""
    version = tag[1:]
    rc = '-rc' in version
    dist = work / 'dist'
    dist.mkdir()
    for name, data in _package_files(version).items():
        (dist / name).write_bytes(data)
    (dist / 'release-title.txt').write_text(f'ECU Studio AI {tag}' + (' (Vorabversion / Pre-release)' if rc else ''),
                                            encoding='utf-8')
    (dist / 'release-channel.txt').write_text('prerelease' if rc else 'stable', encoding='utf-8')
    notes = ('> **Vorabversion (Release Candidate)** – Test.\n\n' if rc else '') + \
        f'## Deutsch\n\nVersion {version}.\n\n## English\n\nVersion {version}.\n'
    (dist / 'release-notes.md').write_text(notes, encoding='utf-8')
    return dist


def _posix(path) -> str:
    return str(path).replace('\\', '/')


def run_publish_job(tmp_path: Path, tag: str, existing: list[tuple[str, bool]], latest: str, *,
                    old: str, tamper_download: bool = False, tamper_other: bool = False):
    work = tmp_path / 'ws'
    work.mkdir()
    gh = FakeGitHub(tmp_path / 'github', [], latest)
    state = gh.state()
    state['releases'] = [_release(gh.base, gh.files, t, pre) for t, pre in existing]
    state['tamper_other_on_create'] = tamper_other
    gh._save(state)
    if tamper_download:
        gh.serve_instead[f'ECU-Studio-AI-{tag[1:]}-setup.exe'] = b'manipulated on the way' * 50
    _dist(work, tag)
    bin_dir = tmp_path / 'bin'
    bin_dir.mkdir()
    (tmp_path / 'fake_gh.py').write_text(FAKE_GH, encoding='utf-8')
    py = _posix(sys.executable)
    # Output as on the Linux runner: Windows Python would end lines with CR LF (mapfile would read '--latest\r').
    lf = '\nset -o pipefail\n{cmd} | tr -d "\\r"\n'
    (bin_dir / 'gh').write_text('#!/bin/bash' + lf.format(cmd=f'"{py}" "{_posix(tmp_path / "fake_gh.py")}" "$@"'),
                                encoding='utf-8', newline='\n')
    (bin_dir / 'python3').write_text('#!/bin/bash' + lf.format(cmd=f'"{py}" "$@"'), encoding='utf-8', newline='\n')
    summary, output = work / 'summary.md', work / 'output.txt'
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GH_', 'GITHUB_', 'PYTHON'))}
    env.update({'TAG': tag, 'REPO': REPO, 'GITHUB_REPOSITORY': REPO, 'PYTHONPATH': str(ROOT / 'src'),
                'GH_TOKEN': 'sandbox-dummy-token', 'GH_CONFIG_DIR': str(tmp_path / 'gh-config'),
                'GH_PROMPT_DISABLED': '1', 'ECU_RELEASE_SANDBOX_API': gh.base, 'SIM_STATE': str(gh.state_path),
                'SIM_FILES': str(gh.files), 'GITHUB_STEP_SUMMARY': str(summary), 'PYTHONUTF8': '1'})
    env['PATH'] = _posix(bin_dir) + os.pathsep + env.get('PATH', '')
    probe = subprocess.run([BASH, '-c', f'export PATH="{_posix(bin_dir)}:$PATH"; command -v gh'], env=env,
                           capture_output=True, text=True)
    assert probe.stdout.strip().endswith('/bin/gh'), f'gh is not the fake: {probe.stdout!r}'   # never the real gh
    channel = 'prerelease' if '-rc' in tag else 'stable'
    exprs = {'${{ github.ref_name }}': tag, '${{ needs.build.outputs.channel }}': channel,
             '${{ needs.previous-release.outputs.old }}': old, '${{ github.token }}': 'sandbox-dummy-token'}
    outputs: dict[str, dict] = {}
    log = []
    failed = None
    for step in publish_steps():
        cond = step.get('if', '')
        if cond and cond != 'always()':
            expr = cond.replace("steps.plan.outputs.skip", repr(outputs.get('plan', {}).get('skip', '')))
            expr = expr.replace('needs.previous-release.outputs.old', repr(old)).replace('&&', 'and')
            if failed or not eval(expr, {}):          # only literals and comparisons after substitution
                log.append(('skipped', step.get('name') or step.get('uses')))
                continue
        elif failed and cond != 'always()':
            continue
        uses = step.get('uses', '')
        if uses.startswith('actions/attest-build-provenance'):
            st = gh.state()
            for f in (work / 'dist').glob('ECU-Studio-AI-*'):
                if f.name.endswith(('-setup.exe', '-windows-x64.zip')):
                    st['attested'].append(hashlib.sha256(f.read_bytes()).hexdigest())
            gh._save(st)
            log.append(('attested', 'dist'))
            continue
        if uses.startswith('actions/checkout') and step.get('with', {}).get('path') == 'old-src':
            pkg = work / 'old-src' / 'src' / 'ecu_studio'
            (pkg / 'core').mkdir(parents=True)
            (pkg / '__init__.py').write_text(f'__version__ = {old[1:]!r}\n', encoding='utf-8')
            (pkg / 'core' / '__init__.py').write_text('', encoding='utf-8')
            (pkg / 'core' / 'updates.py').write_text(OLD_UPDATES, encoding='utf-8')
            log.append(('checkout', old))
            continue
        if uses:
            continue                                  # checkout of the source, artifacts: provided by the sandbox
        script = step['run']
        for k, v in exprs.items():
            script = script.replace(k, v)
        assert '${{' not in script, script
        output.write_text('', encoding='utf-8')
        proc = subprocess.run([BASH, '-c', f'export PATH="{_posix(bin_dir)}:$PATH"\n' + script], cwd=work,
                              env=dict(env, GITHUB_OUTPUT=str(output)), capture_output=True, text=True,
                              encoding='utf-8', errors='replace', timeout=300)
        log.append((step.get('name', '')[:60], proc.returncode, proc.stdout[-2000:], proc.stderr[-2000:]))
        if step.get('id'):
            outputs[step['id']] = dict(line.split('=', 1) for line in output.read_text(encoding='utf-8').splitlines()
                                       if '=' in line)
        if proc.returncode != 0:
            failed = log[-1]
    result = {'failed': failed, 'log': log, 'state': gh.state(), 'work': work}
    gh.close()
    return result


def _downloads(result) -> list[str]:
    return sorted(result['state']['downloads'])


def test_stable_release_complete_plan_in_the_sandbox(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0', [('v9.9.0-rc1', True), ('v9.8.0', False)], 'v9.8.0', old='v9.8.0')
    assert r['failed'] is None, r['failed']
    new = next(x for x in r['state']['releases'] if x['tag_name'] == 'v9.9.0')
    assert new['draft'] is False and new['prerelease'] is False and r['state']['latest'] == 'v9.9.0'
    assert sorted(a['name'] for a in new['assets']) == sorted(_package_files('9.9.0'))
    # exactly ONE controlled public download of setup.exe and ZIP, nothing else downloaded
    assert _downloads(r) == ['v9.9.0/ECU-Studio-AI-9.9.0-setup.exe', 'v9.9.0/ECU-Studio-AI-9.9.0-windows-x64.zip']
    ledger = [json.loads(l) for l in (r['work'] / 'ledger' / 'publish.jsonl').read_text(encoding='utf-8').splitlines()]
    assert [e['event'] for e in ledger] == ['validation-download'] * 2
    # the other releases were not touched (snapshot diff ran), the old version is offered the new one
    others = [x for x in r['state']['releases'] if x['tag_name'] != 'v9.9.0']
    assert all(a['download_count'] == 7 for x in others for a in x['assets'])
    before = json.loads((r['work'] / 'others-before.json').read_text(encoding='utf-8'))
    assert [x['tag'] for x in before] == ['v9.8.0', 'v9.9.0-rc1'] and all(len(x['assets']) == 4 for x in before)
    assert (r['work'] / 'others-after.json').read_text(encoding='utf-8') == \
        (r['work'] / 'others-before.json').read_text(encoding='utf-8')
    texts = '\n'.join(str(x) for x in r['log'])
    assert 'Installierte Version 9.8.0: neueste 9.9.0, angeboten: True' in texts
    assert 'gleich' in texts and 'öffentlicher Download = Build = GitHub-Digest' in texts
    calls = [c[:2] for c in r['state']['gh_calls']]
    assert calls.index(['release', 'create']) < calls.index(['release', 'edit'])        # draft first


def test_release_candidate_stays_off_the_stable_channel_in_the_sandbox(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0-rc2', [('v9.9.0-rc1', True), ('v9.8.0', False)], 'v9.8.0', old='v9.8.0')
    assert r['failed'] is None, r['failed']
    new = next(x for x in r['state']['releases'] if x['tag_name'] == 'v9.9.0-rc2')
    assert new['prerelease'] is True and new['draft'] is False and r['state']['latest'] == 'v9.8.0'
    assert _downloads(r) == ['v9.9.0-rc2/ECU-Studio-AI-9.9.0-rc2-setup.exe',
                             'v9.9.0-rc2/ECU-Studio-AI-9.9.0-rc2-windows-x64.zip']
    assert 'Installierte Version 9.8.0: neueste 9.8.0' in '\n'.join(str(x) for x in r['log'])


def test_a_re_pushed_tag_changes_nothing_and_downloads_nothing(tmp_path):
    r = run_publish_job(tmp_path, 'v9.8.0', [('v9.8.0', False)], 'v9.8.0', old='v9.7.0')
    assert r['failed'] is None, r['failed']
    assert _downloads(r) == [] and len(r['state']['releases']) == 1
    assert not any(c[:2] in (['release', 'create'], ['release', 'edit']) for c in r['state']['gh_calls'])
    assert sum(1 for x in r['log'] if x[0] == 'skipped') >= 6


def test_a_file_that_differs_on_the_public_download_path_fails_the_release(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0', [('v9.8.0', False)], 'v9.8.0', old='v9.8.0', tamper_download=True)
    assert r['failed'] is not None and r['failed'][0].startswith('Validation download')
    assert 'weicht vom Build ab' in r['failed'][3]


def test_a_change_to_another_release_during_publishing_fails_the_release(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0', [('v9.8.0', False), ('v9.7.0', False)], 'v9.8.0', old='v9.8.0',
                        tamper_other=True)
    assert r['failed'] is not None and r['failed'][0].startswith('Verify the published release')
    assert _downloads(r) == []                       # stops before the validation download
