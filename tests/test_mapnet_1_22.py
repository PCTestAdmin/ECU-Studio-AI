"""1.22 experimental MapNet: safe model format, NumPy inference, two-stage reading search, opt-in only."""
import json
import struct

import numpy as np
import pytest

from ecu_studio.core.model import MapDefinition
from ecu_studio.recognition import mapnet as M


def _tiny_model():
    sklearn = pytest.importorskip('sklearn.ensemble')
    rng = np.random.default_rng(0)
    x = rng.normal(size=(400, 5))
    y = (x[:, 0] + .5 * x[:, 3] > 0).astype(int)
    sk = sklearn.HistGradientBoostingClassifier(max_iter=30, max_leaf_nodes=7, random_state=0).fit(x, y)
    return sk, x


def test_json_trees_match_sklearn_and_round_trip(tmp_path):
    sk, x = _tiny_model()
    net = M.MapNet.from_sklearn(sk, {})
    assert np.abs(net.predict(x) - sk.predict_proba(x)[:, 1]).max() < 1e-9
    net.save(tmp_path / 'm.json')
    back = M.MapNet.load(tmp_path / 'm.json')
    assert np.abs(back.predict(x) - net.predict(x)).max() == 0
    with pytest.raises(ValueError):
        back.predict(x[:, :4])


@pytest.mark.parametrize('damage', ['format', 'backwards', 'feature', 'nan', 'length'])
def test_damaged_model_files_are_refused(tmp_path, damage):
    sk, _ = _tiny_model()
    doc = json.loads(json.dumps(M.MapNet.from_sklearn(sk, {}).doc))
    t = doc['trees'][0]
    inner = t['leaf'].index(0)
    if damage == 'format':
        doc['format'] = 'pickle'
    elif damage == 'backwards':
        t['left'][inner] = 0 if inner else -1
    elif damage == 'feature':
        t['feature'][inner] = 99
    elif damage == 'nan':
        doc['trees'][0]['value'][0] = 'NaN'
    else:
        t['value'].pop()
    p = tmp_path / 'bad.json'
    p.write_text(json.dumps(doc).replace('"NaN"', 'NaN'))
    with pytest.raises((ValueError, TypeError)):
        M.MapNet.load(p)


def test_off_by_default_and_broken_path_is_ignored(monkeypatch, tmp_path):
    monkeypatch.delenv(M.ENV, raising=False)
    assert M.installed() is None
    (tmp_path / 'x.json').write_text('{"format": "nope"}')
    monkeypatch.setenv(M.ENV, str(tmp_path / 'x.json'))
    assert M.installed() is None


def _image(shift_rows=0):
    """Noise, a smooth 10 x 12 u16 table, noise. Returns bytes and the table offset."""
    rng = np.random.default_rng(4)
    head = rng.integers(0, 65536, 64).astype('>u2').tobytes()
    yy, xx = np.mgrid[0:10, 0:12]
    table = (1000 + 150 * yy + 90 * xx + 3 * xx * yy).astype('>u2').tobytes()
    tail = rng.integers(0, 65536, 64).astype('>u2').tobytes()
    return head + table + tail, len(head)


def test_cheap_stage_finds_the_true_reading_from_a_shifted_start():
    buf, off = _image()
    it = {'offset': off + 2 * 12 * 2, 'rows': 7, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}   # 2 rows late, cut
    cheap, own = M.cheap_readings(buf, it)
    true = {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    assert true in [rd for _, rd in cheap]
    assert cheap[0][1] == true and own < cheap[0][0]


class _Prefers:
    """Stand-in model: high score for one exact reading (via the cell-size feature row match), low otherwise."""
    def __init__(self, buf, want):
        self.want = M.features(buf, want)

    def predict(self, x):
        return np.where(np.all(np.isclose(np.atleast_2d(x), self.want), axis=1), .95, .2)


def _cand(**kw):
    base = dict(name='c', offset=0, rows=7, cols=12, dtype='u16', endian='big', source='heuristic', record_layout='')
    return MapDefinition(**(base | kw))


def test_search_corrects_only_unproven_candidates_and_never_verifies():
    buf, off = _image()
    true = {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    model = _Prefers(buf, true)
    plain = _cand(offset=off + 48)
    code = _cand(offset=off + 48, record_layout='candidate:code-reference')
    record = _cand(offset=off + 48, record_layout='candidate:nx,ny,x,y,z')
    verified = _cand(offset=off + 48, verified=True)
    with_axes = _cand(offset=off + 48, axes_x=list(range(12)))
    stats = {}
    out = M.search(buf, [plain], model, stats)
    assert (out[0].offset, out[0].rows, out[0].cols) == (off, 10, 12)
    assert out[0].verified is False and 'MapNet' in out[0].notes
    assert stats['searched'] == 1 and stats['replaced'] == 1
    for proven in (code, record, verified, with_axes):           # evidence: not even looked at
        stats = {}
        assert M.search(buf, [proven], model, stats) == [proven] and not stats


def test_search_keeps_a_reading_the_cheap_stage_already_ranks_best():
    buf, off = _image()
    true = _cand(offset=off, rows=10)
    stats = {}
    out = M.search(buf, [true], _Prefers(buf, {'offset': off + 2, 'rows': 10, 'cols': 12, 'dtype': 'u16',
                                                'endian': 'big'}), stats)
    assert out == [true] and stats.get('certain') == 1 and 'model_readings' not in stats


def test_search_does_not_move_onto_another_candidate():
    buf, off = _image()
    true = {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    neighbour = _cand(offset=off - 4, rows=1, cols=4, record_layout='candidate:record-axis')
    stats = {}
    out = M.search(buf, [_cand(offset=off + 48), neighbour], _Prefers(buf, true), stats)
    assert out[0].offset == off + 48 and stats['blocked_by_overlap'] == 1


def test_scan_unchanged_without_the_switch(monkeypatch):
    from ecu_studio.core.model import BinaryImage
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    monkeypatch.delenv(M.ENV, raising=False)
    buf, _ = _image()
    diag = {}
    scan_calibration_candidates(BinaryImage(buf * 4), use_definitions=False, diagnostics=diag)
    assert 'mapnet_search' not in diag


def test_layout_b_generator_truth_matches_bytes():
    from ecu_studio.tools import synth_maps as S
    buf, truth = S.build_image_b(np.random.default_rng(2), None, size=4096, synthetic_share=1.)
    maps = [u for u in truth if u['kind'] == 'map']
    assert maps and {u['layout'] for u in maps} <= set(S.LAYOUTS_B)
    for u in truth:
        if u['kind'] in ('map', 'axis', 'curve', 'header'):
            assert u['offset'] + u['rows'] * u['cols'] * S.DTYPES[u['dtype']][1] <= len(buf)
    hdr = next((u for u in truth if u['kind'] == 'header' and u['dtype'] == 'u16'), None)
    if hdr:
        fmt = ('>' if hdr['endian'] == 'big' else '<') + 'HH'
        assert all(v < 64 for v in struct.unpack_from(fmt, buf, hdr['offset']))


def _axes_then_table():
    rng = np.random.default_rng(5)
    noise = rng.integers(0, 65536, 40).astype('>u2').tobytes()
    ax = np.array([500, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 6500, 7000], dtype='>u2').tobytes()
    ay = np.array([10, 20, 40, 60, 80, 100, 130, 160, 200, 250], dtype='>u2').tobytes()
    yy, xx = np.mgrid[0:10, 0:12]
    table = (1000 + 150 * yy + 90 * xx + 3 * xx * yy).astype('>u2').tobytes()
    head = noise + ax + ay
    return head + table + noise, len(head), len(noise)


def test_monotonic_runs_find_axes_not_counters():
    buf, _, n0 = _axes_then_table()
    counter = np.arange(20, dtype='>u2').tobytes()
    runs = M.monotonic_runs(counter + buf)
    found = {(r.offset - len(counter), r.cols) for r in runs if r.dtype == 'u16' and r.endian == 'big'}
    assert (n0, 12) in found and (n0 + 24, 10) in found
    assert not any(r.offset < len(counter) and r.cols >= 10 for r in runs if r.dtype == 'u16')


def test_proposals_come_only_from_unexplained_axis_pairs():
    buf, off, _ = _axes_then_table()
    true = {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    stats = {}
    out = M.propose(buf, [], _Prefers(buf, true), stats)
    new = [m for m in out if (m.offset, m.rows, m.cols, m.dtype) == (off, 10, 12, 'u16')]
    assert len(new) == 1 and new[0].verified is False and new[0].label_origin == 'Experimenteller MapNet-Vorschlag'
    # a 2D candidate already there explains the axes: nothing new
    there = _cand(offset=off, rows=10, cols=12)
    assert M.propose(buf, [there], _Prefers(buf, true), {}) == [there]
    # without a model score above the bar nothing is proposed
    class Low:
        def predict(self, x):
            return np.full(len(np.atleast_2d(x)), .6)
    assert M.propose(buf, [], Low(), {}) == []


def test_v110_is_off_by_default_and_reproducible_on_request(monkeypatch):
    from ecu_studio.core import precision
    monkeypatch.delenv(precision.LEGACY_V110_ENV, raising=False)
    precision._structure_advisor.cache_clear()
    try:
        assert precision._structure_advisor() is None
        monkeypatch.setenv(precision.LEGACY_V110_ENV, '1')
        precision._structure_advisor.cache_clear()
        assert precision._structure_advisor() is not None          # the model file stays for reproduction
    finally:
        precision._structure_advisor.cache_clear()


def test_replaced_reading_drops_metadata_of_the_old_reading():
    """Issue #32: axis links, ECU address, type alternatives and evidence class described the OLD reading."""
    buf, off = _image()
    true = {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    stale = _cand(offset=off + 48, ecu_address=0x80001000, axis_x_offset=8, axis_x_dtype='u16', axis_x_step=2,
                  axis_x_ref='AX_ALT', dtype_alternatives=['s16'], type_alternatives=['Zündung'],
                  evidence_tier='Datenmuster', calibrated_rate=.4, candidate_region_start=off + 40, kind='Kraftstoff')
    stats = {}
    (new,) = M.search(buf, [stale], _Prefers(buf, true), stats)
    assert (new.offset, new.rows, new.cols) == (off, 10, 12) and stats['replaced'] == 1
    assert new.ecu_address is None and new.axis_x_offset is None and new.axis_x_ref == '' and new.axis_x_dtype == ''
    assert new.axis_x_step == 0 and new.dtype_alternatives == [] and new.type_alternatives == []
    assert new.evidence_tier == '' and new.calibrated_rate is None and new.candidate_region_start is None
    assert new.verified is False and new.name == stale.name and new.kind == 'Kraftstoff'   # identity kept
    assert '10' not in stale.notes and 'vorher 7×12 u16' in new.notes                       # old reading kept
    new.validate(len(buf))


def test_strided_and_definition_backed_candidates_are_never_reread():
    buf, off = _image()
    model = _Prefers(buf, {'offset': off, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'})
    for proven in (_cand(offset=off + 48, minor_stride_bits=32), _cand(offset=off + 48, major_stride_bits=32),
                   _cand(offset=off + 48, source='a2l'), _cand(offset=off + 48, source='xdf', verified=True)):
        stats = {}
        assert M.search(buf, [proven], model, stats) == [proven] and not stats


def test_reread_refuses_a_reading_outside_the_image():
    with pytest.raises(ValueError):
        M.reread(_cand(offset=0), {'offset': 990, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}, 1000, 'x')
