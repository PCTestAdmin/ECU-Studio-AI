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
        self.fail_downloads: dict[str, int] = {}      # file name -> number of requests that fail (502, not counted)
        self.stale_latest: list[str] = []             # tags the update API answers before the real latest (lag)
        self._save({'releases': releases, 'latest': latest, 'attested': [], 'downloads': [], 'statuses': []})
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

            def do_POST(self):
                with sim.lock:
                    state = sim.state()
                    m = re.match(r'^/repos/[^/]+/[^/]+/statuses/([0-9a-f]{40})$', self.path)
                    if not m:
                        return self._send(404, b'{}')
                    body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                    if body.get('state') not in ('pending', 'success', 'failure', 'error') or \
                            len(body.get('description', '')) > 140:
                        return self._send(422, b'{}')
                    body.update(sha=m.group(1), id=len(state['statuses']) + 1,
                                created_at=datetime.now(timezone.utc).isoformat(timespec='seconds'))
                    state['statuses'].insert(0, body)                  # newest first, as GitHub lists them
                    sim._save(state)
                    return self._send(201, json.dumps(body).encode())

            def do_GET(self):
                with sim.lock:
                    state = sim.state()
                    path = self.path
                    m = re.match(r'^/repos/[^/]+/[^/]+/commits/([0-9a-f]{40})/statuses\?.*page=(\d+)', path)
                    if m:
                        found = [s for s in state['statuses'] if s['sha'] == m.group(1)]
                        return self._send(200, json.dumps(found if m.group(2) == '1' else []).encode())
                    if path.startswith('/download/'):
                        _, _, tag, name = path.split('/', 3)
                        target = sim.files / tag / name
                        if not target.is_file():
                            return self._send(404, b'{}')
                        if sim.fail_downloads.get(name):
                            sim.fail_downloads[name] -= 1
                            return self._send(502, b'bad gateway')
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
                        latest = sim.stale_latest.pop(0) if sim.stale_latest else state['latest']
                        r = next((r for r in state['releases'] if r['tag_name'] == latest), None)
                        return self._send(200 if r else 404, json.dumps(r or {}).encode())
                    if rest.startswith('/tags/'):                      # like GitHub: drafts are not found here
                        r = next((r for r in state['releases'] if r['tag_name'] == rest[6:] and not r['draft']), None)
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


def _package_files(version: str, build: str = '') -> dict[str, bytes]:
    """`build` != '': a rebuild of the same version with other bytes (the build is not bit-reproducible)."""
    files = {f'ECU-Studio-AI-{version}-setup.exe': f'SETUP {version}{build} '.encode() * 300,
             f'ECU-Studio-AI-{version}-windows-x64.zip': f'ZIP {version}{build} '.encode() * 500}
    for name, data in list(files.items()):
        files[name + '.sha256'] = f'{hashlib.sha256(data).hexdigest()}  {name}'.encode('ascii')
    return files


def _dist(work: Path, tag: str, build: str = '') -> Path:
    """The workflow artifact `package` as the build job leaves it."""
    version = tag[1:]
    rc = '-rc' in version
    dist = work / 'dist'
    dist.mkdir()
    for name, data in _package_files(version, build).items():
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


SHA = 'a1b2c3d4e5f60718293a4b5c6d7e8f9012345678'      # the tag's commit (GITHUB_SHA)


def _condition(cond: str, outputs: dict, old: str, failed) -> bool:
    """`if:` as GitHub evaluates it: without a status function an implicit success() applies."""
    if not cond:
        return not failed
    expr = re.sub(r'steps\.([\w-]+)\.outputs\.([\w-]+)',
                  lambda m: repr(outputs.get(m.group(1), {}).get(m.group(2), '')), cond)
    expr = expr.replace('needs.previous-release.outputs.old', repr(old))
    status = any(f in expr for f in ('always()', 'failure()', 'success()', 'cancelled()'))
    expr = (expr.replace('always()', 'True').replace('failure()', repr(bool(failed)))
            .replace('success()', repr(not failed)).replace('cancelled()', 'False')
            .replace('&&', ' and ').replace('||', ' or '))
    assert re.fullmatch(r"[\w\s'()=!.\-/]*", expr), expr          # only literals and comparisons are evaluated
    result = bool(eval(expr, {}))
    return result if status else result and not failed


class Sandbox:
    """One fake GitHub; the publish job can run several times against it (re-runs of the same tag)."""

    def __init__(self, tmp_path: Path, existing: list[tuple[str, bool]], latest: str):
        self.tmp = tmp_path
        self.gh = FakeGitHub(tmp_path / 'github', [], latest)
        state = self.gh.state()
        state['releases'] = [_release(self.gh.base, self.gh.files, t, pre) for t, pre in existing]
        self.gh._save(state)
        self.bin = tmp_path / 'bin'
        self.bin.mkdir()
        (tmp_path / 'fake_gh.py').write_text(FAKE_GH, encoding='utf-8')
        py = _posix(sys.executable)
        # Output as on the Linux runner: Windows Python would end lines with CR LF (mapfile would read '--latest\r').
        lf = '\nset -o pipefail\n{cmd} | tr -d "\\r"\n'
        (self.bin / 'gh').write_text('#!/bin/bash' + lf.format(cmd=f'"{py}" "{_posix(tmp_path / "fake_gh.py")}" "$@"'),
                                     encoding='utf-8', newline='\n')
        (self.bin / 'python3').write_text('#!/bin/bash' + lf.format(cmd=f'"{py}" "$@"'), encoding='utf-8',
                                          newline='\n')
        self.attempts = 0

    def statuses(self) -> dict[str, str]:
        """Latest state per context (as GitHub shows it on the commit)."""
        latest: dict[str, str] = {}
        for s in self.gh.state()['statuses']:
            latest.setdefault(s['context'], s['state'])
        return latest

    def attempt(self, tag: str, *, old: str, build: str = '') -> dict:
        """One attempt of the publish job on a fresh runner: workspace with the `package` artifact (the same bytes
        on "Re-run failed jobs", other bytes after a full rebuild: `build`)."""
        self.attempts += 1
        work = self.tmp / f'ws{self.attempts}'
        work.mkdir()
        _dist(work, tag, build)
        summary, output = work / 'summary.md', work / 'output.txt'
        env = {k: v for k, v in os.environ.items() if not k.startswith(('GH_', 'GITHUB_', 'PYTHON'))}
        env.update({'TAG': tag, 'REPO': REPO, 'GITHUB_REPOSITORY': REPO, 'PYTHONPATH': str(ROOT / 'src'),
                    'GITHUB_SHA': SHA, 'GITHUB_RUN_ID': '777', 'GITHUB_RUN_ATTEMPT': str(self.attempts),
                    'GITHUB_SERVER_URL': 'https://sandbox.invalid',
                    'GH_TOKEN': 'sandbox-dummy-token', 'GH_CONFIG_DIR': str(self.tmp / 'gh-config'),
                    'GH_PROMPT_DISABLED': '1', 'ECU_RELEASE_SANDBOX_API': self.gh.base,
                    'SIM_STATE': str(self.gh.state_path), 'SIM_FILES': str(self.gh.files),
                    'GITHUB_STEP_SUMMARY': str(summary), 'PYTHONUTF8': '1'})
        env['PATH'] = _posix(self.bin) + os.pathsep + env.get('PATH', '')
        probe = subprocess.run([BASH, '-c', f'export PATH="{_posix(self.bin)}:$PATH"; command -v gh'], env=env,
                               capture_output=True, text=True)
        assert probe.stdout.strip().endswith('/bin/gh'), f'gh is not the fake: {probe.stdout!r}'   # never the real gh
        channel = 'prerelease' if '-rc' in tag else 'stable'
        exprs = {'${{ github.ref_name }}': tag, '${{ needs.build.outputs.channel }}': channel,
                 '${{ needs.previous-release.outputs.old }}': old, '${{ github.token }}': 'sandbox-dummy-token'}
        outputs: dict[str, dict] = {}
        log = []
        failed = None
        before = len(self.gh.state()['downloads'])
        for step in publish_steps():
            if not _condition(step.get('if', ''), outputs, old, failed):
                log.append(('skipped', step.get('name') or step.get('uses')))
                continue
            uses = step.get('uses', '')
            if uses.startswith('actions/attest-build-provenance'):
                st = self.gh.state()
                for f in (work / 'dist').glob('ECU-Studio-AI-*'):
                    if f.name.endswith(('-setup.exe', '-windows-x64.zip')):
                        st['attested'].append(hashlib.sha256(f.read_bytes()).hexdigest())
                self.gh._save(st)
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
            script = re.sub(r'\$\{\{ steps\.([\w-]+)\.outputs\.([\w-]+) \}\}',
                            lambda m: outputs.get(m.group(1), {}).get(m.group(2), ''), script)
            assert '${{' not in script, script
            output.write_text('', encoding='utf-8')
            proc = subprocess.run([BASH, '-c', f'export PATH="{_posix(self.bin)}:$PATH"\n' + script], cwd=work,
                                  env=dict(env, GITHUB_OUTPUT=str(output)), capture_output=True, text=True,
                                  encoding='utf-8', errors='replace', timeout=300)
            log.append((step.get('name', '')[:60], proc.returncode, proc.stdout[-3000:], proc.stderr[-3000:]))
            if step.get('id'):
                outputs[step['id']] = dict(line.split('=', 1) for line in
                                           output.read_text(encoding='utf-8').splitlines() if '=' in line)
            if proc.returncode != 0 and not failed:
                failed = log[-1]
        state = self.gh.state()
        return {'failed': failed, 'log': log, 'state': state, 'work': work, 'outputs': outputs,
                'downloads': sorted(state['downloads'][before:]),
                'summary': summary.read_text(encoding='utf-8') if summary.is_file() else ''}

    def close(self):
        self.gh.close()


def run_publish_job(tmp_path: Path, tag: str, existing: list[tuple[str, bool]], latest: str, *,
                    old: str, tamper_download: bool = False, tamper_other: bool = False):
    sandbox = Sandbox(tmp_path, existing, latest)
    state = sandbox.gh.state()
    state['tamper_other_on_create'] = tamper_other
    sandbox.gh._save(state)
    if tamper_download:
        sandbox.gh.serve_instead[f'ECU-Studio-AI-{tag[1:]}-setup.exe'] = b'manipulated on the way' * 50
    try:
        return sandbox.attempt(tag, old=old)
    finally:
        sandbox.close()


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


def test_a_file_that_differs_on_the_public_download_path_fails_the_release(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0', [('v9.8.0', False)], 'v9.8.0', old='v9.8.0', tamper_download=True)
    assert r['failed'] is not None and r['failed'][0].startswith('Validation download')
    assert 'weicht vom Build bzw. vom bestätigten Veröffentlichungsstand ab' in r['failed'][3]


def test_a_change_to_another_release_during_publishing_fails_the_release(tmp_path):
    r = run_publish_job(tmp_path, 'v9.9.0', [('v9.8.0', False), ('v9.7.0', False)], 'v9.8.0', old='v9.8.0',
                        tamper_other=True)
    assert r['failed'] is not None and r['failed'][0].startswith('Verify the published release')
    assert _downloads(r) == []                       # stops before the validation download


# ---- re-runs: the validation record decides, never the mere existence of the release --------------------------------
PHASES = ('published', 'download-setup', 'download-zip', 'offer')
SETUP, ZIP = 'ECU-Studio-AI-9.9.0-setup.exe', 'ECU-Studio-AI-9.9.0-windows-x64.zip'


def _ctx(phase, tag='v9.9.0'):
    return f'release-validation/{tag}/{phase}'


def _release_changes(state, since: int) -> list:
    return [c[:2] for c in state['gh_calls'][since:] if c[:2] in (['release', 'create'], ['release', 'edit'])]


def _assets(state, tag='v9.9.0'):
    r = next(x for x in state['releases'] if x['tag_name'] == tag)
    return [(a['name'], a['digest'], a['updated_at']) for a in r['assets']]


def _text(result) -> str:
    return '\n'.join(str(x) for x in result['log'])


def test_a_complete_release_is_recorded_and_a_re_run_does_nothing(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False)], 'v9.8.0')
    try:
        first = sb.attempt('v9.9.0', old='v9.8.0')
        assert first['failed'] is None, first['failed']
        assert sb.statuses() == {_ctx(p): 'success' for p in PHASES}
        published = next(s for s in first['state']['statuses'] if s['context'] == _ctx('published'))
        files = _package_files('9.9.0')
        assert published['description'] == (f'setup={hashlib.sha256(files[SETUP]).hexdigest()} '
                                             f'zip={hashlib.sha256(files[ZIP]).hexdigest()}')
        assert published['target_url'].endswith('/actions/runs/777/attempts/1')
        # every phase was pending before the release was created
        order = [(s['context'], s['state']) for s in reversed(first['state']['statuses'])]
        assert order[:4] == [(_ctx(p), 'pending') for p in PHASES]
        calls = len(first['state']['gh_calls'])
        again = sb.attempt('v9.9.0', old='v9.8.0')
        assert again['failed'] is None, again['failed']
        assert again['outputs']['plan'] == {'mode': 'done', 'create': 'false', 'download': 'skip', 'offer': 'skip'}
        assert again['downloads'] == [] and _release_changes(again['state'], calls) == []
        assert 'vollständig validiert' in _text(again) and '| download-zip | success |' in again['summary']
    finally:
        sb.close()


def test_a_failed_validation_download_is_resumed_for_the_open_file_only(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False)], 'v9.8.0')
    try:
        sb.gh.fail_downloads[ZIP] = 1                    # the ZIP request fails once (e.g. 502 from the CDN)
        first = sb.attempt('v9.9.0', old='v9.8.0')
        assert first['failed'] is not None and first['failed'][0].startswith('Validation download')
        assert first['downloads'] == [f'v9.9.0/{SETUP}']
        assert sb.statuses() == {_ctx('published'): 'success', _ctx('download-setup'): 'success',
                                 _ctx('download-zip'): 'failure', _ctx('offer'): 'failure'}
        assets, calls = _assets(first['state']), len(first['state']['gh_calls'])
        # "Re-run failed jobs": same build artifact; only the ZIP is downloaded, then the update offer is checked
        second = sb.attempt('v9.9.0', old='v9.8.0')
        assert second['failed'] is None, second['failed']
        assert second['outputs']['plan'] == {'mode': 'resume', 'create': 'false', 'download': 'run', 'offer': 'run'}
        assert second['downloads'] == [f'v9.9.0/{ZIP}']
        assert sb.statuses() == {_ctx(p): 'success' for p in PHASES}
        assert _release_changes(second['state'], calls) == [] and _assets(second['state']) == assets
        assert f'{SETUP}: bereits validiert' in _text(second)
        # in total: one public download per package, the failed request is logged in the first ledger
        assert sorted(second['state']['downloads']) == [f'v9.9.0/{SETUP}', f'v9.9.0/{ZIP}']
        events = [json.loads(l)['event'] for l in (first['work'] / 'ledger' / 'publish.jsonl').read_text(
            encoding='utf-8').splitlines()]
        assert events == ['validation-download', 'download-failed']
    finally:
        sb.close()


def test_a_failed_update_offer_check_is_resumed_without_any_download(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False)], 'v9.8.0')
    try:
        sb.gh.stale_latest = ['v9.8.0']                  # the update API still answers the old version once
        first = sb.attempt('v9.9.0', old='v9.8.0')
        assert first['failed'] is not None and first['failed'][0].startswith('Real update offer')
        assert 'nicht angeboten' in first['failed'][3] and len(first['downloads']) == 2
        assert sb.statuses()[_ctx('offer')] == 'failure' and sb.statuses()[_ctx('download-zip')] == 'success'
        second = sb.attempt('v9.9.0', old='v9.8.0')
        assert second['failed'] is None, second['failed']
        assert second['outputs']['plan'] == {'mode': 'resume', 'create': 'false', 'download': 'skip', 'offer': 'run'}
        assert second['downloads'] == [] and sb.statuses() == {_ctx(p): 'success' for p in PHASES}
        assert 'Installierte Version 9.8.0: neueste 9.9.0, angeboten: True' in _text(second)
    finally:
        sb.close()


def test_a_resume_after_a_full_rebuild_checks_against_the_confirmed_published_files(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False)], 'v9.8.0')
    try:
        sb.gh.fail_downloads[ZIP] = 1
        first = sb.attempt('v9.9.0', old='v9.8.0')
        assets = _assets(first['state'])
        second = sb.attempt('v9.9.0', old='v9.8.0', build='-rebuilt')      # other bytes than the published ones
        assert second['failed'] is None, second['failed']
        assert second['downloads'] == [f'v9.9.0/{ZIP}'] and _assets(second['state']) == assets
        assert 'neu gebaut' in _text(second) and sb.statuses() == {_ctx(p): 'success' for p in PHASES}
    finally:
        sb.close()


def test_an_existing_release_without_a_validation_record_is_not_treated_as_validated(tmp_path):
    # e.g. a re-pushed tag of a release published before the record existed (v1.21.0)
    r = run_publish_job(tmp_path, 'v9.8.0', [('v9.8.0', False)], 'v9.8.0', old='v9.7.0')
    assert r['failed'] is not None and r['failed'][0].startswith('Plan')
    assert 'keinen Validierungsnachweis' in r['failed'][3] and 'nicht als validiert' in r['failed'][3]
    assert _downloads(r) == [] and len(r['state']['releases']) == 1 and r['state']['statuses'] == []
    assert _release_changes(r['state'], 0) == []


def test_an_unconfirmed_publication_is_not_resumed_automatically(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False), ('v9.7.0', False)], 'v9.8.0')
    try:
        state = sb.gh.state()
        state['tamper_other_on_create'] = True
        sb.gh._save(state)
        first = sb.attempt('v9.9.0', old='v9.8.0')
        assert first['failed'][0].startswith('Verify the published release')
        assert sb.statuses() == {_ctx(p): 'failure' for p in PHASES}
        second = sb.attempt('v9.9.0', old='v9.8.0')
        assert second['failed'] is not None and second['failed'][0].startswith('Plan')
        assert 'nicht bestätigt' in second['failed'][3]
        assert second['state']['downloads'] == [] and _release_changes(second['state'], len(first['state']['gh_calls'])) == []
    finally:
        sb.close()


def test_a_package_changed_after_confirmation_is_refused_without_download(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False)], 'v9.8.0')
    try:
        sb.gh.fail_downloads[ZIP] = 1
        sb.attempt('v9.9.0', old='v9.8.0')
        state = sb.gh.state()
        zip_asset = next(a for r in state['releases'] if r['tag_name'] == 'v9.9.0' for a in r['assets']
                         if a['name'] == ZIP)
        zip_asset['digest'] = 'sha256:' + 'f' * 64                  # replaced on GitHub after the confirmation
        sb.gh._save(state)
        second = sb.attempt('v9.9.0', old='v9.8.0')
        assert second['failed'] is not None and second['failed'][0].startswith('Plan')
        assert 'nachträglich verändert' in second['failed'][3] and second['downloads'] == []
    finally:
        sb.close()


def test_a_left_over_draft_is_not_resumed(tmp_path):
    sb = Sandbox(tmp_path, [('v9.8.0', False), ('v9.9.0', False)], 'v9.8.0')
    try:
        state = sb.gh.state()
        next(r for r in state['releases'] if r['tag_name'] == 'v9.9.0')['draft'] = True
        sb.gh._save(state)
        r = sb.attempt('v9.9.0', old='v9.8.0')
        assert r['failed'] is not None and r['failed'][0].startswith('Plan') and 'Entwurf' in r['failed'][3]
        assert r['downloads'] == [] and _release_changes(r['state'], 0) == []
    finally:
        sb.close()
