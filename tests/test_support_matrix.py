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


def test_support_dialog_lists_every_entry_with_details():
    from PySide6.QtWidgets import QApplication
    from ecu_studio.ui.support_dialog import SupportDialog, detail_html
    app = QApplication.instance() or QApplication([])
    dialog = SupportDialog(None, 'Familie <EDC17CP09>')
    assert dialog.table.rowCount() == len(support.load())
    labels = {status_label for status_label in (v[0] for v in STATUSES.values())}
    cells = [dialog.table.item(r, 4).text() for r in range(dialog.table.rowCount())]
    assert all(any(label in c for label in labels) for c in cells)
    assert 'Flashfreigabe' in dialog.detail.toPlainText()
    for e in support.load():
        assert '<script' not in detail_html(e)
    dialog.close()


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
         'manufacturer', 'measured', 'data'}


def _name_like(text):
    for token in re.split(r'[\s(),;:/+]+', text):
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
    from PySide6.QtWidgets import QApplication, QLabel
    from ecu_studio.core import i18n
    from ecu_studio.ui.support_dialog import SupportDialog
    app = QApplication.instance() or QApplication([])
    before = i18n.language()
    i18n.set_language('en')
    try:
        dialog = SupportDialog(None, 'probe.bin')
        texts = [dialog.windowTitle(), dialog.findChild(QLabel).text()]
        table = dialog.table
        texts += [table.horizontalHeaderItem(c).text() for c in range(table.columnCount())]
        texts += [table.item(r, c).text() for r in range(table.rowCount()) for c in range(table.columnCount())]
        for r in range(table.rowCount()):
            table.selectRow(r)
            app.processEvents()
            texts += dialog.detail.toPlainText().splitlines()
        dialog.close()
    finally:
        i18n.set_language(before)
    left = sorted({t for t in texts if GERMAN.search(t)})
    assert not left, f'{len(left)} German texts in the English dialog: {left[:5]}'
    assert any('No result is a release for flashing.' in t for t in texts)
