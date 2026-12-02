"""1.21.0 Stable release gate: start with damaged local data (#42), isolated self-check (#46), project loading that
validates everything before replacing the workspace (#45) and recovery from the project's verified backup (#49).

All files are synthetic and live in the temporary home of the test (tests/conftest.py)."""
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest
from PySide6.QtWidgets import QApplication, QMessageBox

from ecu_studio.core.model import BinaryImage, MapDefinition, save_project, read_project, SourceMismatchError

SRC = str(Path(__file__).resolve().parents[1] / 'src')


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _stores():
    home = Path.home() / '.ecu_studio_ai'
    local = Path(os.environ['LOCALAPPDATA']) / 'ECUStudioAI'
    return home / 'recognition-v1.sqlite3', local / 'fingerprints.json', home / 'projects.sqlite3'


def _window():
    QApplication.instance() or QApplication([])
    from ecu_studio.ui.main_window import Window
    return Window()


# ---- #42: damaged, newer or inaccessible stores -------------------------------------------------------------------
def test_window_opens_with_damaged_stores_and_leaves_them_untouched(monkeypatch):
    catalog, library, projects = _stores()
    for p in (catalog, library):
        p.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(catalog) as c:                        # a database from a newer program version
        c.execute('PRAGMA user_version=99')
    library.write_text('{"format": 1, "signatures": [ kaputt', encoding='utf-8')
    projects.write_bytes(b'kein SQLite, sondern Text' * 40)
    before = {p: _digest(p) for p in (catalog, library, projects)}
    w = _window()
    try:
        assert [p.component for p in w.storage.problems] == ['Definitionsdatenbank', 'Fingerprint-Bibliothek',
                                                             'Projektverzeichnis']
        assert all(str(p.path) in {str(catalog), str(library), str(projects)} for p in w.storage.problems)
        # the replacements are usable and write only into their own temporary folder
        assert w.library.path.parent == w.storage.folder() and w.project_store.path.parent == w.storage.folder()
        w.library.save()
        w.project_store.search('') if hasattr(w.project_store, 'search') else None
        shown = []
        monkeypatch.setattr(QMessageBox, 'warning', lambda *a, **k: shown.append(a[2]))
        assert w.report_storage_problems() is True
        assert 'nicht gelöscht oder verändert' in shown[0] and str(library) in shown[0]
    finally:
        w.close()
    assert {p: _digest(p) for p in (catalog, library, projects)} == before      # nothing deleted or repaired
    log = Path(os.environ['LOCALAPPDATA']) / 'ECUStudioAI' / 'logs' / 'startup.log'
    assert 'Fingerprint-Bibliothek' in log.read_text(encoding='utf-8')


def test_inaccessible_profile_folder_and_locked_database_do_not_stop_the_start():
    catalog, _, projects = _stores()
    home = catalog.parent
    home.parent.mkdir(parents=True, exist_ok=True)
    if home.is_dir():
        for p in home.iterdir():
            p.unlink()
        home.rmdir()
    home.write_bytes(b'')                    # a file where the folder must be: mkdir fails like a missing right
    try:
        w = _window()
        try:
            assert {p.component for p in w.storage.problems} == {'Definitionsdatenbank', 'Projektverzeichnis'}
        finally:
            w.close()
    finally:
        home.unlink()
    from ecu_studio.core.project_store import ProjectStore
    from ecu_studio.core.startup_log import DegradedStorage
    ProjectStore(projects)                   # valid database, then locked exclusively by another program
    lock = sqlite3.connect(projects, timeout=0)
    lock.execute('PRAGMA locking_mode=EXCLUSIVE')
    lock.execute('BEGIN EXCLUSIVE')
    try:
        storage = DegradedStorage()
        store = storage.open('Projektverzeichnis', projects, lambda: ProjectStore(projects),
                             lambda folder: ProjectStore(folder / 'projects.sqlite3'))
        assert storage.problems and 'locked' in storage.problems[0].error and store.path != projects
    finally:
        lock.rollback(); lock.close()


def test_clean_profile_starts_without_degraded_mode():
    w = _window()
    try:
        assert w.storage.problems == [] and w.report_storage_problems() is False
    finally:
        w.close()


def test_unexpected_window_failure_is_shown_and_logged(monkeypatch):
    from ecu_studio import main
    shown = []
    monkeypatch.setattr(QMessageBox, 'critical', lambda *a, **k: shown.append(a[2]))
    try:
        raise RuntimeError('Testfehler beim Aufbau')
    except RuntimeError:
        assert main.startup_failed() == 1
    log = Path(os.environ['LOCALAPPDATA']) / 'ECUStudioAI' / 'logs' / 'startup.log'
    assert 'Testfehler beim Aufbau' in log.read_text(encoding='utf-8') and str(log) in shown[0]


# ---- #46: the updater's self-check never touches user data ---------------------------------------------------------
def test_self_check_uses_only_throw_away_storage_and_ignores_damaged_user_data(tmp_path):
    home, local = tmp_path / 'home', tmp_path / 'local'
    stores = [home / '.ecu_studio_ai' / 'recognition-v1.sqlite3', home / '.ecu_studio_ai' / 'projects.sqlite3',
              local / 'ECUStudioAI' / 'fingerprints.json']
    for p in stores:
        p.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(stores[0]) as c:     # old schema: a normal start would migrate it
        c.execute('CREATE TABLE firmware(sha TEXT PRIMARY KEY)')
        c.execute('PRAGMA user_version=1')
    stores[1].write_bytes(b'not sqlite' * 10)
    stores[2].write_text('{kaputt', encoding='utf-8')
    before = {p: _digest(p) for p in stores}
    settings = tmp_path / 'user-settings'
    env = dict(os.environ, PYTHONPATH=SRC, USERPROFILE=str(home), HOME=str(home), LOCALAPPDATA=str(local),
               ECU_STUDIO_SETTINGS_DIR=str(settings))
    env.pop('ECU_STUDIO_TEST_PROFILE', None)                     # like the real updater: no test profile set
    out = subprocess.run([sys.executable, '-c', 'import sys; from ecu_studio import main; sys.exit(main.self_check())'],
                         capture_output=True, text=True, env=env, timeout=180)
    assert out.returncode == 0, out.stderr
    assert {p: _digest(p) for p in stores} == before              # no migration, no repair, no new rows
    assert sorted(p.name for p in (home / '.ecu_studio_ai').iterdir()) == ['projects.sqlite3', 'recognition-v1.sqlite3']
    assert not (local / 'ECUStudioAI' / 'logs').exists()          # it did not even need the degraded mode
    assert not settings.exists()                                  # nor the user's settings


# ---- #45: a project is opened completely or not at all ---------------------------------------------------------
def _project(tmp_path, name='p.ecustudio', **extra):
    raw = bytes(range(256)) * 16
    src = tmp_path / 'orig.bin'
    if not src.exists():
        src.write_bytes(raw)
    image = BinaryImage.from_file(str(src))
    path = tmp_path / name
    save_project(str(path), image, [MapDefinition('KF', 0x100, 4, 4, 'u8')], [{'label': 'A', 'offset': 16}], 'Notiz')
    if extra:
        from ecu_studio.core.storage import canonical_digest
        data = json.loads(path.read_text(encoding='utf-8'))
        data.update(extra)
        data['integrity_sha256'] = canonical_digest(data)
        path.write_text(json.dumps(data), encoding='utf-8')
    return path, src


@pytest.mark.parametrize('bad', [
    {'bookmarks': [{'label': 'x', 'offset': 'zehn'}]}, {'bookmarks': [{'offset': 4}]},
    {'bookmarks': [{'label': 'x', 'offset': 10 ** 9}]}, {'bookmarks': 'kaputt'},
    {'reviews': [{'decision': 'vielleicht'}]}, {'snapshots': [{'schema': 7}]}, {'maps': {'KF': 1}}])
def test_malformed_section_fails_before_anything_is_returned(tmp_path, bad):
    path, _ = _project(tmp_path, **bad)
    with pytest.raises(ValueError):
        read_project(str(path))


def test_failed_open_keeps_the_current_workspace(tmp_path, monkeypatch):
    good, _ = _project(tmp_path)
    broken, _ = _project(tmp_path, 'broken.ecustudio', reviews=[{'decision': 'vielleicht'}])
    w = _window()
    try:
        w.open_project_file(str(good))
        w.notes.setPlainText('ungespeicherte Notiz')
        state = (w.image, list(w.maps), list(w.bookmarks), w.notes.toPlainText(), w.project_path, w.saved_fingerprint)
        with pytest.raises(ValueError):
            w.open_project_file(str(broken))
        assert (w.image, list(w.maps), list(w.bookmarks), w.notes.toPlainText(), w.project_path,
                w.saved_fingerprint) == state
    finally:
        w.image = None
        w.close()


def test_older_project_without_new_sections_still_opens(tmp_path):
    path, _ = _project(tmp_path)
    data = json.loads(path.read_text(encoding='utf-8'))
    for key in ('integrity_sha256', 'journal', 'snapshots', 'reviews'):
        data.pop(key, None)
    path.write_text(json.dumps(data), encoding='utf-8')
    project = read_project(str(path))
    assert project['bookmarks'] == [{'label': 'A', 'offset': 16}] and project['reviews'] == [] and project['original'] == 'source'


# ---- #49: recovery from the hash-verified original backup -----------------------------------------------------------
def test_changed_original_offers_the_verified_backup_and_never_accepts_wrong_bytes(tmp_path):
    path, src = _project(tmp_path)
    src.write_bytes(b'\x00' * 4096)                          # replaced by other bytes after saving
    with pytest.raises(SourceMismatchError) as info:
        read_project(str(path))
    assert info.value.backup is not None and info.value.reason == 'mismatch'
    project = read_project(str(path), use_backup=True)
    assert project['original'] == 'backup-recovered' and project['image'].digest == hashlib.sha256(bytes(range(256)) * 16).hexdigest()
    assert src.read_bytes() == b'\x00' * 4096                # the external file is not touched
    backup = info.value.backup
    backup.write_bytes(b'\x01' * 4096)                        # wrong backup too: the safety stop stays
    with pytest.raises(SourceMismatchError) as again:
        read_project(str(path), use_backup=True)
    assert again.value.backup is None


def test_missing_original_still_uses_the_backup_and_escaping_backup_names_are_refused(tmp_path):
    path, src = _project(tmp_path)
    src.unlink()
    assert read_project(str(path))['original'] == 'backup'
    from ecu_studio.core.storage import canonical_digest
    data = json.loads(path.read_text(encoding='utf-8'))
    data['original_backup'] = '../orig.bin'                   # outside .ecustudio-originals
    data['integrity_sha256'] = canonical_digest(data)
    path.write_text(json.dumps(data), encoding='utf-8')
    with pytest.raises(FileNotFoundError):
        read_project(str(path))


def test_window_asks_before_opening_from_the_backup(tmp_path, monkeypatch):
    path, src = _project(tmp_path)
    src.write_bytes(b'\x00' * 4096)
    answers = iter([QMessageBox.StandardButton.No, QMessageBox.StandardButton.Yes])
    asked = []
    monkeypatch.setattr(QMessageBox, 'question', lambda *a, **k: (asked.append(a[2]), next(answers))[1])
    w = _window()
    try:
        assert w.open_project_file(str(path)) is False and w.image is None      # declined: nothing opened
        assert w.open_project_file(str(path)) is True and w.image is not None
        assert 'geprüfte Sicherung' in asked[0] and 'nicht verändert' in asked[0]
    finally:
        w.image = None
        w.close()
