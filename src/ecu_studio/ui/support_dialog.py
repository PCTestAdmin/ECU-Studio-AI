"""Help dialog: ECU/TCU support matrix with overall status, capabilities, measurements and limits."""
from __future__ import annotations
import html
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QHeaderView, QLabel, QSplitter, QTableWidget,
                               QTableWidgetItem, QTextBrowser, QVBoxLayout)
from ..core import i18n
from ..core.support import CAPABILITIES, STATUSES, capability_label, document, load, localized, status_label

MARK = {'independent': '✅', 'development': '🔵', 'partial': '🟡', 'experimental': '🧪', 'historical': '🕓',
        'identification': '🏷️', 'untested': '⚪', 'unsupported': '⛔'}
# Interface texts in German and English (issue #53; same keys as 1.22). Catalogue texts: core.support.localized.
TEXT = {
    'title': ('Unterstützte Steuergeräte', 'Supported control units'),
    'col_family': ('Steuergerät', 'Control unit'), 'col_kind': ('Art', 'Kind'),
    'col_maker': ('Hersteller', 'Manufacturer'), 'col_arch': ('Architektur', 'Architecture'),
    'col_status': ('Status', 'Status'), 'col_2d': ('Automatische 2D-Erkennung (gemessen)', 'Automatic 2D detection (measured)'),
    'col_ident': ('Steuergeräteidentifikation', 'ECU identification'), 'col_cs': ('Checksum-Prüfung', 'Checksum verification'),
    'file': ('Geladene Datei', 'Loaded file'),
    'stand': ('Stand der Matrix: geprüft für {0} am {1}. ', 'Matrix reviewed for {0} on {1}. '),
    'claim': ('Eine aufgeführte Familie heißt nicht, dass ihre Kennfelder zuverlässig erkannt werden. '
              'Kein Ergebnis ist eine Flashfreigabe.',
              'A listed family does not mean that its maps are recognised reliably. No result is a release for flashing.'),
    'historical': ('historisch', 'historical'), 'measurements': ('Messungen', 'Measurements'),
    'no_measurement': ('Keine Messung.', 'No measurement.'),
    'vehicles': ('Fahrzeuge (nur mit Quelle)', 'Vehicles (sourced only)'), 'limits': ('Grenzen', 'Limits'),
    'needed': ('Benötigt', 'Needed'), 'sources': ('Quellen', 'Sources'),
    'no_flash': ('Kein Ergebnis ist eine Flashfreigabe.', 'No result is a release for flashing.'),
    'meas_exact': ('{0} / {1} 2D exakt (ab {2}), Datenrolle {3}', '{0} / {1} 2D exact (from {2}), data role {3}'),
}
COLUMNS = ('col_family', 'col_kind', 'col_maker', 'col_arch', 'col_status', 'col_2d', 'col_ident', 'col_cs')


def _english() -> bool:
    return i18n.language() == 'en'


def tx(key: str, *args) -> str:
    text = TEXT[key][1 if _english() else 0]
    return text.format(*args) if args else text


def _cap(e, key: str, en: bool) -> str:
    c = e.capability(key)
    return f'{MARK.get(c.status, "")} {status_label(c.status, en)}'


def detail_html(e) -> str:
    """Details of one entry: capabilities, measurements, vehicles, limits, sources (all text escaped)."""
    esc = html.escape
    en = _english()
    loc = lambda text, explicit='': localized(text, en, explicit)  # noqa: E731
    rows = ''.join(f'<tr><td>{esc(capability_label(k, en))}</td><td>{_cap(e, k, en)}</td>'
                   f'<td>{esc(loc(e.capability(k).note, e.capability(k).note_en))}</td></tr>'
                   for k in CAPABILITIES)
    meas = ''
    for m in e.measurements:
        ref, ex = m.metrics.get('reference_2d'), m.metrics.get('exact_2d')
        size = '2 × 2' if m.method.startswith('a2l') else '4 × 4'
        meas += (f"<li>{esc(loc(m.label))} – {esc(m.program_version or '?')} {esc(m.date or '')}"
                 f"{' (' + tx('historical') + ')' if m.historical else ''}: "
                 + esc(tx('meas_exact', ex if ex is not None else '–', ref if ref is not None else '–', size,
                          m.data_role or '?'))
                 + (' – ' + esc(loc(m.limits)) if m.limits else '') + '</li>')
    vehicles = ''.join(f"<li>{esc(v.get('make', ''))} {esc(loc(v.get('detail', '')))} – "
                       f"{esc(loc(v.get('evidence', '')))}: {esc(loc(v.get('source', '')))}</li>" for v in e.vehicles)
    limits = loc(e.limits, e.limits_en)
    needed = loc(e.needed, e.needed_en)
    sources = ''.join(f"<li>{esc(loc(s.get('title', '')))}{' – ' + esc(s['url']) if s.get('url') else ''}</li>"
                      for s in e.sources)
    head = esc(e.manufacturer or '–') + ' · ' + esc(loc(e.processor) or '–')
    if e.processor_source:
        head += f' ({esc(loc(e.processor_source))})'
    if e.mcu:
        head += ' · MCU ' + esc(', '.join(e.mcu))
    return (f'<h3>{esc(e.family)}</h3><p>{head}</p>'
            f'<p><b>{MARK.get(e.status, "")} {esc(status_label(e.status, en))}</b> – {esc(e.quality(en))}</p>'
            f"<table cellspacing='4'>{rows}</table>"
            + (f"<p><b>{tx('measurements')}</b></p><ul>{meas}</ul>" if meas else f"<p>{tx('no_measurement')}</p>")
            + (f"<p><b>{tx('vehicles')}</b></p><ul>{vehicles}</ul>" if vehicles else '')
            + (f"<p><b>{tx('limits')}:</b> {esc(limits)}</p>" if limits else '')
            + (f"<p><b>{tx('needed')}:</b> {esc(needed)}</p>" if needed else '')
            + (f"<p><b>{tx('sources')}</b></p><ul>{sources}</ul>" if sources else '')
            + f"<p>{tx('no_flash')}</p>")


def build_table(entries) -> QTableWidget:
    en = _english()
    table = QTableWidget(len(entries), len(COLUMNS))
    table.setHorizontalHeaderLabels([tx(k) for k in COLUMNS])
    for row, e in enumerate(entries):
        values = (e.family, e.kind, e.manufacturer or '–', localized(e.processor, en) or '–',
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
        self.setWindowTitle(tx('title'))
        self.resize(1280, 760)
        layout = QVBoxLayout(self)
        doc = document()
        en = _english()
        legend = ' · '.join(f'{MARK[k]} {status_label(k, en)}' for k in STATUSES)
        stand = (tx('stand', html.escape(str(doc.get('reviewed_for', '?'))), html.escape(str(doc.get('reviewed_on', '?'))))
                 if doc.get('format', 1) >= 2 else '')
        info = QLabel('<p>' + (f"{tx('file')}: <b>{html.escape(i18n.t(current))}</b></p><p>" if current else '') + legend +
                      f"</p><p>{stand}{html.escape(tx('claim'))}</p>")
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
