"""Help dialog: ECU/TCU support matrix with overall status, capabilities, measurements and limits."""
from __future__ import annotations
import html
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QHeaderView, QLabel, QSplitter, QTableWidget,
                               QTableWidgetItem, QTextBrowser, QVBoxLayout)
from ..core import i18n
from ..core.support import CAPABILITIES, STATUSES, capability_label, document, load, status_label

MARK = {'independent': '✅', 'development': '🔵', 'partial': '🟡', 'experimental': '🧪', 'historical': '🕓',
        'identification': '🏷️', 'untested': '⚪', 'unsupported': '⛔'}
COLUMNS = ('Steuergerät', 'Art', 'Hersteller', 'Architektur', 'Status', 'Automatische 2D-Erkennung (gemessen)',
           'Steuergeräteidentifikation', 'Checksum-Prüfung')


def _english() -> bool:
    return i18n.language() == 'en'


def _cap(e, key: str, en: bool) -> str:
    c = e.capability(key)
    return f'{MARK.get(c.status, "")} {status_label(c.status, en)}'


def detail_html(e) -> str:
    """Details of one entry: capabilities, measurements, vehicles, limits, sources (all text escaped)."""
    esc = html.escape
    en = _english()
    rows = ''.join(f'<tr><td>{esc(capability_label(k, en))}</td><td>{_cap(e, k, en)}</td>'
                   f'<td>{esc(e.capability(k).note_en if en and e.capability(k).note_en else e.capability(k).note)}</td></tr>'
                   for k in CAPABILITIES)
    meas = ''
    for m in e.measurements:
        ref, ex = m.metrics.get('reference_2d'), m.metrics.get('exact_2d')
        size = '2 × 2' if m.method.startswith('a2l') else '4 × 4'
        meas += (f"<li>{esc(m.label)} – {esc(m.program_version or '?')} {esc(m.date or '')}"
                 f"{' (historisch)' if m.historical else ''}: "
                 f"{ex if ex is not None else '–'} / {ref if ref is not None else '–'} 2D exakt (ab {size}), "
                 f"Datenrolle {esc(m.data_role or '?')}{' – ' + esc(m.limits) if m.limits else ''}</li>")
    vehicles = ''.join(f"<li>{esc(v.get('make', ''))} {esc(v.get('detail', ''))} – {esc(v.get('evidence', ''))}: "
                       f"{esc(v.get('source', ''))}</li>" for v in e.vehicles)
    limits = e.limits_en if en and e.limits_en else e.limits
    needed = e.needed_en if en and e.needed_en else e.needed
    sources = ''.join(f"<li>{esc(s.get('title', ''))}{' – ' + esc(s['url']) if s.get('url') else ''}</li>"
                      for s in e.sources)
    head = esc(e.manufacturer or '–') + ' · ' + esc(e.processor or '–')
    if e.processor_source:
        head += f' ({esc(e.processor_source)})'
    if e.mcu:
        head += ' · MCU ' + esc(', '.join(e.mcu))
    return (f'<h3>{esc(e.family)}</h3><p>{head}</p>'
            f'<p><b>{MARK.get(e.status, "")} {esc(status_label(e.status, en))}</b> – {esc(e.quality(en))}</p>'
            f"<table cellspacing='4'>{rows}</table>"
            + (f'<p><b>Messungen</b></p><ul>{meas}</ul>' if meas else '<p>Keine Messung.</p>')
            + (f'<p><b>Fahrzeuge (nur mit Quelle)</b></p><ul>{vehicles}</ul>' if vehicles else '')
            + (f'<p><b>Grenzen:</b> {esc(limits)}</p>' if limits else '')
            + (f'<p><b>Benötigt:</b> {esc(needed)}</p>' if needed else '')
            + (f'<p><b>Quellen</b></p><ul>{sources}</ul>' if sources else '')
            + '<p>Kein Ergebnis ist eine Flashfreigabe.</p>')


def build_table(entries) -> QTableWidget:
    en = _english()
    table = QTableWidget(len(entries), len(COLUMNS))
    table.setHorizontalHeaderLabels(COLUMNS)
    for row, e in enumerate(entries):
        values = (e.family, e.kind, e.manufacturer or '–', e.processor or '–',
                  f'{MARK.get(e.status, "")} {status_label(e.status, en)}', e.quality(en),
                  _cap(e, 'ecu_identification', en), _cap(e, 'checksum_check', en))
        for col, value in enumerate(values):
            item = QTableWidgetItem(value)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            if col == 0:
                item.setData(Qt.UserRole, e.id or e.family)
            table.setItem(row, col, item)
    table.setSelectionBehavior(QTableWidget.SelectRows)
    table.setSelectionMode(QTableWidget.SingleSelection)
    table.horizontalHeader().setSortIndicator(0, Qt.AscendingOrder)
    table.setSortingEnabled(True)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
    table.horizontalHeader().setSectionResizeMode(5, QHeaderView.Stretch)
    return table


class SupportDialog(QDialog):
    def __init__(self, parent=None, current: str | None = None):
        super().__init__(parent)
        self.setWindowTitle('Unterstützte Steuergeräte')
        self.resize(1280, 760)
        layout = QVBoxLayout(self)
        doc = document()
        en = _english()
        legend = ' · '.join(f'{MARK[k]} {status_label(k, en)}' for k in STATUSES)
        stand = (f"Stand der Matrix: geprüft für {doc.get('reviewed_for', '?')} am {doc.get('reviewed_on', '?')}. "
                 if doc.get('format', 1) >= 2 else '')
        info = QLabel('<p>' + (f'Geladene Datei: <b>{html.escape(current)}</b></p><p>' if current else '') + legend +
                      f'</p><p>{stand}Eine aufgeführte Familie heißt nicht, dass ihre Kennfelder zuverlässig '
                      'erkannt werden. Kein Ergebnis ist eine Flashfreigabe.</p>')
        info.setWordWrap(True)
        layout.addWidget(info)
        self.entries = {e.id or e.family: e for e in load()}
        self.table = build_table(list(self.entries.values()))
        self.detail = QTextBrowser()
        self.detail.setOpenExternalLinks(False)
        split = QSplitter(Qt.Vertical)
        split.addWidget(self.table)
        split.addWidget(self.detail)
        split.setSizes([440, 280])
        layout.addWidget(split)
        self.table.itemSelectionChanged.connect(self._show_detail)
        buttons = QDialogButtonBox(QDialogButtonBox.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        if self.entries:
            self.table.selectRow(0)

    def _show_detail(self):
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            return
        key = self.table.item(rows[0].row(), 0).data(Qt.UserRole)
        entry = self.entries.get(key)
        if entry:
            self.detail.setHtml(detail_html(entry))
