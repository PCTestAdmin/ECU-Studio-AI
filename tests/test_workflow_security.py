"""S6: supply chain rules for the GitHub workflows and the dependency locks (structure only, nothing is run).

- every action is pinned to a full commit SHA (with the version as a comment);
- every workflow starts with read-only rights; only the publish job of release.yml may write;
- only a pushed tag publishes; test workflows (installer QA, dry run, security, cache) run on a fixed commit;
- workflow inputs never reach a shell script directly (script injection), only through env/with;
- dependencies of the release build and of the CI tests are installed from hash-locked files.
"""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = sorted((ROOT / '.github' / 'workflows').glob('*.yml'))
TEXT = {p.name: p.read_text(encoding='utf-8') for p in WORKFLOWS}


def _job(text: str, name: str) -> str:
    start = text.index(f'\n  {name}:\n')
    nxt = re.search(r'\n  [a-z][a-z-]*:\n', text[start + 1:])
    return text[start:start + 1 + nxt.start()] if nxt else text[start:]


def test_the_expected_workflows_exist():
    assert {'tests.yml', 'release.yml', 'installer-qa.yml', 'release-asset-cache.yml', 'security.yml'} <= set(TEXT)


@pytest.mark.parametrize('name', sorted(TEXT))
def test_actions_are_pinned_to_commit_shas(name):
    uses = re.findall(r'^\s*(?:-\s+)?uses:\s*(\S+)(.*)', TEXT[name], re.M)
    assert uses
    for target, rest in uses:
        assert re.fullmatch(r'[\w.-]+/[\w.-]+(/[\w./-]+)?@[0-9a-f]{40}', target), f'{name}: {target} not pinned'
        assert re.search(r'#\s*v\d+\.\d+\.\d+', rest), f'{name}: {target} without version comment'


@pytest.mark.parametrize('name', sorted(TEXT))
def test_workflows_start_read_only(name):
    assert re.search(r'^permissions:\n  contents: read\n', TEXT[name], re.M), name


def test_only_the_publish_job_of_the_release_workflow_writes():
    for name, text in TEXT.items():
        writes = [m.start() for m in re.finditer(r'^\s+[\w-]+: write\b', text, re.M)]
        if name != 'release.yml':
            assert not writes, name
            continue
        publish = _job(text, 'publish')
        assert all(text.index(publish) <= w < text.index(publish) + len(publish) for w in writes)


def test_only_a_pushed_tag_publishes():
    text = TEXT['release.yml']
    assert "if: github.event_name == 'push' && github.ref_type == 'tag'" in _job(text, 'publish')
    assert 'gh release create' in _job(text, 'publish')
    for name, other in TEXT.items():
        if name != 'release.yml':
            assert 'gh release create' not in other and 'gh release upload' not in other, name
            assert 'gh release delete' not in other and 'git push' not in other, name
    # no trigger on branches: a push to main never runs the release workflow
    on = text[text.index('\non:\n'):text.index('\npermissions:')]
    assert 'branches' not in on and "tags: ['v*.*.*']" in on


@pytest.mark.parametrize('name', ['installer-qa.yml', 'release.yml', 'security.yml'])
def test_manual_runs_are_bound_to_the_commit_they_were_started_on(name):
    """A manual run tests exactly one commit: the one it was started on (main or a tag). The input sha must equal it,
    so the run proves which commit was tested and fails if main moved on. No checkout of a commit named by an input:
    that would run untrusted code in the cache scope of main (CodeQL actions/cache-poisoning)."""
    text = TEXT[name]
    assert re.search(r'workflow_dispatch:\n    inputs:\n      sha:', text)
    assert '[[ "$SHA" =~ ^[0-9a-f]{40}$ && "$SHA" == "$GITHUB_SHA" ]]' in text
    checkouts = re.findall(r'uses: actions/checkout@\S+.*\n        with:\n((?:          .*\n)+)', text)
    assert checkouts
    for block in checkouts:
        refs = re.findall(r'ref: (.*)', block)
        # only the publish job of a pushed tag checks out the previous release (offer test)
        assert refs in ([], ['${{ needs.previous-release.outputs.old }}']), (name, block)
        assert 'inputs.' not in block and 'steps.commit' not in block, (name, block)


@pytest.mark.parametrize('name', sorted(TEXT))
def test_inputs_never_reach_a_script_directly(name):
    for line in TEXT[name].splitlines():
        if '${{ inputs.' in line:
            assert re.fullmatch(r'\s+[\w-]+: \$\{\{ inputs\.\w+ \}\}(\s+#.*)?', line), f'{name}: {line.strip()}'


def _requirements(path: Path):
    entries, current = [], ''
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        current += line.rstrip('\\').strip() + ' '
        if not line.rstrip().endswith('\\'):
            entries.append(current.strip()); current = ''
    return entries


LOCKS = [ROOT / 'packaging' / 'requirements-lock-windows.txt', *sorted((ROOT / 'requirements').glob('*.txt'))]


@pytest.mark.parametrize('lock', LOCKS, ids=lambda p: p.name)
def test_locks_pin_every_package_with_hashes(lock):
    entries = _requirements(lock)
    assert entries
    for entry in entries:
        assert re.match(r'[A-Za-z0-9_.-]+==\S+ ', entry), entry
        assert re.search(r'--hash=sha256:[0-9a-f]{64}', entry), entry


def test_ci_and_release_build_install_only_from_hash_locks():
    tests = TEXT['tests.yml']
    assert '--require-hashes -r requirements/test-lock-windows-py' in tests and '.[dev]' not in tests
    assert 'pip install --no-deps -e .' in tests
    build = (ROOT / 'build_release.ps1').read_text(encoding='utf-8-sig')
    assert "pip install --require-hashes -r (Join-Path $PSScriptRoot 'packaging\\requirements-lock-windows.txt')" in build
    security = TEXT['security.yml']
    assert '--require-hashes -r requirements/security-tools-lock-linux-py312.txt' in security
    assert 'pip-audit' in security and 'cyclonedx-py' in security
