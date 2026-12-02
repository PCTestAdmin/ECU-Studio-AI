from __future__ import annotations
import copy
import json
from pathlib import Path
import pytest
from ecu_studio.core.a2l import parse_a2l
from ecu_studio.core.model import BinaryImage, MapDefinition, save_project, load_project, read_project_snapshots
from ecu_studio.core.versioning import make_snapshot, plan_restore, apply_restore, validate_snapshot


def test_versions_single_undo_and_selective_restore():
    img = BinaryImage(bytes(range(128)))
    m = MapDefinition('map', 16, rows=2, cols=2, dtype='u16')
    img.write(17, b'\xCC')
    base = make_snapshot(img, 'v1', 'Kontrollstand')
    img.write(17, b'\xDD')
    img.write(80, b'\xEE')
    preview = plan_restore(img, base, m)
    assert preview.changed_bytes == 1 and preview.selected_map == 'map'
    assert img.byte(17) == 0xDD  # no edit during preview
    assert apply_restore(img, preview)
    assert img.byte(17) == 0xCC and img.byte(80) == 0xEE
    img.undo()
    assert img.byte(17) == 0xDD and img.byte(80) == 0xEE
    img.redo()
    assert img.byte(17) == 0xCC
    whole = plan_restore(img, base)
    assert whole.changed_bytes == 1
    assert apply_restore(img, whole)
    assert img.byte(80) == 80


def test_snapshot_guard_and_staleness_and_tampering():
    img = BinaryImage(bytes(range(64)))
    snap = make_snapshot(img, 'clean')
    img.write(5, b'\xFA')
    preview = plan_restore(img, snap)
    img.write(5, b'\xFC')
    with pytest.raises(ValueError, match='veraltet'):
        apply_restore(img, preview)
    assert img.byte(5) == 0xFC
    evil = copy.deepcopy(snap)
    evil['patches'] = [[1, 200]]
    with pytest.raises(ValueError, match='Integrität'):
        validate_snapshot(img, evil)
    other = BinaryImage(bytes([0])*64)
    with pytest.raises(ValueError, match='Original-BIN'):
        plan_restore(other, snap)
    with pytest.raises(ValueError, match='Versionsname'):
        make_snapshot(img, '')


def test_snapshots_project_roundtrip(tmp_path):
    source = tmp_path/'ori.bin'; source.write_bytes(bytes(range(100)))
    img = BinaryImage.from_file(str(source)); img.write(10, b'\xFF')
    snap = make_snapshot(img, 'Revision A')
    project = tmp_path/'a.ecustudio'
    save_project(str(project), img, [], [], '', [snap])
    loaded, maps, marks, notes = load_project(str(project))
    result = read_project_snapshots(str(project), loaded)
    assert result == [snap]
    assert plan_restore(loaded, result[0]).changed_bytes == 0
    old = tmp_path/'old.ecustudio'
    save_project(str(old), img, [], [], '')
    assert read_project_snapshots(str(old), loaded) == []


A2L = '''ASAP2_VERSION 1 71
/begin PROJECT P "a"
/begin MODULE M "b"
 /begin MOD_COMMON "common" BYTE_ORDER MSB_FIRST /end MOD_COMMON
 /begin RECORD_LAYOUT RL FNC_VALUES 1 UWORD ROW_DIR DIRECT /end RECORD_LAYOUT
 /begin RECORD_LAYOUT COL FNC_VALUES 1 UWORD COLUMN_DIR DIRECT /end RECORD_LAYOUT
 /begin COMPU_METHOD SCALE "conversion" LINEAR "%5.0" "rpm" COEFFS_LINEAR 2 5 /end COMPU_METHOD
 /begin CHARACTERISTIC FOO "arbitrary calibration" MAP 0x801000 RL 0 NO_COMPU_METHOD 0 3000
  MATRIX_DIM 4 3 1
  /begin AXIS_DESCR FIX_AXIS RPM SCALE 4 0 6000 FIX_AXIS_PAR_DIST 100 50 4 /end AXIS_DESCR
  /begin AXIS_DESCR FIX_AXIS LOAD NO_COMPU_METHOD 3 0 100 FIX_AXIS_PAR 10 1 3 /end AXIS_DESCR
 /end CHARACTERISTIC
 /begin CHARACTERISTIC BAD "unsafe column order" CURVE 0x802000 COL 0 NO_COMPU_METHOD 0 3000 MATRIX_DIM 4 1 1 /end CHARACTERISTIC
/end MODULE
/end PROJECT'''


def test_a2l_fixed_axes_and_explicit_column_rejection():
    cat = parse_a2l(A2L)
    result = cat.link(file_size=16384, ecu_anchor=0x800000)
    assert len(result.maps) == 1
    item = result.maps[0]
    assert (item.rows,item.cols) == (3,4)
    assert item.axes_x == [205,305,405,505]
    assert item.axes_y == [10,12,14]
    assert any('zeilenweise' in err for err in result.unsupported)


# ---- issues #50 and #52: definition-only changes and padding bytes in version comparisons ------------------------
def _two_versions(maps_a, maps_b, patch_a=(), patch_b=()):
    from ecu_studio.core.versioning import compare_snapshots
    image = BinaryImage(bytes(range(256)) * 8)
    snaps = []
    for maps, patch in ((maps_a, patch_a), (maps_b, patch_b)):
        for pos, value in patch:
            image.write(pos, bytes([value]))
        snaps.append(make_snapshot(image, f'Stand {len(snaps)}', maps=maps))
        for pos, _ in patch:
            image.write(pos, bytes([image.original[pos]]))
    return compare_snapshots(image, snaps[0], snaps[1], maps_b)


@pytest.mark.parametrize('change', [dict(factor=0.5), dict(bias=-40.0), dict(unit='°C'), dict(endian='little'),
                                    dict(axis_x_ref='AX_NEU'), dict(axis_x_dtype='u16', axis_x_offset=8),
                                    dict(storage_order='column-major'), dict(major_stride_bits=16)])
def test_definition_only_change_is_reported(change):
    from dataclasses import replace
    base = MapDefinition('KF', 0x100, 4, 4, 'u8', 'big')
    diff = _two_versions([base], [replace(base, **change)])
    assert diff['changed_bytes'] == 0 and diff['definitions_added'] == [] and diff['definitions_removed'] == []
    assert set(diff['definitions_modified']['KF']) >= set(change)


def test_annotation_changes_and_duplicate_names_are_kept_apart():
    from dataclasses import replace
    a = MapDefinition('KF', 0x100, 4, 4, 'u8', 'big')
    twins = [MapDefinition('Dup', 0x200, 2, 2, 'u8'), MapDefinition('Dup', 0x200, 2, 2, 'u16')]
    diff = _two_versions([a, *twins, MapDefinition('Alt', 0x300, 2, 2, 'u8')],
                         [replace(a, verified=True, notes='geprüft'), *twins, MapDefinition('Neu', 0x340, 2, 2, 'u8')])
    assert diff['definitions_modified'] == {} and diff['definitions_annotation_changed'] == {'KF': ['notes', 'verified']}
    assert diff['definitions_added'] == ['Neu'] and diff['definitions_removed'] == ['Alt']
    assert diff['definitions_ambiguous'] == ['Dup']                          # not guessed
    moved = _two_versions([a], [replace(a, offset=0x140)])                   # same name, other place
    assert moved['definitions_modified'] == {'KF': ['offset']}


def test_padding_bytes_of_strided_maps_count_outside_the_map():
    # 2 x 2 u8 cells; the line stride counts from the last cell: rows at 0x100 and 0x104, 0x102/0x103 are padding
    padded = MapDefinition('Pad', 0x100, 2, 2, 'u8', minor_stride_bits=24)
    assert [padded.cell_offset(r, c) for r in range(2) for c in range(2)] == [0x100, 0x101, 0x104, 0x105]
    diff = _two_versions([padded], [padded], patch_b=[(0x102, 0xAA), (0x103, 0xAB)])
    assert diff['changed_bytes'] == 2 and diff['maps_changed'] == {} and diff['bytes_outside_maps'] == 2
    mixed = _two_versions([padded], [padded], patch_b=[(0x102, 0xAA), (0x105, 0xAB)])
    assert mixed['maps_changed'] == {'Pad': 1} and mixed['bytes_outside_maps'] == 1
    col = MapDefinition('Col', 0x200, 2, 2, 'u8', storage_order='column-major', minor_stride_bits=24)
    rev = MapDefinition('Rev', 0x300, 2, 2, 'u8', major_stride_bits=-8)        # reversed but packed
    wide = MapDefinition('W', 0x400, 2, 2, 'u16', minor_stride_bits=32)        # cells 0x400-3, 0x406-9
    both = _two_versions([col, rev, wide], [col, rev, wide],
                         patch_b=[(0x202, 1), (0x204, 2), (0x301, 3), (0x404, 0x44), (0x407, 5)])
    assert both['maps_changed'] == {'Col': 1, 'Rev': 1, 'W': 1} and both['bytes_outside_maps'] == 2
    # overlapping maps: a changed byte held by both counts once outside-wise and for each map
    twin = MapDefinition('Twin', 0x104, 1, 2, 'u8')
    shared = _two_versions([padded, twin], [padded, twin], patch_b=[(0x105, 9)])
    assert shared['maps_changed'] == {'Pad': 1, 'Twin': 1} and shared['bytes_outside_maps'] == 0
