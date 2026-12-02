"""1.21.0 Stable decisions (docs/STABLE_1.21.0.md section 3).

E1: function hypotheses are off by default; switched on only through the menu, then the function review filters
    and the function text of the detail view come back. Starting the program stores nothing.
E2: finds that rest on the TriCore code evidence added in 1.21.0-rc2 (curve routines, axes only the code reads as
    axes, the two axis searches of one routine) carry a mark at the start of evidence and note; finds of the
    mechanisms published before (interpolation calls with strict axes, record heads) do not. Geometry and origin
    are unchanged (synthetic images only).
"""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

import pytest

from ecu_studio.core.model import BinaryImage
from ecu_studio.core.scoped_scan import scan_calibration_candidates
from ecu_studio.core.structure_scan import (CALL_LAYOUT, CURVE_ORIGIN, EXPERIMENTAL_CODE_NOTE,
                                            experimental_code_basis)


def _marked(maps):
    return {m.offset for m in maps if m.label_evidence.startswith(EXPERIMENTAL_CODE_NOTE)}


# --- E1 ------------------------------------------------------------------------------------------------------

def test_function_hypotheses_are_off_by_default_and_switch_on_through_the_menu(tmp_path, monkeypatch):
    from tests.test_review_function_axes import _maps
    from tests.test_ui_filters_banner import _window
    from ecu_studio.ui.main_window import FUNCTION_FILTERS, FUNCTION_HYPOTHESES_KEY
    app, w = _window(tmp_path, monkeypatch)
    maps = _maps()
    w.load_state(BinaryImage(bytes(0x4000)), maps, [], '', None)
    items = lambda: [w.tier_filter.itemText(i) for i in range(w.tier_filter.count())]
    assert not w.function_hypotheses_action.isChecked() and not w.function_hypotheses_enabled()
    assert not set(FUNCTION_FILTERS) & set(items())
    assert w.settings.value(FUNCTION_HYPOTHESES_KEY) is None          # starting stores nothing
    w.select_map(maps[3])
    assert 'Funktion unbekannt' not in w.identification_detail.text()
    assert 'Achse' in w.map_hint.text()                                  # axis review aids stay on

    w.function_hypotheses_action.trigger()
    assert set(FUNCTION_FILTERS) <= set(items())
    assert 'Funktion unbekannt' in w.identification_detail.text()       # selected table refreshed at once
    w.tier_filter.setCurrentText(FUNCTION_FILTERS[0])
    assert w.catalog_model.rowCount() < len(maps)

    w.function_hypotheses_action.trigger()                               # off while a function filter is active
    assert w.tier_filter.currentIndex() == 0 and w.catalog_model.rowCount() == len(maps)
    assert not set(FUNCTION_FILTERS) & set(items())
    assert 'Funktion unbekannt' not in w.identification_detail.text()
    w.function_hypotheses_action.trigger()
    w.saved_fingerprint = w.project_state()
    w.close()

    _, again = _window(tmp_path, monkeypatch)                            # the choice is kept
    assert again.function_hypotheses_action.isChecked() and set(FUNCTION_FILTERS) <= {
        again.tier_filter.itemText(i) for i in range(again.tier_filter.count())}
    again.close()


@pytest.mark.parametrize('value, expected', [(True, True), ('true', True), ('1', True), (1, True),
                                             (False, False), ('false', False), ('0', False), (None, False),
                                             ('', False), ('yes please', False)])
def test_stored_switch_values(value, expected):
    from ecu_studio.ui.main_window import setting_enabled
    assert setting_enabled(value) is expected


# --- E2 ------------------------------------------------------------------------------------------------------

def test_code_curves_and_their_axes_are_marked_experimental():
    from test_tricore_code_curves import curve_image, values_of
    data, _, heads = curve_image()
    maps = scan_calibration_candidates(BinaryImage(data), use_definitions=False)
    curves = {m.offset for m in maps if m.label_origin == CURVE_ORIGIN}
    assert curves == {values_of(h) for h in heads}
    assert _marked(maps) == curves | {h + 2 for h in heads}              # each curve and its record axis
    assert all(m.notes.startswith(EXPERIMENTAL_CODE_NOTE) for m in maps if m.offset in _marked(maps))
    # the split-interpolation tables of the same image (published before rc2) carry no mark
    assert any(m.record_layout == CALL_LAYOUT and m.offset not in curves for m in maps)
    assert not {m.offset for m in maps if m.record_layout == CALL_LAYOUT} - curves & _marked(maps)


def test_only_records_with_code_only_axes_and_those_axes_are_marked():
    from test_tricore_code_axes import plateau_record_image
    plateau = (3, 7, 11)
    data, headers, starts = plateau_record_image(plateau=plateau)
    maps = scan_calibration_candidates(BinaryImage(data), use_definitions=False)
    marked = _marked(maps)
    assert {starts[i] for i in plateau} <= marked
    assert not {starts[i] for i in range(len(starts)) if i not in plateau} & marked
    # besides the three calls only their plateau X axes (after the two counts), not the strict Y axes
    assert marked - {starts[i] for i in plateau} == {headers[i] + 2 for i in plateau}


def test_tables_with_the_two_axis_searches_of_their_routine_are_marked():
    from test_tricore_code_axes import far_jump_code
    from test_tricore_refs import U8_TABLE, image_with
    data, tables = image_with(far_jump_code, n_tables=30, routines=U8_TABLE)
    maps = scan_calibration_candidates(BinaryImage(data), use_definitions=False)
    called = {m.offset for m in maps if m.record_layout == CALL_LAYOUT}
    marked = _marked(maps)
    assert tables[-6] in marked and marked <= set(tables[-6:])
    assert called & set(tables[:-6]) and not called & set(tables[:-6]) & marked


def test_mark_needs_one_of_the_rc2_mechanisms():
    class Call:
        def __init__(self, **kw):
            self.__dict__.update(kw)
    assert experimental_code_basis(Call(), CURVE_ORIGIN)
    assert experimental_code_basis(Call(axis_state='plateau'), 'x')
    assert experimental_code_basis(Call(prelookup=True, pre_scope='function'), 'x')
    assert not experimental_code_basis(Call(prelookup=False, pre_scope='function'), 'x')
    assert not experimental_code_basis(Call(prelookup=True, pre_scope='', axis_state=''), 'x')
    assert not experimental_code_basis(None, CURVE_ORIGIN)
