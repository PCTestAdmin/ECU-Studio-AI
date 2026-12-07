"""Support matrix: one versioned source, derived statuses, generated files up to date, honest numbers."""
import copy
import json
import os
import re
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import ecu_studio
from ecu_studio.core import support
from ecu_studio.core.support import CAPABILITIES, STATUSES, Measurement, SupportEntry
from ecu_studio.tools import support_matrix as sm

DETECTION = ('detection_2d', 'detection_1d', 'axis_detection', 'definition_import', 'firmware_import')


def _sources():
    return sm.read_sources()


def _measurement(**kw):
    base = {'id': 'x-1', 'family_id': 'bosch-edc17cp09', 'label': 'probe', 'program_version': '1.21.0',
            'commit': 'abc1234', 'date': '2026-11-29', 'data_role': 'development', 'image_kind': 'full',
            'method': 'benchmark_suite/1', 'images': 1, 'software_versions': 1, 'reference': 'Teil-Definition',
            'reference_complete': False, 'historical': False, 'independent': False,
            'metrics': {'reference_2d': 10, 'exact_2d': 5, 'precision_2d': None}, 'limits': ''}
    base.update(kw)
    return base


def test_sources_are_valid_and_generated_files_are_up_to_date():
    catalog, measurements = _sources()
    assert sm.validate(catalog, measurements) == []
    data_text, md_text = sm.outputs(catalog, measurements)
    assert support.DATA.read_text(encoding='utf-8') == data_text, 'python -m ecu_studio.tools.support_matrix build'
    assert sm.MARKDOWN.read_text(encoding='utf-8') == md_text, 'python -m ecu_studio.tools.support_matrix build'


def test_matrix_is_reviewed_for_this_program_version():
    # A release must not ship a matrix reviewed for another version.
    assert support.document()['reviewed_for'] == ecu_studio.__version__.split('-', 1)[0]


def test_every_entry_has_all_capabilities_with_known_statuses():
    for e in support.load():
        assert e.status in STATUSES and e.kind in support.KINDS, e.family
        assert set(e.capabilities) == set(CAPABILITIES), e.family
        assert all(c.status in STATUSES for c in e.capabilities.values()), e.family


def test_statuses_follow_the_measurements():
    for e in support.load():
        current = e.current_measurements()
        if not e.measurements:
            # listed is not measured: no detection claim, and the entry says what is missing
            assert all(e.capability(k).status == 'untested' for k in DETECTION), e.family
            assert e.status in ('identification', 'untested', 'partial', 'unsupported', 'experimental'), e.family
            assert e.quality() == 'nicht gemessen'
            assert e.needed or e.limits, e.family
        elif not current:
            assert e.status == 'historical' and e.capability('detection_2d').status == 'historical', e.family
        else:
            assert e.status in ('independent', 'development', 'experimental'), e.family
        if e.status == 'independent':
            assert any(m.independent for m in current), e.family


def test_lookup_finds_the_most_specific_entry():
    assert support.lookup('EDC17CP09').status == 'historical'
    assert support.lookup('MD1CS001').status == 'identification'
    assert support.lookup('MEVD17.2.3').family == 'Bosch MEVD17.2.3'
    assert support.lookup('MEVD17.2').family == 'Bosch MEVD17.2'
    assert support.lookup('MSD80').status == 'development'
    assert support.lookup('unbekannt') is None and support.lookup(None) is None


def test_validation_finds_duplicates_and_conflicting_families():
    catalog, measurements = _sources()
    bad = copy.deepcopy(catalog)
    twin = copy.deepcopy(bad['entries'][0])
    bad['entries'].append(twin)
    other = copy.deepcopy(bad['entries'][1])
    other.update(id='new-entry', family='New entry', match=[bad['entries'][2]['match'][0]] if bad['entries'][2]['match'] else ['EDC17CP09'])
    bad['entries'].append(other)
    errors = '\n'.join(sm.validate(bad, measurements))
    assert 'duplicate id' in errors and 'duplicate family name' in errors and 'conflicting family' in errors


def test_validation_rejects_dishonest_numbers():
    catalog, measurements = _sources()
    cases = {
        'precision without a complete reference': _measurement(metrics={'reference_2d': 10, 'exact_2d': 5, 'precision_2d': .9}),
        'exact_2d > reference_2d': _measurement(metrics={'reference_2d': 5, 'exact_2d': 6}),
        'needs program_version, commit and date': _measurement(commit=''),
        'repeat it or mark it historical': _measurement(program_version='1.15.0'),
        'local path': _measurement(limits='C:\\Users\\someone\\ref.a2l'),
    }
    for expected, m in cases.items():
        errors = '\n'.join(sm.validate(catalog, {'measurements': [m]}))
        assert expected in errors, expected
    curated = copy.deepcopy(catalog)
    curated['entries'][0].setdefault('capabilities', {})['detection_2d'] = {'status': 'independent'}
    assert any('derived from measurements' in x for x in sm.validate(curated, measurements))


def test_matrix_version_gate_marks_old_line_measurements_stale():
    catalog, measurements = _sources()
    newer = dict(catalog, reviewed_for='1.22.0')
    current = [m for m in measurements['measurements'] if not m.get('historical')]
    errors = sm.validate(newer, measurements)
    assert current and len([x for x in errors if 'mark it historical' in x]) == len(current)


def test_quality_never_adds_two_methods_and_never_says_zero_for_missing():
    a2l = Measurement(id='a', family_id='f', label='a', program_version='1.21.0', commit='c', date='2026-11-29',
                      data_role='development', image_kind='full', method='a2l-benchmark/1', images=9,
                      metrics={'reference_2d': 100, 'exact_2d': 80})
    suite = Measurement(id='b', family_id='f', label='b', program_version='1.21.0', commit='c', date='2026-11-29',
                        data_role='development', image_kind='full', method='benchmark_suite/1', images=1,
                        metrics={'reference_2d': 50, 'exact_2d': 10})
    e = SupportEntry(family='F', status='development', measurements=[a2l, suite])
    assert e.quality().startswith('2D-Kennfelder exakt: Vollflash 80/100 (ab 2 × 2, 9 Abbilder')
    assert e.quality(english=True).startswith('2D maps exact: full flash 80/100 (from 2 × 2, 9 images')
    # full flash and calibration area of the same software versions are shown apart, never added up
    cal = Measurement(id='c', family_id='f', label='c', program_version='1.21.0', commit='c', date='2026-11-29',
                      data_role='development', image_kind='calibration', method='a2l-benchmark/1', images=9,
                      metrics={'reference_2d': 100, 'exact_2d': 40})
    both = SupportEntry(family='H', status='development', measurements=[a2l, cal]).quality()
    assert 'Vollflash 80/100, Kalibrierbereich 40/100' in both and '120/200' not in both
    assert SupportEntry(family='G', status='untested').quality() == 'nicht gemessen'
    assert sm._ratio(None, 10) == '–' and sm._int(None) == '–'


def test_format_1_files_are_still_read():
    old = {'format': 1, 'entries': [
        {'family': 'Old A', 'status': 'validiert', 'processor': 'C167', 'match': ['OLDA'],
         'software': [{'name': 'x', 'role': 'test', 'complete_reference': True, 'reference_2d': 10, 'exact_2d': 7}]},
        {'family': 'Old B', 'status': 'nicht validiert', 'match': ['OLDB'], 'needed': 'Paare'}]}
    a, b = support.parse(old)
    assert a.status == 'historical' and a.measurements[0].historical and a.measurements[0].metrics['exact_2d'] == 7
    assert b.status == 'untested' and b.quality() == 'nicht gemessen'


def test_matrix_file_holds_counts_only():
    text = support.DATA.read_text(encoding='utf-8')
    assert ':\\\\' not in text and '/Users/' not in text and 'Temp' not in text


def test_imported_scan_without_reference_is_experimental_only():
    catalog, measurements = _sources()
    row = {'name': 'Bosch MG1CS002 #1234abcd', 'family': 'Bosch MG1CS002', 'role': 'test', 'group': 'g',
           'complete_reference': False, 'no_reference': True, 'size': 4 << 20, 'found_2d': 120, 'found_1d': 40,
           'seconds': 3.2}
    new = sm.import_suite(catalog, {'rows': [row]}, label='t', date='2026-11-29', roles={},
                          version=support.document()['reviewed_for'], commit='abc1234')
    merged = sm.merge_measurements(measurements, new)
    assert sm.validate(catalog, merged) == []
    entry = next(e for e in sm.build(catalog, merged)['entries'] if e['id'] == new[0]['family_id'])
    assert entry['capabilities']['detection_2d']['status'] == 'experimental'
    assert entry['capabilities']['definition_import']['status'] == 'untested'
    assert not new[0]['independent'] and new[0]['metrics']['precision_2d'] is None


def _dialog():
    from PySide6.QtWidgets import QApplication
    from ecu_studio.ui.support_dialog import SupportDialog
    app = QApplication.instance() or QApplication([])
    return app, SupportDialog(None, 'Familie <EDC17CP09>')


def test_support_filter_works_with_every_qt_filter_api(monkeypatch):
    """Issue #38: Qt 6.9 has beginFilterChange() but not endFilterChange()/Direction (6.10). Each API level gives
    the same rows and keeps a selection; no AttributeError."""
    from PySide6.QtCore import QSortFilterProxyModel
    from ecu_studio.ui.support_dialog import SupportFilter
    calls = []

    def run(level):
        app, dialog = _dialog()
        proxy = dialog.proxy
        if level in ('6.9', 'old'):
            proxy.endFilterChange = None                        # instance attribute hides the 6.10 method
        if level == 'old':
            proxy.beginFilterChange = None
        real_invalidate = proxy.invalidateFilter
        proxy.invalidateFilter = lambda: (calls.append(level), real_invalidate())[1]
        seen = []
        for text, kind in (('bosch', None), ('bosch me', None), ('', 'TCU'), ('zf', 'TCU'), ('', None)):
            dialog.search.setText(text)
            dialog.kind_box.setCurrentIndex(max(0, dialog.kind_box.findData(kind)))
            seen.append(sorted(proxy.index(r, 0).data() for r in range(proxy.rowCount())))
            assert not proxy.rowCount() or dialog.table.selectionModel().selectedRows()
        dialog.close()
        return seen

    current = run('6.10')
    assert run('6.9') == current and run('old') == current
    assert '6.10' not in calls and {'6.9', 'old'} <= set(calls)     # 6.10 path never needs invalidateFilter()
    # a binding without the Direction enum falls back as well
    monkeypatch.delattr(QSortFilterProxyModel, 'Direction', raising=False)
    assert run('6.10') == current


def test_support_dialog_lists_every_entry_with_details():
    from ecu_studio.ui.support_dialog import detail_html
    app, dialog = _dialog()
    entries = support.load()
    assert dialog.proxy.rowCount() == dialog.model.rowCount() == len(entries)
    labels = [v[0] for v in STATUSES.values()]
    cells = [dialog.proxy.index(r, 4).data() for r in range(dialog.proxy.rowCount())]
    assert all(any(label in c for label in labels) for c in cells)
    assert 'Flashfreigabe' in dialog.detail.toPlainText()
    assert '&lt;EDC17CP09&gt;' in dialog.info.text()   # file name escaped
    for e in entries:
        assert '<script' not in detail_html(e)
    dialog.close()


def test_support_dialog_filters_combine_and_count():
    app, dialog = _dialog()
    entries = support.load()
    total = len(entries)
    dialog.kind_box.setCurrentIndex(dialog.kind_box.findData('TCU'))
    tcu = sum(1 for e in entries if e.kind == 'TCU')
    assert tcu and dialog.proxy.rowCount() == tcu and dialog.count.text().startswith(f'{tcu} von {total}')
    dialog.kind_box.setCurrentIndex(0)
    dialog.search.setText('msd80')
    assert [dialog.proxy.index(r, 0).data() for r in range(dialog.proxy.rowCount())] == ['Siemens MSD80']
    dialog.search.setText('')
    dialog.status_box.setCurrentIndex(dialog.status_box.findData('development'))
    dev = {e.family for e in entries if e.status == 'development'}
    assert {dialog.proxy.index(r, 0).data() for r in range(dialog.proxy.rowCount())} == dev
    dialog.status_box.setCurrentIndex(0)
    dialog.cap_box.setCurrentIndex(dialog.cap_box.findData('checksum_correction'))
    shown = {dialog.proxy.index(r, 0).data() for r in range(dialog.proxy.rowCount())}
    assert shown and all(support.lookup(e.match[0]).capability('checksum_correction').status != 'unsupported'
                         for e in entries if e.family in shown and e.match)
    dialog.cap_box.setCurrentIndex(0)
    dialog.vehicle_box.setCurrentIndex(dialog.vehicle_box.findData('BMW'))
    assert all(any(v['make'] == 'BMW' for v in e.vehicles) for e in entries
               if e.family in {dialog.proxy.index(r, 0).data() for r in range(dialog.proxy.rowCount())})
    dialog.vehicle_box.setCurrentIndex(0)
    assert dialog.proxy.rowCount() == total
    dialog.close()


def test_support_dialog_sorts_status_by_rank_and_shows_detail_of_selection():
    from PySide6.QtCore import Qt
    app, dialog = _dialog()
    dialog.table.sortByColumn(4, Qt.AscendingOrder)
    ranks = [list(STATUSES).index(dialog.model.entries[dialog.proxy.mapToSource(dialog.proxy.index(r, 0)).row()].status)
             for r in range(dialog.proxy.rowCount())]
    assert ranks == sorted(ranks)
    assert dialog.select_family('Siemens MSD80')
    assert 'Siemens MSD80' in dialog.detail.toPlainText() and 'Messungen' in dialog.detail.toPlainText()
    dialog.close()


def test_support_dialog_filters_hundreds_of_entries_quickly():
    import time
    app, dialog = _dialog()
    start = time.perf_counter()
    for text in ('b', 'bo', 'bos', 'bosc', 'bosch', 'bosch m', 'bosch md1', ''):
        dialog.search.setText(text)
    assert time.perf_counter() - start < 2.0
    dialog.close()


def test_tcu_entries_name_the_transmission_series_apart_from_the_unit():
    tcus = [e for e in support.load() if e.kind == 'TCU']
    assert tcus and all(e.transmission for e in tcus)
    # a listed TCU is never a measured one
    assert all(e.capability('detection_2d').status == 'untested' for e in tcus)


def test_support_dialog_in_english():
    from ecu_studio.core import i18n
    from ecu_studio.ui.support_dialog import TEXT, detail_html
    before = i18n.language()
    i18n.set_language('en')
    try:
        app, dialog = _dialog()
        assert dialog.windowTitle() == 'Supported control units'
        assert dialog.model.headerData(0, __import__('PySide6.QtCore', fromlist=['Qt']).Qt.Horizontal) == 'Control unit'
        assert ' of ' in dialog.count.text() and 'Einträgen' not in dialog.count.text()
        text = detail_html(support.lookup('MSD80'))
        assert 'Measured on development data' in text and 'release for flashing' in text
        assert all(de != en or de == 'Status' for de, en in TEXT.values())
        dialog.close()
    finally:
        i18n.set_language(before)


def test_packed_app_file_round_trips_and_stays_below_the_guard_limit():
    catalog, measurements = _sources()
    built = sm.build(catalog, measurements)
    parsed = {e.id: e for e in support.parse(json.loads(sm.pack(built)))}
    for e in built['entries']:
        for k, c in e['capabilities'].items():
            got = parsed[e['id']].capability(k)
            assert (got.status, got.note, got.note_en) == (c['status'], c['note'], c['note_en'])
    # the firmware guard refuses files above 1 MiB; the matrix must stay well inside
    for path in (support.DATA, sm.CATALOG, sm.MEASUREMENTS):
        assert path.stat().st_size < 1024 * 1024, path.name


def test_missing_exact_count_is_unknown_not_zero():
    """Issue #39: a measurement with a reference count but no exact count must not turn into 0/N."""
    def m(i, metrics, kind='full'):
        return Measurement(id=i, family_id='f', label=i, program_version='1.21.0', commit='c', date='2026-11-29',
                           data_role='development', image_kind=kind, method='a2l-benchmark/1', images=3, metrics=metrics)
    only_missing = SupportEntry(family='M', status='development', measurements=[m('a', {'reference_2d': 100})])
    assert only_missing.quality() == 'gemessen, exakte Anzahl nicht erfasst'
    assert only_missing.quality(english=True) == 'measured, exact count not recorded'
    none_value = SupportEntry(family='N', status='development', measurements=[m('a', {'reference_2d': 100, 'exact_2d': None})])
    assert '0/100' not in none_value.quality()
    zero = SupportEntry(family='Z', status='development', measurements=[m('a', {'reference_2d': 100, 'exact_2d': 0})])
    assert zero.quality().startswith('2D-Kennfelder exakt: Vollflash 0/100')            # an explicit zero stays zero
    mixed = SupportEntry(family='X', status='development',
                         measurements=[m('a', {'reference_2d': 100, 'exact_2d': 70}), m('b', {'reference_2d': 50})])
    text = mixed.quality()
    assert 'Vollflash 70/100' in text and '70/150' not in text and '1 unvollständige Messung(en) nicht gezählt' in text
    assert '1 incomplete measurement(s) not counted' in mixed.quality(english=True)


def _entry(family, statuses, measurements=()):
    from ecu_studio.core.support import Capability
    return SupportEntry(family=family, status='development', capabilities={k: Capability(v) for k, v in statuses.items()},
                        measurements=list(measurements))


def test_function_filter_separates_current_experimental_and_historical_evidence():
    """Issue #40: historical or experimental results never pass as currently shown; identification-only counts
    for ECU identification only."""
    from ecu_studio.core.support import capability_shown
    cases = {'independent': (True, True, True), 'development': (True, True, True), 'partial': (True, True, True),
             'experimental': (False, True, True), 'historical': (False, False, True),
             'untested': (False, False, False), 'unsupported': (False, False, False)}
    for status, expected in cases.items():
        e = _entry('F', {'detection_2d': status})
        assert tuple(capability_shown(e, 'detection_2d', lvl) for lvl in ('current', 'experimental', 'any')) == expected, status
    ident = _entry('I', {'ecu_identification': 'identification', 'detection_2d': 'identification'})
    assert all(capability_shown(ident, 'ecu_identification', lvl) for lvl in ('current', 'experimental', 'any'))
    assert not any(capability_shown(ident, 'detection_2d', lvl) for lvl in ('current', 'experimental', 'any'))


def test_support_dialog_evidence_level_changes_the_function_filter():
    """Issue #40 in the dialog: default is current evidence; widening the level only adds rows; DE/EN labels."""
    from ecu_studio.core import i18n
    from ecu_studio.core.support import capability_shown
    entries = support.load()
    for language in ('de', 'en'):
        before = i18n.language()
        i18n.set_language(language)
        try:
            app, dialog = _dialog()
            assert dialog.evidence_box.currentData() == 'current'
            assert dialog.evidence_box.itemText(0) == ('Currently shown' if language == 'en' else 'Aktuell nachgewiesen')
            dialog.cap_box.setCurrentIndex(dialog.cap_box.findData('checksum_check'))
            rows = {}
            for level in ('current', 'experimental', 'any'):
                dialog.evidence_box.setCurrentIndex(dialog.evidence_box.findData(level))
                rows[level] = {dialog.proxy.index(r, 0).data() for r in range(dialog.proxy.rowCount())}
                assert rows[level] == {e.family for e in entries if capability_shown(e, 'checksum_check', level)}
            assert rows['current'] <= rows['experimental'] <= rows['any'] and rows['current'] != rows['experimental']
            dialog.close()
        finally:
            i18n.set_language(before)


def test_measurement_details_show_provenance_and_never_invent_values():
    """Issue #41: method, minimum size, image type, commit, counts, reference completeness and every recorded metric;
    unknown values stay unknown, no precision without a complete reference, unknown methods get no 4 x 4."""
    from ecu_studio.core import i18n
    from ecu_studio.ui.support_dialog import detail_html, measurement_html
    full = Measurement(id='a', family_id='f', label='Full A', program_version='1.22.0', commit='0123456789abcdef',
                       date='2026-12-01', data_role='development', image_kind='full', method='a2l-benchmark/1',
                       images=3, software_versions=2, reference='Hersteller-A2L', reference_complete=True,
                       metrics={'reference_2d': 100, 'exact_2d': 80, 'exact_2d_4x4': 70, 'reference_2d_4x4': 90,
                                'reference_curves': 40, 'exact_curves': 30, 'dtype_correct': 75, 'axes_2d_with': 60,
                                'axes_2d_correct': 58, 'precision_2d': .912, 'confusions_2d': 4,
                                'seconds_min': 1.0, 'seconds_max': 2.5})
    partial = Measurement(id='b', family_id='f', label='Old B', program_version='1.19.0', commit='', date='2025-01-01',
                          data_role='holdout', image_kind='', method='future-method/9', images=None,
                          reference='', reference_complete=False, historical=True,
                          metrics={'reference_2d': 50, 'exact_2d': None, 'precision_2d': .5})
    before = i18n.language()
    try:
        i18n.set_language('de')
        a = measurement_html(full)
        for text in ('Hersteller-A2L mit EPK-Prüfung', '2D ab 2 × 2', 'Vollflash', 'Entwicklungsdaten', '0123456789',
                     'Abbilder: 3', 'Softwarestände: 2', 'vollständig', '2D exakt (2D ab 2 × 2): 80 / 100',
                     '2D exakt ab 4 × 4: 70 / 90', 'Kennlinien exakt: 30 / 40', 'Datentyp korrekt (von 2D exakt): 75 / 80',
                     'Achsen korrekt (von 2D mit Achsen): 58 / 60', 'Präzision 2D: 0.912', '2D-Verwechslungen: 4',
                     'Laufzeit 1.0–2.5 s', '(aktuell)'):
            assert text in a, text
        b = measurement_html(partial)
        assert 'Mindestgröße unbekannt' in b and '4 × 4' not in b and 'future-method/9' in b
        assert 'Commit): nicht erfasst' in b and 'Abbilder: nicht erfasst' in b and 'Abbildtyp: nicht erfasst' in b
        assert '2D exakt: nicht erfasst / 50' in b and '0 / 50' not in b
        assert 'Präzision nicht ausgewiesen' in b and '0.5' not in b and '(historisch)' in b
        page = detail_html(_entry('F', {}, [partial, full]))
        assert page.index('Aktuelle Messungen') < page.index('Full A') < page.index('Historische Messungen') < page.index('Old B')
        i18n.set_language('en')
        a, b = measurement_html(full), measurement_html(partial)
        assert 'manufacturer A2L with EPK check' in a and '2D from 2 × 2' in a and 'full flash' in a and '2D precision: 0.912' in a
        assert 'minimum size unknown' in b and 'Precision not given' in b and 'not recorded' in b and '(historical)' in b
        page = detail_html(_entry('F', {}, [partial, full]))
        assert 'Current measurements' in page and 'Historical measurements' in page
    finally:
        i18n.set_language(before)
    # the summary line takes the minimum size from the method table too
    assert '(ab 2 × 2,' in _entry('F', {}, [full]).quality()
    unknown = Measurement(**{**full.__dict__, 'id': 'c', 'method': 'future-method/9'})
    assert '× ' not in _entry('F', {}, [unknown]).quality()


# Issue #53: in English the support dialog showed German headers, details and catalogue texts.
GERMAN = re.compile(
    r'[\u00e4\u00f6\u00fc\u00c4\u00d6\u00dc\u00df]|\b(und|oder|der|die|das|den|dem|nicht|nur|keine?|f\u00fcr|mit|von|aus|bei|Datei|Teil|vorhanden|'
    r'Messung(en)?|gemessen|unbelegt|unbekannt|Referenz|Kennung\w*|Abbild\w*|Stand|lokal|ohne|wie|zus\u00e4tzlich|'
    r'Vollflash|Kalibrierbereich|gemischt|historisch|vollst\u00e4ndig\w*|Steuerger\u00e4t\w*|Hersteller|Architektur|'
    r'Familie|Verfahren|Muster|Grenzen|Quellen|Fahrzeuge|exakt|Datenrolle)\b')


def _shown_catalogue_texts(e):
    """Every catalogue text the dialog shows for an entry, as it is shown in English."""
    loc = lambda text, explicit='': support.localized(text, True, explicit)  # noqa: E731
    texts = [loc(e.processor), loc(e.processor_source), loc(e.limits, e.limits_en), loc(e.needed, e.needed_en)]
    texts += [loc(c.note, c.note_en) for c in e.capabilities.values()]
    texts += [loc(m.label) for m in e.measurements] + [loc(m.limits) for m in e.measurements]
    texts += [loc(v.get(k, '')) for v in e.vehicles for k in ('detail', 'evidence', 'source')]
    texts += [loc(s.get('title', '')) for s in e.sources]
    texts += [loc(e.transmission), loc(e.manufacturer_source)] + [loc(m.reference) for m in e.measurements]  # 1.22
    return [t for t in texts if t]


def test_every_catalogue_text_shown_in_english_is_english():
    left = {t for e in support.load() for t in _shown_catalogue_texts(e) if GERMAN.search(t)}
    assert not left, f'{len(left)} catalogue texts without English (recognition/data/ecu_support_en.json): ' \
                     f'{sorted(left)[:5]}'
    e = support.load()[0]
    assert support.localized(e.processor_source, False) == e.processor_source      # German stays as stored


# 1.21.0 Stable: the word list above missed German texts without umlauts or listed words ("Motor N55",
# "Korrektur gesperrt bis zum OEM-Nachweis.", "Projektdokumentation", ...). A text the translation leaves unchanged
# may only consist of names and identifiers.
NAMES = {'Speeduino', 'Infineon', 'TriCore', 'Motorola', 'PowerPC', 'Renesas', 'SuperH', 'Subaru', 'Volvo',
         'manufacturer', 'measured', 'data', 'third', 'party', 'Actronics'}   # evidence codes, vendor names


def _name_like(text):
    for token in re.split(r'[\s(),;:/+]+', re.sub(r'https?://\S+', '', text)):   # addresses are never translated
        if not token or re.search(r'[\d_]', token):          # software numbers, file names, 37IIAFAA, MPC5xx
            continue
        if any(part and not (part.isupper() or part in NAMES) for part in token.split('-')):
            return False
    return True


def test_catalogue_texts_left_untranslated_are_names():
    left = set()
    for e in support.load():
        pairs = [(e.processor, ''), (e.processor_source, ''), (e.limits, e.limits_en), (e.needed, e.needed_en)]
        pairs += [(c.note, c.note_en) for c in e.capabilities.values()]
        pairs += [(m.label, '') for m in e.measurements] + [(m.limits, '') for m in e.measurements]
        pairs += [(v.get(k, ''), '') for v in e.vehicles for k in ('detail', 'evidence', 'source')]
        pairs += [(s.get('title', ''), '') for s in e.sources]
        left |= {t for t, x in pairs if t and support.localized(t, True, x) == t and not _name_like(t)}
    assert not left, f'{len(left)} catalogue texts without English (recognition/data/ecu_support_en.json): ' \
                     f'{sorted(left)[:5]}'
    assert _name_like('Speeduino Miata_PNP96-98_SpeedyEFI') and _name_like('Infineon AURIX (TriCore)')
    assert not _name_like('Motor N55') and not _name_like('Original-BIN + A2L')
    assert _name_like('Actronics, TCU DSG 6 DQ250 (02E), https://actronics.co.uk/tcu/dsg-6-dq250-02e')
    assert not _name_like('Leebmann24, Teileseite DME, https://www.leebmann24.com/x')


def test_catalogue_translation_table_and_generator_phrases():
    table, templates = support._translations()
    assert table and len(templates) >= 4                                          # the data file loads
    assert support.text_en('MSD80-N53/N54 (Kalibrierbereich)') == 'MSD80-N53/N54 (calibration area)'
    assert support.text_en('uneinheitlich in der Drittquelle (A / B)') == 'inconsistent in the third-party source (A / B)'
    also = ('Drittquelle nennt zus\u00e4tzlich TC1797 (weicht von der Mehrheit der Plattform ab; '
            'nicht \u00fcbernommen, ungepr\u00fcft).')
    assert support.text_en('Teil-XDF. ' + also) == ('Partial XDF. The third-party source also names TC1797 (differs '
                                                    'from the majority of the platform; not adopted, unchecked).')
    assert support.text_en('Unbekannter Text') == 'Unbekannter Text'              # never invented
    assert support.localized('Teil-XDF.', True, 'explicit') == 'explicit'         # *_en fields take precedence


def test_support_dialog_in_english_shows_no_german():
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication, QComboBox, QLabel
    from ecu_studio.core import i18n
    from ecu_studio.ui.support_dialog import SupportDialog
    app = QApplication.instance() or QApplication([])
    before = i18n.language()
    i18n.set_language('en')
    try:
        dialog = SupportDialog(None, 'probe.bin')
        texts = [dialog.windowTitle()] + [label.text() for label in dialog.findChildren(QLabel)]
        texts += [box.itemData(i, Qt.DisplayRole) or box.itemText(i) for box in dialog.findChildren(QComboBox)
                  for i in range(box.count())]
        proxy = dialog.proxy
        texts += [str(proxy.headerData(c, Qt.Horizontal) or '') for c in range(proxy.columnCount())]
        texts += [str(proxy.index(r, c).data() or '') for r in range(proxy.rowCount()) for c in range(proxy.columnCount())]
        for r in range(proxy.rowCount()):
            dialog.table.selectRow(r)
            app.processEvents()
            texts += dialog.detail.toPlainText().splitlines()
        dialog.close()
    finally:
        i18n.set_language(before)
    left = sorted({t for t in texts if GERMAN.search(t)})
    assert not left, f'{len(left)} German texts in the English dialog: {left[:5]}'
    assert any('No result is a release for flashing.' in t for t in texts)
