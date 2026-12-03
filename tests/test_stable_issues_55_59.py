"""1.21.0 Stable: issues #55-#59 from the final review (synthetic data and temporary folders only)."""
import hashlib
import json
import os
import threading

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

import pytest

from ecu_studio.core import library as library_module
from ecu_studio.core.demo import generate_demo
from ecu_studio.core.definitions import import_definitions
from ecu_studio.core.library import MapLibrary
from ecu_studio.core.model import BinaryImage


# --- #59 fingerprint library: two writers must not lose confirmed entries ---------------------------------------

def _demo_maps(tmp_path):
    binary, csv_path = generate_demo(str(tmp_path))
    image = BinaryImage.from_file(str(binary))
    maps = import_definitions(str(csv_path), image.size)
    for m in maps:
        m.verified = True
    return image, maps


def test_two_library_instances_keep_both_confirmed_entries(tmp_path):
    image, (first, second) = _demo_maps(tmp_path)
    path = tmp_path / 'fingerprints.json'
    a, b = MapLibrary(path), MapLibrary(path)            # both read the same (empty) library
    a.add(image, first)
    b.add(image, second)                                   # stale snapshot: must not drop a's entry
    names = {s.name for s in MapLibrary(path).signatures}
    assert names == {first.name, second.name}
    a.add(image, first)                                    # a again, still without b's entry in memory
    assert {s.name for s in MapLibrary(path).signatures} == {first.name, second.name}
    assert len(MapLibrary(path).signatures) == 2           # no duplicates
    assert not list(tmp_path.glob('*.tmp')) and not list(tmp_path.glob('*.lock'))


def test_same_bytes_keep_the_metadata_saved_first(tmp_path):
    image, (first, _) = _demo_maps(tmp_path)
    path = tmp_path / 'fingerprints.json'
    a, b = MapLibrary(path), MapLibrary(path)
    a.add(image, first)
    first.name = 'anderer Name'
    b.add(image, first)
    assert [s.name for s in MapLibrary(path).signatures] == [a.signatures[0].name]


def test_simultaneous_writers_lose_nothing(tmp_path):
    image, maps = _demo_maps(tmp_path)
    path = tmp_path / 'fingerprints.json'
    libraries = [MapLibrary(path) for _ in maps]
    errors = []

    def write(lib, m):
        try:
            lib.add(image, m)
        except Exception as exc:                            # pragma: no cover - reported below
            errors.append(exc)

    threads = [threading.Thread(target=write, args=pair) for pair in zip(libraries, maps)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert not errors
    assert {s.name for s in MapLibrary(path).signatures} == {m.name for m in maps}


def test_unreadable_library_on_disk_is_never_overwritten(tmp_path):
    image, (first, _) = _demo_maps(tmp_path)
    path = tmp_path / 'fingerprints.json'
    lib = MapLibrary(path)
    path.write_text('{"format": 99}', encoding='utf-8')     # damaged by someone else meanwhile
    with pytest.raises(ValueError):
        lib.add(image, first)
    assert path.read_text(encoding='utf-8') == '{"format": 99}'


def test_busy_lock_reports_instead_of_writing(tmp_path, monkeypatch):
    image, (first, _) = _demo_maps(tmp_path)
    path = tmp_path / 'fingerprints.json'
    MapLibrary(path).add(image, first)
    before = path.read_bytes()
    (tmp_path / 'fingerprints.json.lock').write_text('1', encoding='utf-8')
    monkeypatch.setattr(library_module, 'LOCK_TIMEOUT', 0.2)
    with pytest.raises(OSError, match='anderen Fenster'):
        MapLibrary(path).save()
    assert path.read_bytes() == before
    old = os.path.getmtime(tmp_path / 'fingerprints.json.lock') - 1000
    os.utime(tmp_path / 'fingerprints.json.lock', (old, old))    # left over from a crash: taken over
    MapLibrary(path).save()
    assert json.loads(path.read_text(encoding='utf-8'))['signatures']


# --- #58 definition editor: units invalidate a review; a reconfirmation covers only the draft it was given for -----

@pytest.mark.parametrize('fields', [{'unit': 'kPa'}, {'axis_x_unit': 'rpm'}, {'axis_y_unit': 'kg/h'}])
def test_unit_change_resets_review_unless_reconfirmed(fields):
    from ecu_studio.core.definition_edit import propose
    from tests.test_definition_edit_and_xdf_export import _image, _maps, _verified
    image, m = _image(), _verified(_maps()[0])
    p = propose(image, m, dict(fields, verified=True))
    assert not p.proposed.verified and any('Prüfstatus zurückgesetzt' in w for w in p.warnings)
    assert propose(image, m, dict(fields, verified=True), reconfirmed=True).proposed.verified
    assert propose(image, m, {'name': 'neu', 'verified': True}).proposed.verified       # text only: kept


def test_dialog_reconfirmation_is_void_after_a_later_change(window):
    from ecu_studio.ui.definition_dialog import DefinitionDialog
    window.maps[0].verified = True
    d = DefinitionDialog(window.image, window.maps[0], window)
    assert d.check() and d.proposal.proposed.verified                  # unchanged: review kept
    d.unit.setText('kPa')
    assert d.check() and not d.proposal.proposed.verified and not d.verified.isChecked()
    d.verified.click()                                                  # re-confirms the draft with kPa
    assert d.check() and d.proposal.proposed.verified
    d.offset.setText('0x102')                                           # later change of the confirmed draft
    assert d.check() and not d.proposal.proposed.verified and not d.verified.isChecked()
    assert 'Prüfstatus zurückgesetzt' in d.result.text()
    d.verified.click()                                                  # explicit new review of this draft
    assert d.check() and d.proposal.proposed.verified
    d.axis_x['unit'].setText('rpm')
    assert d.check() and not d.proposal.proposed.verified



# --- #57 smart transfer: declared axis roles must agree, also without resampling ----------------------------------

def _transfer_pair(**roles):
    from dataclasses import replace
    from tests.test_next_core import images
    source, target, m, t = images()
    m = replace(m, axis_x_unit='rpm', axis_y_unit='rpm')          # same unit on both axes (worst case)
    t = replace(t, axis_x_unit='rpm', axis_y_unit='rpm')
    m = replace(m, axis_x_channel=roles.get('mx', ''), axis_y_channel=roles.get('my', ''))
    t = replace(t, axis_x_channel=roles.get('tx', ''), axis_y_channel=roles.get('ty', ''))
    return source, target, m, t


@pytest.mark.parametrize('roles, expected', [
    ({'mx': 'rpm', 'my': 'rpm2', 'tx': 'rpm', 'ty': 'rpm3'}, 'Unterschiedliche Achsenrollen: Y'),
    ({'mx': 'engine', 'my': 'turbine', 'tx': 'turbine', 'ty': 'engine'}, 'Unterschiedliche Achsenrollen: X'),
    ({'mx': 'engine', 'ty': 'engine'}, 'Achsenrollen vertauscht'),       # same role on the other axis
])
def test_conflicting_axis_roles_block_a_direct_transfer(roles, expected):
    from tests.test_next_core import plan
    source, target, m, t = _transfer_pair(**roles)
    item = plan(source, target, m, t).maps[0]
    assert item.status == 'conflict' and item.evidence == expected and not item.cells


def test_matching_or_missing_axis_roles_keep_the_direct_transfer():
    from ecu_studio.core.smart_transfer import ROLES_NOT_COMPARED
    from tests.test_next_core import plan
    source, target, m, t = _transfer_pair(mx='engine', my='turbine', tx='engine', ty='turbine')
    item = plan(source, target, m, t).maps[0]
    assert item.status == 'ready' and item.cells and ROLES_NOT_COMPARED not in item.evidence
    source, target, m, t = _transfer_pair()                                  # no roles: nothing invented
    item = plan(source, target, m, t).maps[0]
    assert item.status == 'ready' and item.cells and item.evidence.endswith(ROLES_NOT_COMPARED)


def test_conflicting_axis_roles_also_block_an_interpolated_transfer():
    from dataclasses import replace
    from tests.test_next_core import plan
    source, target, m, t = _transfer_pair(mx='engine', my='turbine', tx='engine', ty='intake')
    t = replace(t, axes_x=[1200, 1800])
    item = plan(source, target, m, t, interpolate=True).maps[0]
    assert item.status == 'conflict' and item.evidence == 'Unterschiedliche Achsenrollen: Y'


# --- #56 project recovery: an oversized file at the original's path is a recovery case, not a dead end ----------

ORIGINAL_SHA = hashlib.sha256(bytes(range(256)) * 16).hexdigest()


def _saved_project(tmp_path):
    from tests.test_stable_robustness import _project
    return _project(tmp_path)


def test_oversized_replacement_is_never_read_and_offers_the_verified_backup(tmp_path, monkeypatch):
    from pathlib import Path
    from ecu_studio.core.model import MAX_IMAGE_BYTES, SourceMismatchError, read_project
    path, src = _saved_project(tmp_path)
    with open(src, 'r+b') as f:                                 # replaced by a (sparse) file above the limit
        f.truncate(MAX_IMAGE_BYTES + 1)
    read = []
    real = Path.read_bytes
    monkeypatch.setattr(Path, 'read_bytes', lambda self: (read.append(self.name), real(self))[1])
    with pytest.raises(SourceMismatchError) as info:
        read_project(str(path))
    assert info.value.reason == 'unsupported' and info.value.backup is not None
    project = read_project(str(path), use_backup=True)
    assert project['original'] == 'backup-recovered' and project['image'].digest == ORIGINAL_SHA
    assert src.name not in read                                 # the oversized file was never read into memory
    assert src.stat().st_size == MAX_IMAGE_BYTES + 1            # and it is not touched


def test_oversized_source_without_a_valid_backup_is_refused(tmp_path, monkeypatch):
    from ecu_studio.core import model
    from ecu_studio.core.model import SourceMismatchError, read_project
    path, src = _saved_project(tmp_path)
    monkeypatch.setattr(model, 'MAX_IMAGE_BYTES', 5000)          # mocked size check (synthetic 4 KiB original)
    src.write_bytes(b'\x00' * 8192)
    backup = model._project_backup(str(path), json.loads(path.read_text(encoding='utf-8')))
    backup.write_bytes(b'\x01' * 4096)                         # wrong bytes in the backup: never accepted
    with pytest.raises(ValueError, match='Sicherheitsstopp') as info:
        read_project(str(path), use_backup=True)
    assert not isinstance(info.value, SourceMismatchError) or info.value.backup is None
    backup.unlink()                                             # no backup at all
    with pytest.raises(FileNotFoundError):
        read_project(str(path), use_backup=True)


def test_oversized_backup_is_never_accepted(tmp_path, monkeypatch):
    from ecu_studio.core import model
    from ecu_studio.core.model import UnsupportedFileError, read_project
    path, src = _saved_project(tmp_path)
    monkeypatch.setattr(model, 'MAX_IMAGE_BYTES', 1000)          # both source and backup now above the limit
    with pytest.raises(UnsupportedFileError):
        read_project(str(path), use_backup=True)


def test_window_names_the_size_limit_before_opening_from_the_backup(tmp_path, monkeypatch):
    from PySide6.QtWidgets import QMessageBox
    from ecu_studio.core import model
    from tests.test_stable_robustness import _window
    path, src = _saved_project(tmp_path)
    monkeypatch.setattr(model, 'MAX_IMAGE_BYTES', 5000)
    src.write_bytes(b'\x00' * 8192)
    asked = []
    monkeypatch.setattr(QMessageBox, 'question',
                        lambda *a, **k: (asked.append(a[2]), QMessageBox.StandardButton.Yes)[1])
    w = _window()
    try:
        assert w.open_project_file(str(path)) is True and w.image.digest == ORIGINAL_SHA
        assert '128 MiB' in asked[0] and 'geprüfte Sicherung' in asked[0]
    finally:
        w.image = None
        w.close()


# --- #55 autosave: recovery copies never collide with explicit saves or with other sessions -------------------------

def _recovery_files():
    from pathlib import Path
    return sorted((Path.home() / '.ecu_studio_ai' / 'recovery').glob('*.ecustudio'))


def _digests(*paths):
    return [hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None for p in paths]


def _session(source, project_path=None):
    from ecu_studio.core.model import MapDefinition
    from tests.test_stable_robustness import _window
    w = _window()
    w.load_state(BinaryImage.from_file(str(source)), [MapDefinition('KF', 0x100, 4, 4, 'u8')], [], '',
                 str(project_path) if project_path else None)
    w.saved_fingerprint = w.project_state()
    return w


def _close(*windows):
    for w in windows:
        w.saved_fingerprint = w.project_state()
        w.image = None
        w.close()


def test_autosave_never_touches_an_explicit_project_named_like_the_old_recovery_file(tmp_path):
    from ecu_studio.core.model import load_project, save_project
    path, src = _saved_project(tmp_path)                          # explicitly saved project p.ecustudio ...
    other = tmp_path / 'p.recovery.ecustudio'                     # ... and a different one at the old recovery name
    image = BinaryImage.from_file(str(src))
    save_project(str(other), image, [], [{'label': 'fremd', 'offset': 1}], 'anderes Projekt')
    save_project(str(other), image, [], [{'label': 'fremd', 'offset': 2}], 'anderes Projekt 2')   # with .bak
    guarded = [other, other.with_name(other.name + '.bak'), path, src]
    before = _digests(*guarded)
    w = _session(src, path)
    try:
        for note in ('erste Änderung', 'zweite Änderung'):          # repeated autosaves
            w.notes.setPlainText(note)
            w.autosave()
        assert _digests(*guarded) == before
        files = _recovery_files()
        assert len(files) == 1 and files[0].name.startswith('p-' + ORIGINAL_SHA[:12] + '-')
        assert load_project(str(files[0]))[3] == 'zweite Änderung'
        assert str(files[0]) in w.statusBar().currentMessage()      # the user is told where the copy is
    finally:
        _close(w)


def test_two_unsaved_sessions_with_the_same_firmware_keep_separate_recovery_files(tmp_path):
    from ecu_studio.core.model import load_project
    _, src = _saved_project(tmp_path)
    a, b = _session(src), _session(src)
    try:
        a.notes.setPlainText('Sitzung A')
        b.notes.setPlainText('Sitzung B')
        a.autosave()
        b.autosave()
        a.autosave()
        files = _recovery_files()
        assert len(files) == 2 and {load_project(str(f))[3] for f in files} == {'Sitzung A', 'Sitzung B'}
        assert all(f.name.startswith('unbenannt-' + ORIGINAL_SHA[:12] + '-') for f in files)
        assert _digests(src) == [ORIGINAL_SHA]                       # the source firmware is never written
    finally:
        _close(a, b)


def test_a_recovery_file_changed_by_someone_else_is_preserved(tmp_path):
    from ecu_studio.core.model import load_project
    _, src = _saved_project(tmp_path)
    w = _session(src)
    try:
        w.notes.setPlainText('eins')
        w.autosave()
        (first,) = _recovery_files()
        first.write_text('fremder Inhalt', encoding='utf-8')         # no longer the bytes this window wrote
        w.notes.setPlainText('zwei')
        w.autosave()
        assert first.read_text(encoding='utf-8') == 'fremder Inhalt'
        (second,) = [f for f in _recovery_files() if f != first]
        assert load_project(str(second))[3] == 'zwei'
    finally:
        _close(w)


def test_recovery_file_restores_the_unsaved_work_in_a_new_window(tmp_path):
    """The file named in the status bar opens like any project and brings back bytes, maps, bookmarks and notes."""
    path, src = _saved_project(tmp_path)
    w = _session(src, path)
    try:
        w.image.write(0x10, b'\xAB')                                  # unsaved byte change ...
        w.bookmarks = [{'label': 'neu', 'offset': 32}]
        w.notes.setPlainText('ungespeichert')                         # ... bookmark and note
        w.autosave()
        (recovery,) = _recovery_files()
        assert str(recovery) in w.statusBar().currentMessage()
        expected = (w.image.byte(0x10), [m.asdict() for m in w.maps])
    finally:
        _close(w)
    fresh = _session(src)
    try:
        assert fresh.open_project_file(str(recovery)) is True
        assert (fresh.image.byte(0x10), [m.asdict() for m in fresh.maps]) == expected
        assert fresh.bookmarks == [{'label': 'neu', 'offset': 32}] and fresh.notes.toPlainText() == 'ungespeichert'
        assert fresh.image.digest == ORIGINAL_SHA and _digests(src) == [ORIGINAL_SHA]   # original untouched
    finally:
        _close(fresh)


from tests.test_definition_dialog_ui import window  # noqa: E402,F401  (fixture: main window with two maps)
