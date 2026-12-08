"""Release workflow regressions: title, bilingual notes, conflicting versions, publish gate.

Background (1.20.0): the workflow published the title "ECU Studio AI 1.20.0" (without "v") and only the German
CHANGELOG section; both were corrected by hand afterwards. These tests keep that from happening again.
"""
import json
import re
from pathlib import Path

import pytest

from ecu_studio.core import updates
from ecu_studio.tools.release_notes import (absolute_links, bilingual_sections, build_body, check_package, main,
                                            release_title)

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / '.github' / 'workflows' / 'release.yml').read_text(encoding='utf-8')

CHANGELOG = '## Unveröffentlicht\n- offen\n\n## 2.0.0 (01.12.2026)\n\n- Neu: [Doku](docs/X.md)\n\n## 1.9.0\n- alt\n'
DOC = ('# ECU Studio AI 2.0.0 – Release Notes\n\nKopf\n\n---\n\n## Deutsch\n\nText\n\n### Neu\n- A\n\n'
       '### Bekannte Einschränkungen\n- B\n\n---\n\n## English\n\nText\n\n### New\n- A, see [Notes](CHECKSUMMEN.md#x)\n\n'
       '### Known limitations\n- B\n')


def test_release_title_is_always_ecu_studio_ai_v_version():
    assert release_title('v2.0.0', '2.0.0') == 'ECU Studio AI v2.0.0'
    for tag, version in (('2.0.0', '2.0.0'), ('v2.0.0-rc1', '2.0.0'), ('v2.0.1', '2.0.0')):
        with pytest.raises(ValueError):
            release_title(tag, version)


def test_workflow_publishes_the_generated_title_and_verifies_it():
    assert '--title "$(cat dist/release-title.txt)"' in WORKFLOW
    # 1.21.0: the artifact check (tools/release_guard.py assets) compares the title with the tag's expected title
    # ("ECU Studio AI v1.2.3", a candidate with " (Vorabversion / Pre-release)"); the published name is compared too.
    assert 'release_guard assets dist "$TAG"' in WORKFLOW
    assert '--json name --jq .name)" = "$(cat dist/release-title.txt)"' in WORKFLOW
    # The wrong title of 1.20.0 must not come back.
    assert '--title "ECU Studio AI $version"' not in WORKFLOW


def test_body_has_german_notes_first_then_english_with_absolute_links():
    body = build_body(CHANGELOG, DOC, 'v2.0.0', '2.0.0')
    german, rest = body.split('\n---\n', 1)
    assert german.strip() == '- Neu: [Doku](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v2.0.0/docs/X.md)'
    assert '\n## English\n' in rest and '### Known limitations' in rest
    assert '](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v2.0.0/docs/CHECKSUMMEN.md#x)' in rest
    assert 'ECU-Studio-AI-2.0.0-setup.exe' in rest and '<version>' not in body
    assert 'Installation:' in rest and 'unzip' in rest                       # German and English install hints
    # The in-app update dialog shows only the German notes, without footer or English part.
    payload = {'tag_name': 'v2.0.0', 'body': body, 'html_url': '', 'assets': [
        {'name': 'ECU-Studio-AI-2.0.0-windows-x64.zip', 'size': 1,
         'browser_download_url': 'https://github.com/PCTestAdmin/ECU-Studio-AI/releases/download/v2.0.0/ECU-Studio-AI-2.0.0-windows-x64.zip'},
        {'name': 'ECU-Studio-AI-2.0.0-windows-x64.zip.sha256', 'size': 1,
         'browser_download_url': 'https://github.com/PCTestAdmin/ECU-Studio-AI/releases/download/v2.0.0/ECU-Studio-AI-2.0.0-windows-x64.zip.sha256'}]}
    assert updates.parse_release(payload).notes == german.strip()


@pytest.mark.parametrize('doc, message', [
    (DOC.split('## English')[0], 'English'),                                             # translation missing
    (DOC.replace('### Known limitations\n- B\n', ''), 'unvollständig'),                  # translation incomplete
    (DOC.replace('## English\n\nText\n\n### New\n- A, see [Notes](CHECKSUMMEN.md#x)\n\n### Known limitations\n- B\n',
                 '## English\n\n'), 'English'),                                         # empty English section
    (DOC.replace('## Deutsch', '## German'), 'Deutsch'),
    (DOC.replace('2.0.0 – Release', '1.9.0 – Release'), 'Version 1.9.0'),                # notes of another version
    (DOC.replace('# ECU Studio AI 2.0.0 – Release Notes', '# Release Notes'), 'erste Zeile'),
])
def test_missing_or_incomplete_translation_and_wrong_version_fail(doc, message):
    with pytest.raises(ValueError, match=message):
        bilingual_sections(doc, '2.0.0')


def test_conflicting_versions_fail(tmp_path):
    with pytest.raises(ValueError, match='CHANGELOG'):
        build_body(CHANGELOG.replace('## 2.0.0', '## 2.0.1'), DOC, 'v2.0.0', '2.0.0')
    with pytest.raises(ValueError, match='passt nicht'):
        build_body(CHANGELOG, DOC, 'v2.0.0', '2.0.1')
    package = tmp_path / 'ECU-Studio-AI'
    package.mkdir()
    (package / 'VERSION.txt').write_text('2.0.0\n', encoding='ascii')
    (package / 'RUNTIME_INVENTORY.json').write_text(json.dumps({'format': 1, 'version': '2.0.0', 'files': []}))
    check_package(package, '2.0.0')
    for version_txt, inventory in (('1.9.0', '2.0.0'), ('2.0.0', '1.9.0')):
        (package / 'VERSION.txt').write_text(version_txt + '\n', encoding='ascii')
        (package / 'RUNTIME_INVENTORY.json').write_text(json.dumps({'format': 1, 'version': inventory, 'files': []}))
        with pytest.raises(ValueError, match='erwartet 2.0.0'):
            check_package(package, '2.0.0')
    with pytest.raises(ValueError, match='nicht lesbar'):
        check_package(tmp_path / 'fehlt', '2.0.0')


def test_command_fails_without_bilingual_notes_and_writes_title(tmp_path, monkeypatch):
    import ecu_studio.tools.release_notes as tool
    monkeypatch.setattr(tool, 'check_tag', lambda tag, version='2.0.0': '2.0.0')
    monkeypatch.setattr(tool, 'release_title', lambda tag, version='2.0.0': f'ECU Studio AI {tag}')
    monkeypatch.setattr(tool, 'pyproject_version', lambda root=None: '2.0.0')   # 1.21.0: pyproject is compared too
    changelog = tmp_path / 'CHANGELOG.md'
    changelog.write_text(CHANGELOG, encoding='utf-8')
    docs = tmp_path / 'docs'
    docs.mkdir()
    out, title = tmp_path / 'notes.md', tmp_path / 'title.txt'
    args = ['v2.0.0', '--out', str(out), '--title-out', str(title), '--changelog', str(changelog), '--docs', str(docs)]
    assert main(args) == 1 and not out.exists()                                  # RELEASE_NOTES_2.0.0.md missing
    (docs / 'RELEASE_NOTES_2.0.0.md').write_text(DOC.split('## English')[0], encoding='utf-8')
    assert main(args) == 1 and not out.exists()                                  # English part missing
    (docs / 'RELEASE_NOTES_2.0.0.md').write_text(DOC, encoding='utf-8')
    assert main(args) == 0
    assert title.read_text(encoding='utf-8') == 'ECU Studio AI v2.0.0\n' and '## English' in out.read_text(encoding='utf-8')
    assert b'\r\n' not in out.read_bytes()


def test_published_release_notes_of_1_20_0_build_the_published_body():
    """The real 1.20.0 notes produce the bilingual body that was published by hand (no relative links left)."""
    changelog = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
    doc = (ROOT / 'docs' / 'RELEASE_NOTES_1.20.0.md').read_text(encoding='utf-8')
    body = build_body(changelog, doc, 'v1.20.0', '1.20.0')
    assert body.count('\n## English\n') == 1 and '**Fünf Status:**' in body and 'Central checksum and integrity system' in body
    assert absolute_links('[a](b.md) [c](https://x) [d](#e)', 'v1', 'docs/') == (
        '[a](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v1/docs/b.md) [c](https://x) [d](#e)')


def test_workflow_gates():
    # Only a pushed tag publishes; a manual dry run on a fixed commit builds and tests but never publishes
    # (S6: no release-dry-run/** branches any more; a manual run started on a tag does not publish either).
    assert "tags: ['v*.*.*']" in WORKFLOW and 'workflow_dispatch:' in WORKFLOW and 'branches:' not in WORKFLOW
    assert "if: github.event_name == 'push' && github.ref_type == 'tag'" in _job('publish')
    # Firmware guard, model block, version checks, installer test, checksums and provenance before/after publishing.
    assert 'firmware_guard.py tree HEAD' in WORKFLOW
    assert '-m ecu_studio.tools.withdrawn' in WORKFLOW
    assert '--package dist/ECU-Studio-AI' in WORKFLOW and '(Get-Item $file).VersionInfo' in WORKFLOW
    assert '$info.ProductVersion' in WORKFLOW
    assert "release-test-user-file.txt" in WORKFLOW and 'DisplayVersion -ne $version' in WORKFLOW
    assert 'release_guard assets dist' in WORKFLOW and 'actions/attest-build-provenance' in WORKFLOW
    assert 'gh attestation verify' in WORKFLOW
    pub = _job('publish')
    assert pub.index('needs: [build, update-test, previous-release]') < pub.index('gh release create')


def _job(name: str) -> str:
    start = WORKFLOW.index(f'\n  {name}:\n')
    nxt = re.search(r'\n  [a-z][a-z-]*:\n', WORKFLOW[start + 1:])
    return WORKFLOW[start:start + 1 + nxt.start()] if nxt else WORKFLOW[start:]


def test_release_workflow_downloads_published_files_at_most_once():
    # Every download of a release file raises GitHub's public counter (docs/DOWNLOAD_STATISTICS.md).
    assert WORKFLOW.count('gh release download') == 0 and 'browser_download_url' not in WORKFLOW
    prev = _job('previous-release')
    assert 'actions/cache@' in prev and 'release_assets key' in prev and 'release_assets fetch' in prev
    assert '--ledger ledger/previous-release.jsonl' in prev and 'contents: read' in prev
    assert '--exclude-pre-releases' in prev and not re.search(r'^\s*pull_request(_target)?:', WORKFLOW, re.M)
    upd = _job('update-test')
    assert 'needs: [build, previous-release]' in upd and 'name: previous-release' in upd
    assert 'release_assets fetch --offline' in upd and '--dest old' in upd and 'ledger-update-test-' in upd
    # The installer test still checks the old setup.exe against its published checksum before running it.
    assert 'old\\*-setup.exe' in upd and '.sha256' in upd
    pub = _job('publish')
    assert 'release_assets verify-published' in pub and 'release_assets offer --src old-src/src' in pub
    assert pub.index('gh attestation verify') < pub.index('release_assets verify-published')
    assert 'ref: ${{ needs.previous-release.outputs.old }}' in pub


def test_no_workflow_downloads_release_files_directly():
    # Downloads of published files only through release_assets (cache, verification, ledger); no PR trigger.
    for path in (ROOT / '.github' / 'workflows').glob('*.yml'):
        text = path.read_text(encoding='utf-8')
        assert 'gh release download' not in text and 'browser_download_url' not in text, path.name
        if 'release_assets fetch' in text:
            assert not re.search(r'^\s*pull_request(_target)?:', text, re.M) and '--ledger' in text, path.name
    seed = (ROOT / '.github' / 'workflows' / 'release-asset-cache.yml').read_text(encoding='utf-8')
    assert 'schedule:' in seed and 'workflow_dispatch:' in seed and 'contents: read' in seed
    assert 'path: release-cache/${{ matrix.tag }}' in seed and 'release_assets key' in seed
    assert 'contents: write' not in seed and 'secrets.' not in seed
    # Export only on request in a manual run, only the verified cache directory, kept for one day.
    export = seed[seed.index('Export the verified copy'):]
    export = export[:export.index('\n      - ')]
    assert "if: github.event_name == 'workflow_dispatch' && inputs.export" in export
    assert 'path: release-cache/${{ matrix.tag }}' in export and 'retention-days: 1' in export
    assert seed.index('release_assets fetch') < seed.index('Export the verified copy')
    # A failing or unavailable Actions cache never fails a run: the fetch loads the files once instead.
    for path in (ROOT / '.github' / 'workflows').glob('*.yml'):
        lines = path.read_text(encoding='utf-8').splitlines()
        for i, line in enumerate(lines):
            if 'uses: actions/cache@' in line:
                assert 'continue-on-error: true' in lines[i + 1], f'{path.name}:{i + 1}'


def test_exactly_one_validation_download_per_new_release_after_all_digest_checks():
    pub = _job('publish')
    assert WORKFLOW.count('release_assets validate-download') == 1 and 'release_assets validate-download' in pub
    step = pub[pub.index('Validation download'):]
    step = step[:step.index('\n      - ')]
    assert "if: steps.plan.outputs.download == 'run'" in step and '--ledger ledger/publish.jsonl' in step
    assert '--record "$GITHUB_SHA"' in step
    assert pub.index('gh attestation verify') < pub.index('release_assets verify-published') \
        < pub.index('release_assets validate-download') < pub.index('release_assets offer')
    assert 'name: ledger-publish' in pub
    # The snapshot of all other releases no longer needs jq (and is the same code in the isolated simulation).
    assert 'jq -S' not in WORKFLOW and WORKFLOW.count('release_assets snapshot --exclude "$TAG"') == 2
    assert 'release_assets cache-check' in _job('previous-release')


def test_installer_qa_harness_always_uses_the_verified_cache():
    # The canonical harness lives on main and runs only manually on a fixed commit (S6, no qa/** branches).
    qa = (ROOT / '.github' / 'workflows' / 'installer-qa.yml').read_text(encoding='utf-8')
    assert 'workflow_dispatch:' in qa and not re.search(r'^\s*(push|pull_request(_target)?):', qa, re.M)
    assert '\n  previous-releases:\n' in qa and 'needs: [build, previous-releases]' in qa
    assert '-ReleaseCache "$PWD\\release-cache"' in qa and 'release_assets cache-check' in qa
    script = (ROOT / '.github' / 'qa' / 'installer_test.ps1').read_text(encoding='utf-8-sig')
    assert "[Parameter(Mandatory = $true)][string]$ReleaseCache" in script
    assert "'fetch', '--offline'" in script and '--ledger' in script
    for path in (ROOT / '.github' / 'qa').iterdir():
        text = path.read_text(encoding='utf-8-sig')
        assert 'gh release download' not in text and "'release', 'download'" not in text, path.name
        if path.suffix == '.ps1':        # staging_server.py only imitates GitHub on the runner (hosts file)
            assert 'releases/download' not in text and 'browser_download_url' not in text, path.name
    # Every published version a mode installs comes from the fetch job.
    tags = set(re.findall(r"= '(v[\d.]+(?:-rc\d+)?)'", script[script.index('$OldTag = @{'):].split('\n', 1)[0]))
    modes = re.search(r'mode: \[([^\]]+)\]', qa).group(1).replace(' ', '').split(',')
    fetched = set(re.findall(r'^\s+f (v[\d.]+(?:-rc\d+)?) ', qa, re.M))
    old_tags = re.search(r'\$OldTag = @\{([^}]+)\}', script).group(1)
    used = {t for m, t in re.findall(r"(\w+) = '(v[^']+)'", old_tags) if m in modes}
    assert used and used <= fetched, (used, fetched)
    assert tags >= used


def test_readme_shows_no_download_number_or_badge():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    # Owner decision 06.12.2026: the counters are too strongly influenced by our own automation; the README shows no
    # download figure at all, docs/DOWNLOAD_STATISTICS.md has the transparent numbers.
    for path in [ROOT / 'README.md'] + list(ROOT.glob('README.*.md')):
        text = path.read_text(encoding='utf-8')
        assert 'shields.io/github/downloads' not in text, path.name
        assert not re.search(r'(?i)(paket|package)\s*downloads', text), path.name
        assert not re.search(r'(?i)downloads?\D{0,60}\b\d{3,}\b', text), path.name


def test_an_existing_release_is_resumed_only_by_its_validation_record():
    # docs/DOWNLOAD_STATISTICS.md "Wiederaufnahme": the existence of a release never counts as successful validation.
    pub = _job('publish')
    assert 'statuses: write' in pub and 'skip=true' not in pub and 'steps.plan.outputs.skip' not in pub
    plan = pub[pub.index('id: plan'):]
    plan = plan[:plan.index('\n      - ')]
    assert 'release_assets resume-plan --tag "$TAG" --sha "$GITHUB_SHA"' in plan
    # every phase is pending BEFORE anything is created
    assert plan.index('--phase all --state pending') < pub.index('gh release create')
    for name in ('Build provenance', 'Publish GitHub release', 'Verify the published release',
                 'Published files equal the built ones'):
        step = pub[pub.index(name):]
        step = step[:step.index('\n      - ')]
        assert "if: steps.plan.outputs.create == 'true'" in step, name
    assert 'verify-published --tag "$TAG" --dist dist --record "$GITHUB_SHA"' in pub
    assert 'offer --src old-src/src --tag "$TAG" --record "$GITHUB_SHA"' in pub
    assert "if: failure() && (steps.plan.outputs.mode == 'new' || steps.plan.outputs.mode == 'resume')" in pub
    assert '--phase open --state failure' in pub


def test_cache_entries_seeded_on_main_are_exactly_the_ones_tags_and_qa_branches_restore():
    # A run may restore caches of its own ref and of main; key AND path must match (the cache version depends on the
    # path), and all jobs run on ubuntu-latest (same compression). docs/DOWNLOAD_STATISTICS.md, "Übernahme des Caches".
    seed = (ROOT / '.github' / 'workflows' / 'release-asset-cache.yml').read_text(encoding='utf-8')
    qa = (ROOT / '.github' / 'workflows' / 'installer-qa.yml').read_text(encoding='utf-8')
    seeded = {i['tag']: sorted(i['patterns'].split())
              for i in json.loads(re.search(r"QA_RELEASES: '(\[.*\])'", seed).group(1))}
    assert '"patterns": "*-setup.exe *-windows-x64.zip"}]' in seed          # plus the latest stable release
    assert 'path: release-cache/${{ matrix.tag }}' in seed and 'runs-on: ubuntu-latest' in seed
    prev = _job('previous-release')
    key_line = prev[prev.index('release_assets key'):].split('\n')[0]
    assert sorted(re.findall(r"--pattern '([^']+)'", key_line)) == ['*-setup.exe', '*-windows-x64.zip']
    assert 'path: release-cache/${{ steps.old.outputs.old }}' in prev and 'runs-on: ubuntu-latest' in prev
    keys = re.findall(r'echo "(\w+)=\$\(k (v[\w.\-]+) (.*?)\)"', qa)
    assert {tag for _, tag, _ in keys} == set(seeded)
    for var, tag, patterns in keys:
        assert sorted(re.findall(r"--pattern '([^']+)'", patterns)) == seeded[tag], tag
        assert f'path: release-cache/{tag}\n          key: ${{{{ steps.keys.outputs.{var} }}}}' in qa, tag
    qa_job = qa[qa.index('\n  previous-releases:\n'):]
    assert qa_job[:qa_job.index('steps:')].count('runs-on: ubuntu-latest') == 1
