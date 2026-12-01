"""1.22 AI data: open corpus builder, data catalog, synthetic generator, tiny CNN, lab features (no firmware)."""
import json
import shutil
import subprocess
from pathlib import Path
import numpy as np
import pytest
from ecu_studio.tools import open_corpus as oc
from ecu_studio.tools import synth_maps as S
from ecu_studio.tools.data_catalog import CatalogError, check
from ecu_studio.tools.tiny_cnn import TinyCNN

ROOT = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------- open corpus

CPP = '''
// comment {1, 2}
static const float hardCodedveTable[3][4] = {
  {10.5, 11, 12, 13}, /* row */ {20, 21, 22, 23}, {30, 31, 32, 34}
};
static const uint8_t rpmBins[5] = {1, 2, 3, 4, 5};
static const float withCall[2][2] = {{f(1), 2}, {3, 4}};
static const int enumTable[2][2] = {{MODE_A, 2}, {3, 4}};
static const float wrongDims[2][3] = {{1, 2}, {3, 4}};
'''


def test_parse_cpp_reads_literal_tables_only():
    got = {r['name']: r for r in oc.parse_cpp(CPP)}
    assert set(got) == {'hardCodedveTable', 'rpmBins'}
    assert (got['hardCodedveTable']['rows'], got['hardCodedveTable']['cols']) == (3, 4)
    assert got['hardCodedveTable']['values'][0] == 10.5
    assert (got['rpmBins']['rows'], got['rpmBins']['cols']) == (5, 1)


def test_parse_msq_checks_dimensions_and_numbers():
    text = ('<constant cols="3" name="veTable" rows="2" units="%">1 2 3\n4 5 6</constant>'
            '<constant cols="3" name="bad" rows="2">1 2 3</constant><constant name="scalar">5</constant>'
            '<constant cols="1" name="text" rows="1">"abc"</constant>')
    got = oc.parse_msq(text)
    assert [r['name'] for r in got] == ['veTable'] and got[0]['values'] == [1, 2, 3, 4, 5, 6]


def _rec(name, values, rows, cols, group='honda', fmt='cpp'):
    r = {'name': name, 'values': [float(v) for v in values], 'rows': rows, 'cols': cols, 'engine_group': group,
         'repo': 'rusefi/rusefi', 'path': f'{name}.{fmt}', 'git_blob': 'x', 'source_format': fmt}
    r['kind'] = oc.kind(r)
    r['id'] = f'{group}:{name}:{rows}x{cols}'
    r['value_sha256'] = oc.value_hash(r)
    return r


def test_encodings_and_resized_copies_are_one_base_table():
    y, x = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 8), indexing='ij')
    base = (x ** 1.5 + .5 * y) * 100
    scaled = base * 10 + 7                                           # other unit / scaling
    y2, x2 = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 16), indexing='ij')
    bigger = (x2 ** 1.5 + .5 * y2) * 100                             # same table stored at 16 x 16
    other = np.sin(x * 6) * 50 + y * 3
    recs = [_rec('a', base.ravel(), 8, 8), _rec('b', scaled.ravel(), 8, 8, 'mazda'),
            _rec('c', bigger.ravel(), 16, 16, 'hyundai'), _rec('d', other.ravel(), 8, 8)]
    oc.assign_base_ids(recs)
    assert recs[0]['base_id'] == recs[1]['base_id'] == recs[2]['base_id'] != recs[3]['base_id']
    data = oc.compact(recs, [{'repo': 'rusefi/rusefi', 'commit': 'c'}])
    assert data['summary']['base_tables'] == {'map': 2}
    shared = next(t for t in data['tables'] if len(t['occurrences']) == 3)
    assert shared['family'] == 'shared-defaults' and len(shared['values']) == 256   # most informative copy


def test_family_is_the_leakage_unit():
    assert oc.family_of({'hyundai'}) == 'hyundai'
    assert oc.family_of({'other:january_tune', 'test'}) == 'rusefi-generic'
    assert oc.family_of({'honda', 'other:26october'}) == 'shared-defaults'


@pytest.mark.skipif(shutil.which('git') is None, reason='git not available')
def test_collect_refuses_unlisted_and_modified_checkouts(tmp_path):
    repo = tmp_path / 'r'
    (repo / 'firmware/config/engines').mkdir(parents=True)
    (repo / 'firmware/config/engines/honda_x.cpp').write_text(CPP, encoding='utf-8')
    (repo / 'license.txt').write_text('GPL', encoding='utf-8')
    git = lambda *a: subprocess.run(['git', '-C', str(repo), *a], check=True, capture_output=True)
    git('init', '-q')
    git('-c', 'user.email=t@t', '-c', 'user.name=t', 'add', '.')
    git('-c', 'user.email=t@t', '-c', 'user.name=t', 'commit', '-qm', 'x')
    recs, src = oc.collect(repo, 'rusefi/rusefi')
    assert {r['name'] for r in recs} == {'hardCodedveTable', 'rpmBins'} and src['files_read'] == 1
    assert all(r['git_blob'] and r['engine_group'] == 'honda' for r in recs)
    with pytest.raises(SystemExit, match='reviewed source list'):
        oc.collect(repo, 'someone/else')
    (repo / 'firmware/config/engines/honda_x.cpp').write_text(CPP + '\n', encoding='utf-8')
    with pytest.raises(SystemExit, match='modified'):
        oc.collect(repo, 'rusefi/rusefi')


def test_shipped_open_corpus_loads_and_counts_base_tables():
    data = oc.load(ROOT / 'ml/data/open_corpus_v1.json')
    assert data['summary']['base_tables'] == {'axis': 35, 'curve': 34, 'map': 40}
    assert {s['repo'] for s in data['sources']} == {'rusefi/rusefi', 'FOME-Tech/fome-fw'}
    assert all(s['training_allowed'] and len(s['commit']) == 40 for s in data['sources'])
    assert len({t['base_id'] for t in data['tables']}) == len(data['tables'])
    assert (ROOT / 'ml/data/open_corpus_v1.json').stat().st_size < 1024 * 1024        # firmware guard limit


# ---------------------------------------------------------------- catalog

def test_data_catalog_matches_its_files():
    summary = check(ROOT / 'ml/data_catalog.json')
    assert summary['open-corpus-v1']['base_tables']['map'] == 40
    assert summary['historical-holdout']['role'] == 'regression-only'


def test_data_catalog_refuses_private_or_unlicensed_training(tmp_path):
    doc = json.loads((ROOT / 'ml/data_catalog.json').read_text(encoding='utf-8'))
    doc['datasets'] = [d for d in doc['datasets'] if 'path' not in d]
    private = next(d for d in doc['datasets'] if d['id'] == 'historical-holdout')
    private['role'] = 'train'
    path = tmp_path / 'c.json'
    path.write_text(json.dumps(doc), encoding='utf-8')
    with pytest.raises(CatalogError, match='training clearance'):
        check(path)
    private['training_allowed'] = True
    path.write_text(json.dumps(doc), encoding='utf-8')
    with pytest.raises(CatalogError, match='private data'):
        check(path)


def test_data_catalog_refuses_changed_file(tmp_path):
    doc = json.loads((ROOT / 'ml/data_catalog.json').read_text(encoding='utf-8'))
    corpus = tmp_path / 'data/open_corpus_v1.json'
    corpus.parent.mkdir()
    corpus.write_bytes((ROOT / 'ml/data/open_corpus_v1.json').read_bytes() + b' ')
    doc['datasets'] = [d for d in doc['datasets'] if d['id'] == 'open-corpus-v1']
    (tmp_path / 'c.json').write_text(json.dumps(doc), encoding='utf-8')
    with pytest.raises(CatalogError, match='checksum'):
        check(tmp_path / 'c.json')


# ---------------------------------------------------------------- generator

def test_generated_image_truth_reads_back_exactly():
    rng = np.random.default_rng(3)
    real = S.surface(rng, 6, 9)
    buf, truth = S.build_image(rng, [real], size=6000, synthetic_share=0.)
    maps = [t for t in truth if t['kind'] == 'map']
    first = next(t for t in maps if t.get('source') == 'real')
    a = S.read(buf, **S.interpretation(first))
    assert a.shape == (6, 9)
    n = (a - a.min()) / np.ptp(a)
    assert np.abs(n - real).max() < .02 or first['dtype'] in ('u8', 's8')      # 8 bit quantisation
    kinds = {t['kind'] for t in truth}
    assert {'map', 'axis'} <= kinds and len(buf) >= 6000


def test_alternatives_are_wrong_readings_of_the_same_bytes():
    rng = np.random.default_rng(5)
    for _ in range(20):
        buf, truth = S.build_image(rng, size=8000)
        for t in (u for u in truth if u['kind'] == 'map'):
            truth_key = S.interpretation(t)
            for kind, alt in S.alternatives(buf, t, truth, rng):
                assert kind in S.NEGATIVE_KINDS and alt != truth_key
                S.read(buf, **alt)                                    # inside the image


def test_mine_hard_returns_top_scored_negatives():
    rows = [{'y': 0, 'k': i} for i in range(5)] + [{'y': 1, 'k': 9}]
    got = S.mine_hard([.1, .9, .3, .8, .2, 1.], rows, 2)
    assert [r['k'] for r in got] == [1, 3]


# ---------------------------------------------------------------- tiny CNN

def test_tiny_cnn_gradients_match_finite_differences():
    net = TinyCNN(3, embed=3, channels=4, seed=1)
    rng = np.random.default_rng(0)
    x, y = rng.integers(0, 256, (4, 20)), np.array([0, 1, 2, 1])
    grads = net._backward(x, y, np.ones(3))

    def loss():
        logits, _ = net._forward(x)
        z = np.exp(logits - logits.max(1, keepdims=True))
        return -np.mean(np.log((z / z.sum(1, keepdims=True))[np.arange(4), y]))
    for name in ('E', 'W1', 'W2', 'W3', 'b2'):
        a = net.p[name]
        i = np.unravel_index(np.argmax(np.abs(grads[name])), a.shape)
        old = a[i]
        a[i] = old + 1e-5
        up = loss()
        a[i] = old - 1e-5
        down = loss()
        a[i] = old
        assert abs((up - down) / 2e-5 - grads[name][i]) < 1e-6


def test_tiny_cnn_learns_and_round_trips_through_json(tmp_path):
    rng = np.random.default_rng(1)
    smooth = np.clip(np.cumsum(rng.integers(-2, 3, (200, 64)), axis=1) + 128, 0, 255)
    noise = rng.integers(0, 256, (200, 64))
    x = np.vstack([smooth, noise])
    y = np.array([0] * 200 + [1] * 200)
    net = TinyCNN(2, seed=0).fit(x, y, epochs=4, seed=0)
    assert np.mean(net.predict_proba(x).argmax(1) == y) > .9
    net.save(tmp_path / 'm.json')
    again = TinyCNN.load(tmp_path / 'm.json')
    assert np.allclose(again.predict_proba(x[:5]), net.predict_proba(x[:5]))
    doc = json.loads((tmp_path / 'm.json').read_text())
    doc['params']['W1'] = doc['params']['W1'][:-1]
    (tmp_path / 'bad.json').write_text(json.dumps(doc))
    with pytest.raises(ValueError, match='shapes'):
        TinyCNN.load(tmp_path / 'bad.json')


# ---------------------------------------------------------------- lab features

def test_context_features_separate_true_from_shifted_reading():
    from ecu_studio.tools.hybrid_lab import CONTEXT_NAMES, context_features
    rng = np.random.default_rng(2)
    z = S.surface(rng, 10, 12, 'ramp')
    raw = S.quantise(z, 'u16', rng)
    pad = b'\xff' * 8
    buf = pad + S.pack(raw, 'u16', 'big') + pad
    true = {'offset': 8, 'rows': 10, 'cols': 12, 'dtype': 'u16', 'endian': 'big'}
    wide = dict(true, cols=13, rows=9)
    f_true = context_features(buf, true, S.read(buf, **true))
    f_wide = context_features(buf, wide, S.read(buf, **wide))
    assert len(f_true) == len(CONTEXT_NAMES)
    stride = CONTEXT_NAMES.index('stride_ratio')
    assert f_true[stride] < 1 < f_wide[stride]                        # one column more breaks the rows
    swapped = dict(true, endian='little')
    f_swap = context_features(buf, swapped, S.read(buf, **swapped))
    assert f_true[CONTEXT_NAMES.index('endian_ratio')] < 1 < f_swap[CONTEXT_NAMES.index('endian_ratio')]


def test_context_advisor_hook_is_used_only_when_present(monkeypatch):
    from ecu_studio.core import precision
    from ecu_studio.core.model import BinaryImage, MapDefinition
    from ecu_studio.recognition import calibration_ranker
    y, x = np.meshgrid(np.arange(10), np.arange(10), indexing='ij')
    raw = (400 + 37 * x + 23 * y + 3 * x * y).astype('>u2')
    image = BinaryImage(b'\xff' * 16 + raw.tobytes() + b'\xff' * 16)
    seen = []

    class Advisor:
        threshold = .5

        def assess(self, a):
            return {'score': .25}

        def assess_candidate(self, img, m, a):
            seen.append((img is image, m.offset))
            return {'score': .123}
    monkeypatch.setattr(calibration_ranker, 'installed_ranker', lambda: Advisor())
    cand = MapDefinition(name='c', offset=16, rows=10, cols=10, dtype='u16', endian='big', source='test')
    out = precision.rank_candidates(image, [cand])
    assert seen == [(True, 16)] and 'Preset-Rangwert 0.123' in out[0].notes
    del Advisor.assess_candidate
    seen.clear()
    cand = MapDefinition(name='c', offset=16, rows=10, cols=10, dtype='u16', endian='big', source='test')
    assert 'Preset-Rangwert 0.250' in precision.rank_candidates(image, [cand])[0].notes and not seen


class _Stub:
    def __init__(self, mode):
        self.mode = mode

    def predict_proba(self, x):
        n = len(x)
        s = np.full(n, .9) if self.mode == 'flat' else np.linspace(.2, .95, n)
        return np.column_stack([1 - s, s])


def _found(layout, offset=64):
    from ecu_studio.core.model import MapDefinition
    return MapDefinition(name='c', offset=offset, rows=6, cols=8, dtype='u16', endian='big', record_layout=layout,
                         source='heuristic')                         # scanner output; definitions are never reread


def test_reading_search_keeps_evidenced_candidates_and_needs_a_margin():
    from ecu_studio.tools.reading_search import Searcher
    rng = np.random.default_rng(4)
    buf = bytes(rng.integers(0, 256, 2048, dtype=np.uint8))
    header = _found('candidate:nx,ny,x,y,z')
    assert Searcher(_Stub('rise'), None).refine(buf, [header])[0] is header         # own evidence: never searched
    plain = _found('')
    assert Searcher(_Stub('flat'), None).refine(buf, [plain])[0] is plain           # no margin: unchanged
    s = Searcher(_Stub('rise'), None)
    new = s.refine(buf, [_found('')])[0]
    assert (new.offset, new.rows, new.cols) != (64, 6, 8) and not new.verified and 'MapNet-Suche' in new.notes
    blocked = Searcher(_Stub('rise'), None)
    out = blocked.refine(buf, [_found(''), _found('candidate:code-reference', offset=64 + 96)])
    assert blocked.stats['blocked_by_overlap'] + blocked.stats['replaced'] == 1
    assert all(lo_hi[0].offset + lo_hi[0].length <= lo_hi[1].offset or lo_hi[1].offset + lo_hi[1].length <= lo_hi[0].offset
               for lo_hi in [out])
