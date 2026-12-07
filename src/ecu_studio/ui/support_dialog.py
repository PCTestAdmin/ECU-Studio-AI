"""Help dialog: ECU/TCU support matrix - search, filters, sortable table and a detail view.

Model/view (QAbstractTableModel + QSortFilterProxyModel), so hundreds of entries filter instantly. Colours come
from the application palette (light and dark theme). Interface texts come in German and English pairs (TEXT);
catalogue texts are translated by core.support.localized (explicit *_en fields, else the reviewed table, #53).
A listed family is never a claim that its maps are recognised; no entry is a release for flashing.
"""
from __future__ import annotations
import html
from PySide6.QtCore import QAbstractTableModel, QModelIndex, QSortFilterProxyModel, Qt
from PySide6.QtWidgets import (QComboBox, QDialog, QDialogButtonBox, QGridLayout, QHeaderView, QLabel, QLineEdit,
                               QSplitter, QTableView, QTextBrowser, QVBoxLayout)
from ..core import i18n
from ..core.support import (CAPABILITIES, EVIDENCE_LEVELS, IMAGE_KIND, IMAGE_KIND_EN, KINDS, STATUSES,
                            capability_label, capability_shown, document, load, localized, method_label,
                            min_geometry, role_label, status_label)

MARK = {'independent': '✅', 'development': '🔵', 'partial': '🟡', 'experimental': '🧪', 'historical': '🕓',
        'identification': '🏷️', 'untested': '⚪', 'unsupported': '⛔'}
TEXT = {
    'title': ('Unterstützte Steuergeräte', 'Supported control units'),
    'col_family': ('Steuergerät', 'Control unit'), 'col_kind': ('Art', 'Kind'),
    'col_maker': ('Hersteller', 'Manufacturer'), 'col_arch': ('Architektur', 'Architecture'),
    'col_status': ('Status', 'Status'), 'col_2d': ('Automatische 2D-Erkennung (gemessen)', 'Automatic 2D detection (measured)'),
    'col_ident': ('Steuergeräteidentifikation', 'ECU identification'), 'col_cs': ('Checksum-Prüfung', 'Checksum verification'),
    'col_stand': ('Stand', 'Measured with'),
    'all': ('Alle', 'All'), 'kind': ('Art', 'Kind'), 'vehicle': ('Fahrzeughersteller (mit Quelle)', 'Vehicle make (sourced)'),
    'maker': ('Steuergerätehersteller', 'Control-unit manufacturer'), 'arch': ('Architektur', 'Architecture'),
    'status': ('Status', 'Status'), 'cap': ('Funktion', 'Function'),
    'search': ('Suchen: Familie, Hersteller, Prozessor, Fahrzeug, Kennung …',
               'Search: family, manufacturer, processor, vehicle, identifier …'),
    'count': ('{0} von {1} Einträgen ({2} ECU, {3} TCU)', '{0} of {1} entries ({2} ECU, {3} TCU)'),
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
    'transmission': ('Getriebe: {0} (Getriebebaureihe, nicht Steuergerät, Hardware oder Softwarestand)',
                     'Transmission: {0} (transmission series, not the control unit, hardware or software)'),
    'maker_source': ('Herstellerangabe: {0}', 'Manufacturer: {0}'),
    'evidence': ('Nachweis der Funktion', 'Evidence for the function'),
    'evidence_tip': ('Aktuell nachgewiesen: unabhängig validiert, auf Entwicklungsdaten gemessen oder teilweise '
                     'unterstützt. Historische Messungen gelten nie als aktueller Nachweis. Für die '
                     'Steuergeräteidentifikation zählt auch „Identifikation vorhanden“ (aus Kennungen benannt, '
                     'nicht an echten Dateien gemessen).',
                     'Currently shown: independently validated, measured on development data or partially supported. '
                     'Historical measurements never count as current evidence. For ECU identification, '
                     '"Identification only" counts as well (named from identifiers, not measured on real files).'),
    'current_measurements': ('Aktuelle Messungen', 'Current measurements'),
    'historical_measurements': ('Historische Messungen (ältere Programmversion, nicht wiederholt)',
                                'Historical measurements (older program version, not repeated)'),
    'current': ('aktuell', 'current'), 'not_recorded': ('nicht erfasst', 'not recorded'),
    'method': ('Methode', 'Method'), 'min_size': ('2D ab {0}', '2D from {0}'),
    'min_size_unknown': ('Mindestgröße unbekannt', 'minimum size unknown'),
    'image_kind': ('Abbildtyp', 'Image type'), 'data_role': ('Datenrolle', 'Data role'), 'commit': ('Quellstand (Commit)', 'Commit'),
    'images': ('Abbilder', 'Images'), 'software_versions': ('Softwarestände', 'Software versions'),
    'reference': ('Referenz', 'Reference'), 'reference_complete': ('vollständig', 'complete'),
    'reference_incomplete': ('unvollständig', 'incomplete'),
    'm_2d': ('2D exakt', '2D exact'), 'm_2d_4x4': ('2D exakt ab 4 × 4', '2D exact from 4 × 4'),
    'm_1d': ('1D exakt', '1D exact'), 'm_curves': ('Kennlinien exakt', 'Curves exact'),
    'm_axes': ('Achsobjekte exakt', 'Axis objects exact'),
    'm_dtype': ('Datentyp korrekt (von 2D exakt)', 'Data type correct (of 2D exact)'),
    'm_axes_2d': ('Achsen korrekt (von 2D mit Achsen)', 'Axes correct (of 2D with axes)'),
    'm_found_2d': ('2D-Kandidaten', '2D candidates'), 'm_confusions': ('2D-Verwechslungen', '2D confusions'),
    'm_precision': ('Präzision 2D', '2D precision'),
    'm_precision_none': ('Präzision nicht ausgewiesen (Referenz unvollständig oder nicht erfasst)',
                         'Precision not given (reference incomplete or not recorded)'),
    'm_seconds': ('Laufzeit {0}–{1} s', 'Run time {0}–{1} s'),
}
COLUMN_KEYS = ('col_family', 'col_kind', 'col_maker', 'col_arch', 'col_status', 'col_2d', 'col_ident', 'col_cs',
               'col_stand')
# (counted part, whole, label) per measurement metric; shown only when the whole is recorded
METRIC_PAIRS = (('exact_2d', 'reference_2d', 'm_2d'), ('exact_2d_4x4', 'reference_2d_4x4', 'm_2d_4x4'),
                ('exact_1d', 'reference_1d', 'm_1d'), ('exact_curves', 'reference_curves', 'm_curves'),
                ('exact_axes', 'reference_axes', 'm_axes'), ('dtype_correct', 'exact_2d', 'm_dtype'),
                ('axes_2d_correct', 'axes_2d_with', 'm_axes_2d'))
STATUS_RANK = {k: i for i, k in enumerate(STATUSES)}


def _english() -> bool:
    return i18n.language() == 'en'


def tx(key: str, *args) -> str:
    text = TEXT[key][1 if _english() else 0]
    return text.format(*args) if args else text


def _cap(e, key: str, en: bool) -> str:
    c = e.capability(key)
    return f'{MARK.get(c.status, "")} {status_label(c.status, en)}'


def stand(e) -> str:
    """Program version and date of the newest current measurement; 'historisch' or '–' otherwise."""
    current = e.current_measurements()
    if current:
        newest = max(current, key=lambda m: m.date)
        return f'{newest.program_version}, {newest.date}'
    return tx('historical') if e.measurements else '–'


def maker(e) -> str:
    return localized(e.manufacturer, _english())


def architecture(e) -> str:
    return localized(e.processor, _english()) or '–'


def _n(value):
    """A recorded count or number; None when missing (shown as unknown, never as 0)."""
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def measurement_html(m) -> str:
    """One measurement with its provenance and every recorded metric (issue #41). Unknown values are said to be
    unknown; a precision is shown only with a complete reference."""
    esc = html.escape
    en = _english()
    unknown = tx('not_recorded')
    size = min_geometry(m.method)
    facts = [f"{tx('method')}: {esc(method_label(m.method, en))}"
             + (f" ({tx('min_size', size)})" if size else f" ({tx('min_size_unknown')})"),
             f"{tx('image_kind')}: {esc((IMAGE_KIND_EN if en else IMAGE_KIND).get(m.image_kind) or unknown)}",
             f"{tx('data_role')}: {esc(role_label(m.data_role, en))}",
             f"{tx('commit')}: {esc(m.commit[:10]) if m.commit else unknown}",
             f"{tx('images')}: {m.images if _n(m.images) is not None else unknown}",
             f"{tx('software_versions')}: {m.software_versions if _n(m.software_versions) is not None else unknown}",
             f"{tx('reference')}: {esc(localized(m.reference, en) or unknown)} – "
             + tx('reference_complete' if m.reference_complete else 'reference_incomplete')]
    metrics = []
    for part, whole, key in METRIC_PAIRS:
        a, b = _n(m.metrics.get(part)), _n(m.metrics.get(whole))
        if b is not None:
            label = tx(key) + (f" ({tx('min_size', size)})" if key == 'm_2d' and size else '')
            metrics.append(f"{label}: {a if a is not None else unknown} / {b}")
    for key, label in (('found_2d', 'm_found_2d'), ('confusions_2d', 'm_confusions')):
        if _n(m.metrics.get(key)) is not None:
            metrics.append(f'{tx(label)}: {m.metrics[key]}')
    precision = _n(m.metrics.get('precision_2d'))
    if m.reference_complete and precision is not None:
        metrics.append(f"{tx('m_precision')}: {precision:.3f}")
    else:
        metrics.append(tx('m_precision_none'))
    lo, hi = _n(m.metrics.get('seconds_min')), _n(m.metrics.get('seconds_max'))
    if lo is not None and hi is not None:
        metrics.append(tx('m_seconds', f'{lo:.1f}', f'{hi:.1f}'))
    state = tx('historical') if m.historical else tx('current')
    return (f"<li><b>{esc(localized(m.label, en))}</b> – {esc(m.program_version or '?')} {esc(m.date or '')} ({state})<br>"
            + ' · '.join(facts) + '<br>' + ' · '.join(metrics)
            + ('<br>' + esc(localized(m.limits, en)) if m.limits else '') + '</li>')


def detail_html(e) -> str:
    """Details of one entry: capabilities, measurements, vehicles, limits, sources (all text escaped)."""
    esc = html.escape
    en = _english()
    loc = lambda text, explicit='': localized(text, en, explicit)  # noqa: E731
    rows = ''.join(f'<tr><td>{esc(capability_label(k, en))}</td><td>{_cap(e, k, en)}</td>'
                   f'<td>{esc(loc(e.capability(k).note, e.capability(k).note_en))}</td></tr>'
                   for k in CAPABILITIES)
    current = [m for m in e.measurements if not m.historical]
    old = [m for m in e.measurements if m.historical]
    meas = ''.join(f"<p><b>{tx(head)}</b></p><ul>{''.join(measurement_html(m) for m in ms)}</ul>"
                   for head, ms in (('current_measurements', current), ('historical_measurements', old)) if ms)
    vehicles = ''.join(f"<li>{esc(v.get('make', ''))} {esc(loc(v.get('detail', '')))} – "
                       f"{esc(loc(v.get('evidence', '')))}: {esc(loc(v.get('source', '')))}</li>" for v in e.vehicles)
    limits = loc(e.limits, e.limits_en)
    needed = loc(e.needed, e.needed_en)
    sources = ''.join(f"<li>{esc(loc(s.get('title', '')))}{' – ' + esc(s['url']) if s.get('url') else ''}</li>"
                      for s in e.sources)
    head = esc(maker(e) or '–') + ' · ' + esc(loc(e.processor) or '–')
    if e.processor_source:
        head += f' ({esc(loc(e.processor_source))})'
    if e.mcu:
        head += ' · MCU ' + esc(', '.join(e.mcu))
    extra = ''
    if e.transmission:
        extra += f"<p>{esc(tx('transmission', loc(e.transmission)))}</p>"
    if e.manufacturer_source:
        extra += f"<p>{esc(tx('maker_source', loc(e.manufacturer_source)))}</p>"
    return (f'<h3>{esc(e.family)}</h3><p>{head}</p>{extra}'
            f'<p><b>{MARK.get(e.status, "")} {esc(status_label(e.status, en))}</b> – {esc(e.quality(en))}</p>'
            f"<table cellspacing='4'>{rows}</table>"
            + (meas or f"<p>{tx('no_measurement')}</p>")
            + (f"<p><b>{tx('vehicles')}</b></p><ul>{vehicles}</ul>" if vehicles else '')
            + (f"<p><b>{tx('limits')}:</b> {esc(limits)}</p>" if limits else '')
            + (f"<p><b>{tx('needed')}:</b> {esc(needed)}</p>" if needed else '')
            + (f"<p><b>{tx('sources')}</b></p><ul>{sources}</ul>" if sources else '')
            + f"<p>{tx('no_flash')}</p>")


class SupportModel(QAbstractTableModel):
    def __init__(self, entries, parent=None):
        super().__init__(parent)
        self.entries = list(entries)
        en = _english()
        # Display texts are computed once: hundreds of rows sort and filter without recomputing summaries.
        self._rows = [(e.family, e.kind, maker(e) or '–', architecture(e),
                       f'{MARK.get(e.status, "")} {status_label(e.status, en)}', e.quality(en),
                       _cap(e, 'ecu_identification', en), _cap(e, 'checksum_check', en), stand(e))
                      for e in self.entries]
        self._sort = [tuple(v.lower() for v in r) for r in self._rows]
        self._search = [e.search_text() for e in self.entries]
        self._headers = [tx(k) for k in COLUMN_KEYS]

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.entries)

    def columnCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(COLUMN_KEYS)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        e = self.entries[index.row()]
        if role == Qt.DisplayRole:
            return self._rows[index.row()][index.column()]
        if role == Qt.ToolTipRole and index.column() == 4:
            return STATUSES[e.status][2] if not _english() else STATUSES[e.status][1]
        if role == Qt.UserRole:   # sort key: status by rank, not alphabetically
            if index.column() == 4:
                return STATUS_RANK.get(e.status, 99)
            return self._sort[index.row()][index.column()]
        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if orientation == Qt.Horizontal and role == Qt.DisplayRole:
            return self._headers[section]
        return None


class SupportFilter(QSortFilterProxyModel):
    """All filters at once; None means no restriction. Search: every word must occur."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.words: list[str] = []
        self.kind = self.vehicle = self.maker = self.arch = self.status = self.capability = None
        self.evidence = 'current'
        self.setSortRole(Qt.UserRole)

    def set(self, **kw):
        """Change filters and refilter with the API the running Qt offers (issue #38).

        Qt 6.10: beginFilterChange() + endFilterChange(Direction.Rows). Qt 6.9 has beginFilterChange() only,
        paired with invalidateFilter(). Older Qt: invalidateFilter() alone. The complete new API is checked,
        never one method of it."""
        begin = getattr(self, 'beginFilterChange', None)
        end = getattr(self, 'endFilterChange', None)
        rows = getattr(getattr(type(self), 'Direction', None), 'Rows', None)
        if begin is not None:
            begin()
        for k, v in kw.items():
            setattr(self, k, v)
        if begin is not None and end is not None and rows is not None:
            end(rows)
        else:
            self.invalidateFilter()

    def filterAcceptsRow(self, row, parent):
        m = self.sourceModel()
        e = m.entries[row]
        if self.words and not all(w in m._search[row] for w in self.words):
            return False
        if self.kind and e.kind != self.kind:
            return False
        if self.vehicle and not any(v.get('make') == self.vehicle for v in e.vehicles):
            return False
        if self.maker and maker(e) != self.maker:
            return False
        if self.arch and architecture(e) != self.arch:
            return False
        if self.status and e.status != self.status:
            return False
        if self.capability and not capability_shown(e, self.capability, self.evidence or 'current'):
            return False
        return True


class SupportDialog(QDialog):
    def __init__(self, parent=None, current: str | None = None):
        super().__init__(parent)
        self.setWindowTitle(tx('title'))
        self.resize(1400, 820)
        en = _english()
        doc = document()
        entries = load()
        layout = QVBoxLayout(self)
        legend = ' · '.join(f'{MARK[k]} {status_label(k, en)}' for k in STATUSES)
        stand_text = (tx('stand', html.escape(str(doc.get('reviewed_for', '?'))), html.escape(str(doc.get('reviewed_on', '?'))))
                      if doc.get('format', 1) >= 2 else '')
        self.info = QLabel('<p>' + (f"{tx('file')}: <b>{html.escape(i18n.t(current))}</b></p><p>" if current else '') + legend +
                           f"</p><p>{stand_text}{html.escape(tx('claim'))}</p>")
        self.info.setWordWrap(True)
        layout.addWidget(self.info)

        grid = QGridLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText(tx('search'))
        self.search.setClearButtonEnabled(True)
        grid.addWidget(self.search, 0, 0, 1, 7)

        def combo(key, values, col, labels=None):
            box = QComboBox()
            # long values ("uneinheitlich in der Drittquelle …") must not widen the filter row
            box.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
            box.setMinimumContentsLength(16)
            box.addItem(tx('all'), None)
            for v in values:
                box.addItem((labels or {}).get(v, v), v)
            grid.addWidget(QLabel(tx(key)), 1, col)
            grid.addWidget(box, 2, col)
            return box

        self.kind_box = combo('kind', list(KINDS), 0, labels={k: f'{k} – {v[1 if en else 0]}' for k, v in KINDS.items()})
        self.vehicle_box = combo('vehicle', sorted({v['make'] for e in entries for v in e.vehicles if v.get('make')}), 1)
        self.maker_box = combo('maker', sorted({maker(e) for e in entries if e.manufacturer}), 2)
        self.arch_box = combo('arch', sorted({architecture(e) for e in entries}), 3)
        self.status_box = combo('status', list(STATUSES), 4, labels={k: f'{MARK[k]} {status_label(k, en)}' for k in STATUSES})
        self.cap_box = combo('cap', list(CAPABILITIES), 5, labels={k: capability_label(k, en) for k in CAPABILITIES})
        # issue #40: what counts as evidence for the chosen function is chosen explicitly, not implied
        self.evidence_box = QComboBox()
        for key, (de, en_label, _) in EVIDENCE_LEVELS.items():
            self.evidence_box.addItem(en_label if en else de, key)
        self.evidence_box.setToolTip(tx('evidence_tip'))
        evidence_label = QLabel(tx('evidence'))
        evidence_label.setToolTip(tx('evidence_tip'))
        grid.addWidget(evidence_label, 1, 6)
        grid.addWidget(self.evidence_box, 2, 6)
        layout.addLayout(grid)

        self.model = SupportModel(entries, self)
        self.proxy = SupportFilter(self)
        self.proxy.setSourceModel(self.model)
        self.table = QTableView()
        self.table.setModel(self.proxy)
        self.table.setSortingEnabled(True)
        self.table.sortByColumn(0, Qt.AscendingOrder)
        self.table.setSelectionBehavior(QTableView.SelectRows)
        self.table.setSelectionMode(QTableView.SingleSelection)
        self.table.verticalHeader().setVisible(False)
        self.table.setWordWrap(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        for col, width in enumerate((260, 50, 170, 220, 210, 420, 190, 170, 160)):
            self.table.setColumnWidth(col, width)
        self.count = QLabel()
        self.detail = QTextBrowser()
        self.detail.setOpenExternalLinks(False)
        split = QSplitter(Qt.Vertical)
        split.addWidget(self.table)
        split.addWidget(self.detail)
        split.setSizes([470, 300])
        layout.addWidget(split)
        layout.addWidget(self.count)
        buttons = QDialogButtonBox(QDialogButtonBox.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.search.textChanged.connect(self._apply)
        for box in (self.kind_box, self.vehicle_box, self.maker_box, self.arch_box, self.status_box, self.cap_box,
                    self.evidence_box):
            box.currentIndexChanged.connect(self._apply)
        self.table.selectionModel().selectionChanged.connect(self._show_detail)
        self._apply()
        if self.proxy.rowCount():
            self.table.selectRow(0)

    def _apply(self, *_):
        self.proxy.set(words=self.search.text().lower().split(), kind=self.kind_box.currentData(),
                       vehicle=self.vehicle_box.currentData(), maker=self.maker_box.currentData(),
                       arch=self.arch_box.currentData(), status=self.status_box.currentData(),
                       capability=self.cap_box.currentData(), evidence=self.evidence_box.currentData())
        shown, total = self.proxy.rowCount(), self.model.rowCount()
        ecu = sum(1 for e in self.model.entries if e.kind == 'ECU')
        self.count.setText(tx('count', shown, total, ecu, total - ecu))
        selection = getattr(self.table, 'selectionModel', lambda: None)()
        if selection is not None and shown and not selection.selectedRows():
            self.table.selectRow(0)
            self.table.scrollToTop()

    def select_family(self, family: str) -> bool:
        for row in range(self.proxy.rowCount()):
            if self.proxy.index(row, 0).data(Qt.DisplayRole) == family:
                self.table.selectRow(row)
                return True
        return False

    def _show_detail(self, *_):
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            self.detail.clear()
            return
        entry = self.model.entries[self.proxy.mapToSource(rows[0]).row()]
        self.detail.setHtml(detail_html(entry))
