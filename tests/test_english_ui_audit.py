"""English interface, checked in the running program (synthetic showcase image, no manufacturer data).

The main window and every analysis view and dialog are opened in English, with data in them: the right analysis
panel for maps of every origin, 2D/3D/hex views (painted text included), a guarded edit, the map editor and its
dialogs, version compare, mathematical map matching and the Smart Map Transfer preview. Every visible text,
tooltip, header, table cell, status message and message box is collected; none may still be German.

Nothing is hidden to pass: the walk reads what the program shows, and the only exceptions are data (the
synthetic file name) and quoted licence text, listed in ALLOWED.
"""
import json
import os
import re
import time
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from pathlib import Path
import pytest
from ecu_studio.core import i18n

UMLAUT = re.compile(r'[äöüÄÖÜß]')
FUNCTION_WORDS = re.compile(
    r'\b(und|oder|nicht|kein|keine|keinen|der|die|das|des|dem|den|mit|für|von|vom|zum|zur|ist|sind|wird|werden|'
    r'nur|auf|aus|bei|nach|über|unter|eine|einer|eines|einem|einen|auch|noch|bitte|Datei|Kennfeld\w*|Achse\w*|'
    r'Zelle\w*|Werte?|Quell\w*|Ziel\w*|Stand|Prüf\w*|geprüft|ungeprüft|Freigabe|Vorschau|Übernahme|Änderung\w*|'
    r'Hinweis|Fehler|Abbrechen|Schließen|Öffnen|Zeile|Spalte|Beleg\w*|Ja|Nein|ja|nein)\b')
ALLOWED = {
    'showcase_synthetisch.bin',                                   # file name of the synthetic image (data)
    'stand ready to extend this provision to those domains in future versions',   # GPL-3.0 text, English
}


def _vocabulary():
    """Words that occur in the catalog's German source texts but in none of its English translations."""
    entries = json.loads(Path(i18n.CATALOG).read_text(encoding='utf-8'))['entries']
    word = re.compile(r'[A-Za-zÄÖÜäöüß]{4,}')
    german = {w.lower() for k in entries for w in word.findall(k)}
    english = {w.lower() for v in entries.values() if v for w in word.findall(v)}
    return german - english


def _german(text, vocabulary):
    if not text or text in ALLOWED or not re.search(r'[A-Za-zÄÖÜäöüß]{3}', text):
        return False
    return bool(UMLAUT.search(text) or FUNCTION_WORDS.search(text)
                or any(w.lower() in vocabulary for w in re.findall(r'[A-Za-z]{4,}', text)))


@pytest.fixture
def english():
    i18n.set_language('en')
    yield
    i18n.set_language('de')


# -- translation rules behind the fixes ------------------------------------------------------------------------

def test_notes_made_of_several_sentences_are_translated_sentence_by_sentence(english):
    note = ('Layout-Hypothese: 16-Bit nx/ny, 16-Bit Achsen (big); keine physikalische Skalierung. '
            'Präzisionsprüfung: 2D-Oberflächenstruktur; normierte Kanten-Sprünge H=0.055, V=0.034. '
            'Reine Strukturwertung, KEIN bestätigter Kennfeldtyp. Synthetisch trainierter KI-Strukturwert 0.521; '
            'nicht auf echten ECU-/TCU-Holdouts validiert. Open-ECU-Preset-Rangwert 0.701; keine OEM-Funktionsbestätigung.')
    shown = i18n.t(note)
    assert shown.startswith('Layout hypothesis: 16-bit nx/ny') and 'normalised edge jumps H=0.055, V=0.034.' in shown
    assert shown.endswith('Open ECU preset rank score 0.701; no OEM function confirmation.')
    assert not _german(shown, _vocabulary())


def test_a_one_line_template_never_swallows_the_lines_of_a_tooltip(english):
    tip = ('Unbekannt\nStützstellen eines Kopf-Datensatzes (ungeprüft)\nX-Achse des Datensatzes @ 0x8000 mit Anzahl-Kopf.\n'
           'Strukturbeleg (Beweisart axis:record): Art des Belegs, keine Wahrscheinlichkeit; nicht unabhängig validiert.')
    lines = i18n.t(tip).split('\n')
    assert lines[2] == 'X axis of the record @ 0x8000 with count header.'
    assert lines[3].startswith('Structure evidence (evidence class axis:record): ')


def test_a_template_for_the_whole_status_line_comes_before_splitting_it(english):
    assert i18n.t('Maus: drehen / Neigung · Rad: Zoom · Farbe = Wert, Grau gestrichelt = ORI · echte X/Y-Achsen') == \
        'Mouse: rotate / tilt · wheel: zoom · colour = value, grey dashed = ORI · real X/Y axes'
    # parts still go one by one when no template covers the line (unchanged behaviour)
    assert i18n.t('16 × 16  ·  u16  ·  Unbekannt  ·  manuell geprüft') == '16 × 16  ·  u16  ·  Unknown  ·  manually verified'


def test_tree_widgets_and_widgets_added_to_an_open_window_are_translated(english):
    from PySide6.QtWidgets import QApplication, QPushButton, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget
    from ecu_studio.ui import i18n_qt
    app = QApplication.instance() or QApplication([])
    i18n_qt.install(app, 'en')
    window = QWidget()
    layout = QVBoxLayout(window)
    tree = QTreeWidget()
    tree.setHeaderLabels(['Gruppe / Kennfeld', 'Adresse', 'Größe'])
    node = QTreeWidgetItem(tree, ['Keine belastbare Gruppierung', '', ''])
    node.setToolTip(0, 'Die Funktion dieses Kennfelds ist nicht bestätigt.')
    layout.addWidget(tree)
    window.show(); app.processEvents()
    assert [tree.headerItem().text(i) for i in range(3)] == ['Group / map', 'Address', 'Size']
    assert node.text(0) == 'No reliable grouping' and node.toolTip(0) == 'The function of this map is not confirmed.'
    later = QPushButton('Auswahl bearbeiten …')          # e.g. an editor tab opened after the window
    layout.addWidget(later); later.show(); app.processEvents()
    assert later.text() == 'Edit selection …'
    window.close()


# -- the running program -----------------------------------------------------------------------------------------

def test_the_whole_english_interface_shows_no_german(tmp_path, monkeypatch, english):
    monkeypatch.setenv('LOCALAPPDATA', str(tmp_path))
    monkeypatch.setattr(Path, 'home', classmethod(lambda cls: tmp_path))
    from dataclasses import replace
    from PySide6.QtCore import QModelIndex, Qt
    from PySide6.QtGui import QPainter
    from PySide6.QtWidgets import (QAbstractButton, QAbstractItemView, QApplication, QComboBox, QDialog, QFileDialog,
                                   QGroupBox, QInputDialog, QLabel, QLineEdit, QMessageBox, QPlainTextEdit,
                                   QPushButton, QStatusBar, QTabWidget, QTextEdit, QTreeWidget,
                                   QTreeWidgetItemIterator, QWidget)
    from ecu_studio.ui import i18n_qt
    app = QApplication.instance() or QApplication([])
    i18n_qt.install(app, 'en')
    from ecu_studio.core.edit_guard import silent_approval, update_positions
    from ecu_studio.core.editing import plan_surface_edit
    from ecu_studio.core.model import BinaryImage
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    from ecu_studio.core.showcase import generate_showcase
    from ecu_studio.core.smart_transfer import FirmwareIdentity, plan_transfer
    from ecu_studio.core.workflows import apply_batch
    from ecu_studio.ui.main_window import Window
    from ecu_studio.ui.map_matching_dialog import MapMatchingDialog
    from ecu_studio.ui.next_dialogs import SmartTransferDialog
    from ecu_studio.ui.version_compare_dialog import VersionCompareDialog

    vocabulary = _vocabulary()
    found = {}
    area = {'now': 'main window'}

    def note(kind, text):
        for line in str(text or '').split('\n'):
            line = line.strip()
            if _german(line, vocabulary):
                found.setdefault(line, set()).add(f"{area['now']}: {kind}")

    def count(fn):
        try:
            return fn()
        except TypeError:
            try:
                return fn(QModelIndex())
            except TypeError:
                return 1

    def collect(root):
        app.processEvents()
        for w in [root] + root.findChildren(QWidget):
            if w is not root and not w.isVisibleTo(root):
                continue
            note('tooltip', w.toolTip())
            if isinstance(w, QLabel):
                note('label', w.text())
            elif isinstance(w, QAbstractButton):
                note('button', w.text())
            elif isinstance(w, QGroupBox):
                note('group', w.title())
            elif isinstance(w, QLineEdit):
                note('placeholder', w.placeholderText())
            elif isinstance(w, (QTextEdit, QPlainTextEdit)):
                note('text', w.toPlainText())
            elif isinstance(w, QComboBox):
                for i in range(w.count()):
                    note('combo', w.view().model().index(i, 0).data())
            elif isinstance(w, QTabWidget):
                for i in range(w.count()):
                    note('tab', w.tabText(i)); note('tab tooltip', w.tabToolTip(i))
            if isinstance(w, QTreeWidget):
                it = QTreeWidgetItemIterator(w)
                while it.value() is not None:
                    for c in range(it.value().columnCount()):
                        note('tree', it.value().text(c)); note('tree tooltip', it.value().toolTip(c))
                    it += 1
            elif isinstance(w, QAbstractItemView) and w.model() is not None:
                model = w.model()
                for orient, n in ((Qt.Orientation.Horizontal, count(model.columnCount)),
                                  (Qt.Orientation.Vertical, min(count(model.rowCount), 40))):
                    for i in range(n):
                        note('header', model.headerData(i, orient, Qt.ItemDataRole.DisplayRole))
                for r in range(min(count(model.rowCount), 40)):
                    for c in range(min(count(model.columnCount), 16)):
                        idx = model.index(r, c)
                        note('cell', idx.data(Qt.ItemDataRole.DisplayRole))
                        note('cell tooltip', idx.data(Qt.ItemDataRole.ToolTipRole))
            if w.isWindow():
                note('title', w.windowTitle())
        if hasattr(root, 'menuBar'):
            def walk(menu):
                for a in menu.actions():
                    note('menu', a.text()); note('status tip', a.statusTip())
                    if a.toolTip() != a.text().replace('&', ''):
                        note('menu tooltip', a.toolTip())
                    if a.menu():
                        walk(a.menu())
            for a in root.menuBar().actions():
                note('menu', a.text())
                if a.menu():
                    walk(a.menu())

    # painted text (2D, 3D, hex, raw plot) and status messages, as shown
    draw, show_message = QPainter.drawText, QStatusBar.showMessage

    def painted(self, *a, **k):
        for x in a:
            if isinstance(x, str):
                note('painted', i18n.t(x))
        return draw(self, *a, **k)

    def status(self, text, *a, **k):
        note('status', i18n.t(text))
        return show_message(self, text, *a, **k)
    monkeypatch.setattr(QPainter, 'drawText', painted)
    monkeypatch.setattr(QStatusBar, 'showMessage', status)
    # dialogs are read instead of run; message, file and input dialogs record their texts
    monkeypatch.setattr(QDialog, 'exec', lambda self: (self.show(), collect(self), self.close(), 0)[-1])
    for name in ('information', 'warning', 'critical', 'question'):
        monkeypatch.setattr(QMessageBox, name, staticmethod(
            lambda parent, title, text, *a, **k: (note('message box', i18n.t(title)),
                                                  note('message box', i18n.t(str(text))),
                                                  QMessageBox.StandardButton.No)[-1]))
    for name in ('getOpenFileName', 'getSaveFileName', 'getOpenFileNames', 'getExistingDirectory'):
        monkeypatch.setattr(QFileDialog, name, staticmethod(
            lambda *a, _n=name, **k: ([note('file dialog', i18n.t(x)) for x in a if isinstance(x, str)],
                                      ([], '') if _n == 'getOpenFileNames' else
                                      '' if _n == 'getExistingDirectory' else ('', ''))[-1]))
    for name in ('getText', 'getInt', 'getDouble', 'getItem', 'getMultiLineText'):
        monkeypatch.setattr(QInputDialog, name, staticmethod(
            lambda *a, _n=name, **k: ([note('input dialog', i18n.t(x)) for x in a if isinstance(x, str)],
                                      (0, False) if _n == 'getInt' else ('', False))[-1]))

    def wait(done, timeout=120):
        end = time.time() + timeout
        while not done() and time.time() < end:
            app.processEvents(); time.sleep(0.02)
        assert done(), f"{area['now']}: background task did not finish"

    source = generate_showcase(str(tmp_path))
    image = BinaryImage.from_file(str(source))
    maps = scan_calibration_candidates(image, use_definitions=True)
    win = Window()
    win.resize(1440, 880)
    win.load_state(image, list(maps), [], '', None)
    win.show()

    def select(predicate):
        for i in range(win.catalog_model.rowCount()):
            index = win.catalog_model.index(i, 0)
            if predicate(win.maps[index.data(0x0100)]):
                win.map_list.setCurrentIndex(index); win.on_map_selection()
                return

    # the right analysis panel and every view tab for maps of each origin and shape
    kinds = set()
    for i in range(win.catalog_model.rowCount()):
        m = win.maps[win.catalog_model.index(i, 0).data(0x0100)]
        key = (m.source, m.rows > 1, m.cols > 1, m.kind)
        if key in kinds:
            continue
        kinds.add(key)
        select(lambda x, m=m: x is m)
        area['now'] = f'analysis panel ({m.source}, {m.rows}×{m.cols})'
        for tab in range(win.tabs.count()):
            win.tabs.setCurrentIndex(tab)
            win.tabs.currentWidget().grab()
        collect(win)
    # a guarded edit, the map editor and the hex view at the change
    area['now'] = '2D edit and hex view'
    select(lambda m: m.rows == 16 and m.cols == 16)
    selected = win.selected
    preview = plan_surface_edit(image, selected, 'add', cells=[(r, c) for r in range(5, 10) for c in range(6, 12)],
                                amount=6)
    apply_batch(image, preview, approval=silent_approval(image, selected, update_positions(preview.updates)))
    win.on_edited(); win.select_map(selected); win.open_map_tab(); win.goto_first_edit(); win.grab()
    collect(win)
    pane = win.map_editors[-1]
    for button in pane.findChildren(QPushButton):
        if button.isEnabled() and button.isVisibleTo(pane):
            area['now'] = f'map editor: {button.text()}'
            button.click(); app.processEvents()
    # analysis and tool dialogs of the main window
    for name in ('show_support_matrix', 'show_review_checklist', 'show_source_coverage', 'show_learning_status',
                 'show_reference_sources', 'show_vehicle_identity', 'show_integrity_report', 'open_checksum_audit',
                 'show_function_graph', 'show_signal_trace', 'show_help', 'show_definition_licenses',
                 'open_map_groups', 'show_local_suggestions', 'open_map_pack', 'open_tester_assistant', 'show_raw2d',
                 'compare_software_versions', 'smart_transfer', 'match_software_maps'):
        area['now'] = name
        getattr(win, name)()
        app.processEvents()
    # version compare with data: A = unchanged image with its maps, B = the edited image in the window
    original = BinaryImage.from_file(str(source))
    area['now'] = 'version compare'
    compare = VersionCompareDialog(win)
    compare.source_loaded((original, list(maps), 'showcase original'))
    wait(lambda: compare.result is not None)
    compare.show(); compare.table.selectRow(0)
    for i in range(compare.tabs.count()):
        compare.tabs.setCurrentIndex(i); collect(compare)
    compare.close()
    area['now'] = 'map matching'
    matching = MapMatchingDialog(win)
    matching.source_loaded((original, list(maps), [], ''))
    matching.compare()
    wait(lambda: matching.report is not None)
    matching.show(); matching.matches_view.selectRow(0)
    collect(matching)
    matching.close()
    area['now'] = 'Smart Map Transfer preview'
    target = BinaryImage.from_file(str(source))
    reviewed = replace(selected, verified=True)
    identity = FirmwareIdentity(image.digest, 'Showcase', 'HW-1', 'SW-A', 'synthetic demo pair', True)
    plan = plan_transfer(image, target, [reviewed], [reviewed], source_identity=identity,
                         target_identity=replace(identity, sha256=target.digest, software='SW-B'))
    transfer = SmartTransferDialog(win)
    transfer.source, transfer.source_maps = image, [reviewed]
    transfer.show_plan(plan); transfer.maps_view.selectRow(0); transfer.show()
    collect(transfer)
    transfer.close()
    win.saved_fingerprint = win.project_state()
    win.close()
    left = sorted(f'{sorted(where)[0]} | {text[:140]}' for text, where in found.items())
    assert left == [], '\n'.join(left[:40])
