"""ECU Studio AI Hybrid Engine - experiment lab (1.22 development). Never writes into ``recognition/data``.

    python -m ecu_studio.tools.hybrid_lab --corpus ml/data/open_corpus_v1.json --out DIR [--seed 1] [--quick]

Components compared here (see docs/KI_HYBRID_1.22.md):
  * BinaryNet: region type of a 64-byte window (table / axis-curve / code / fill / text) - gradient boosting on byte
    statistics vs. a small 1D-CNN on raw bytes (``tiny_cnn``). Trained on synthetic images only.
  * MapNet: is this reading (offset, rows, cols, type, byte order) of the bytes the right one? Matrix features (as the
    shipped ranker v113) plus **context features** the matrix alone cannot show: stride comparison with one column
    more/less, boundary jumps before the start and after the end, byte order and type alternatives, alignment,
    byte statistics, a count header in front.
  * Fusion: weighted v113 + MapNet, stacked logistic regression over the scores, and the argmax ranking among the
    alternative readings of the same bytes.

Evaluation: grouped **leave-one-family-out** on the independent base tables of the open corpus - every real table is
tested exactly once, by models that never saw its family; thresholds and fusion weights come from an inner
grouped CV over the training families only (at most 3 family buckets). Synthetic tables are training material only, never test.
Two protocols: ``image`` (readings inside generated images, hard negatives) and ``encoding`` (the 1.21 protocol of
``ml_pipeline``: encodings plus easy/hard corruptions; for comparability with earlier numbers).
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
import platform
import struct
import sys
import time
import tracemalloc
import warnings
from pathlib import Path
import numpy as np

from ecu_studio.tools import synth_maps as S

REPORT_FORMAT = 'ecu-studio-hybrid-lab/1'
FOLD_OF = {'hyundai': 'hyundai', 'mazda': 'mazda', 'rusefi-generic': 'rusefi-generic',
           'shared-defaults': 'shared-defaults', 'honda': 'other-oem', 'ford': 'other-oem'}
REGIONS = ('table', 'axis-curve', 'code', 'fill', 'text')
WINDOW = 64
V113_SEEN_GROUPS = ('26october', 'january_tune', 'test-CurrentTune', 'simulator_tune', 'mazda')   # its train + validation


# ---------------------------------------------------------------- data

def real_maps(corpus: dict) -> list[dict]:
    from ecu_studio.tools.ml_pipeline import fingerprint
    out = []
    for t in corpus['tables']:
        if t['kind'] != 'map' or min(t['rows'], t['cols']) < 3:
            continue
        a = np.asarray(t['values'], dtype=float).reshape(t['rows'], t['cols'])
        if len(np.unique(a)) < 8:
            continue
        out.append({'id': t['base_id'], 'name': t['name'], 'family': t['family'], 'fold': FOLD_OF.get(t['family'], 'other-oem'),
                    'values': a, 'norm': (a - a.min()) / np.ptp(a), 'fp': fingerprint(a)})
    return out


def v113_exposure(tables: list[dict], old_corpus_path: Path) -> set[str]:
    """Base tables the shipped ranker v113 saw in training or validation (near-duplicate of such a record)."""
    from ecu_studio.tools.ml_pipeline import fingerprint
    old = json.loads(Path(old_corpus_path).read_text(encoding='utf-8'))
    seen = [fingerprint(np.asarray(r['values'], dtype=float)) for r in old['records']
            if r['engine_group'] in V113_SEEN_GROUPS and min(np.asarray(r['values']).shape) >= 2]
    return {t['id'] for t in tables if any(float(np.mean(np.abs(t['fp'] - f))) <= .015 for f in seen)}


# ---------------------------------------------------------------- features

def _jump(a: np.ndarray, axis: int) -> float:
    spread = float(np.percentile(a, 95) - np.percentile(a, 5)) or 1.
    return float(np.median(np.abs(np.diff(a, axis=axis)))) / spread if a.shape[axis] > 1 else 1.


def _vertical(buf, it, cols) -> float:
    size = S.DTYPES[it['dtype']][1]
    n = it['rows'] * it['cols']
    rows = n // cols
    if cols < 2 or rows < 2:
        return 1.
    try:
        return _jump(S.read(buf, it['offset'], rows, cols, it['dtype'], it['endian']), 0)
    except (ValueError, struct.error):
        return 1.


def _cell(buf, it, offset) -> float | None:
    try:
        return float(S.read(buf, offset, 1, 1, it['dtype'], it['endian'])[0, 0])
    except (ValueError, struct.error):
        return None


def context_features(buf: bytes, it: dict, a: np.ndarray) -> np.ndarray:
    """What the bytes around and under a reading say about it (scale free, bounded)."""
    size = S.DTYPES[it['dtype']][1]
    o, r, c = it['offset'], it['rows'], it['cols']
    spread = float(np.percentile(a, 95) - np.percentile(a, 5)) or 1.
    v0, h0 = _jump(a, 0), _jump(a, 1)
    vm, vp = _vertical(buf, it, c - 1), _vertical(buf, it, c + 1)
    stride = v0 / (min(vm, vp) + 1e-3)
    typical = max(v0, h0, 1e-3)
    prev, nxt = _cell(buf, it, o - size), _cell(buf, it, o + r * c * size)
    b_prev = min(abs(prev - a[0, 0]) / spread / typical, 50.) if prev is not None else 50.
    b_next = min(abs(nxt - a[-1, -1]) / spread / typical, 50.) if nxt is not None else 50.
    try:
        above = S.read(buf, o - c * size, 1, c, it['dtype'], it['endian'])[0]
        row_above = min(float(np.median(np.abs(above - a[0]))) / spread / typical, 50.)
    except (ValueError, struct.error):
        row_above = 50.
    try:
        below = S.read(buf, o + r * c * size, 1, c, it['dtype'], it['endian'])[0]
        row_below = min(float(np.median(np.abs(below - a[-1]))) / spread / typical, 50.)
    except (ValueError, struct.error):
        row_below = 50.
    region = np.frombuffer(buf[o:o + r * c * size], dtype=np.uint8)
    if size > 1 and it['dtype'] != 'f32':
        swapped = S.read(buf, o, r, c, it['dtype'], 'little' if it['endian'] == 'big' else 'big')
        endian_ratio = (v0 + h0) / (_jump(swapped, 0) + _jump(swapped, 1) + 1e-3)
        cells = region.reshape(-1, size)
        msb = cells[:, 0] if it['endian'] == 'big' else cells[:, -1]
        msb_const = float(len(np.unique(msb)) == 1)
    else:
        endian_ratio, msb_const = 1., 0.
    half = {'u16': 'u8', 's16': 'u8', 'u32': 'u16', 'f32': 'u16'}.get(it['dtype'])
    if half:
        k = size // S.DTYPES[half][1]
        try:
            hv = S.read(buf, o, r, c * k, half, it['endian'])
            half_ratio = (v0 + h0) / (_jump(hv, 0) + _jump(hv, 1) + 1e-3)
        except (ValueError, struct.error):
            half_ratio = 1.
    else:
        half_ratio = 1.
    counts = np.bincount(region, minlength=256) / max(region.size, 1)
    entropy = float(-(counts[counts > 0] * np.log2(counts[counts > 0])).sum()) / 8
    header = 0.
    for fmt in ('>HH', '<HH'):
        if o >= 4:
            x, y = struct.unpack_from(fmt, buf, o - 4)
            header = max(header, float({x, y} == {r, c}))
    hdr_u8 = float(o >= 2 and {buf[o - 2], buf[o - 1]} == {r, c})
    return np.array([min(stride, 20.), min(vm / (v0 + 1e-3), 20.), min(vp / (v0 + 1e-3), 20.),
                     b_prev, b_next, row_above, row_below, min(endian_ratio, 20.), msb_const, min(half_ratio, 20.),
                     float(o % size == 0), float(o % 4 == 0), entropy, float(np.mean(region == 0)),
                     float(np.mean(region == 0xFF)), header, hdr_u8, float(size)], dtype=float)


CONTEXT_NAMES = ('stride_ratio', 'cols-1_vs', 'cols+1_vs', 'jump_before', 'jump_after', 'row_above', 'row_below',
                 'endian_ratio', 'msb_constant', 'half_type_ratio', 'aligned_type', 'aligned_4', 'byte_entropy',
                 'zero_bytes', 'ff_bytes', 'u16_header', 'u8_header', 'cell_size')


def window_features(w: np.ndarray) -> np.ndarray:
    """BinaryNet classic features of one byte window."""
    counts = np.bincount(w, minlength=256) / w.size
    ent = float(-(counts[counts > 0] * np.log2(counts[counts > 0])).sum()) / 8
    f = [ent, float(np.mean(w == 0)), float(np.mean(w == 0xFF)), float(np.mean((w >= 32) & (w < 127))),
         float(len(np.unique(w)) / w.size)]
    b = w.tobytes()
    for fmt, n in (('B', 1), ('>H', 2), ('<H', 2), ('>I', 4), ('<I', 4)):
        v = np.asarray(struct.unpack(fmt[0] + fmt[-1] * (len(b) // n) if n > 1 else 'B' * len(b), b[:len(b) // n * n]),
                       dtype=float)
        rng_ = float(np.ptp(v)) or 1.
        d = np.abs(np.diff(v)) / rng_
        f += [float(np.median(d)), float(np.mean(d < .02)), float(np.mean(np.diff(v) > 0))]
    return np.asarray(f)


def windows(buf: bytes, stride: int) -> tuple[np.ndarray, np.ndarray]:
    arr = np.frombuffer(buf, dtype=np.uint8)
    starts = np.arange(0, len(arr) - WINDOW + 1, stride)
    return starts, np.stack([arr[s:s + WINDOW] for s in starts]) if len(starts) else np.zeros((0, WINDOW), np.uint8)


def region_labels(buf: bytes, truth: list[dict], starts: np.ndarray) -> np.ndarray:
    lab = np.full(len(buf), REGIONS.index('fill'), dtype=np.int64)
    for t in truth:
        size = S.DTYPES[t['dtype']][1]
        end = t['offset'] + t['rows'] * t['cols'] * size
        kind = {'map': 'table', 'axis': 'axis-curve', 'curve': 'axis-curve', 'header': 'axis-curve'}.get(t['kind'], t['kind'])
        lab[t['offset']:end] = REGIONS.index(kind)
    return np.asarray([np.bincount(lab[s:s + WINDOW], minlength=len(REGIONS)).argmax() for s in starts])


# ---------------------------------------------------------------- BinaryNet

def binarynet_data(seed: int, images: int, tables01=None) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    xs, ys = [], []
    for _ in range(images):
        buf, truth = S.build_image(rng, list(tables01 or []), size=12288, synthetic_share=0. if tables01 else 1.)
        starts, w = windows(buf, 32)
        xs.append(w)
        ys.append(region_labels(buf, truth, starts))
    return np.vstack(xs), np.concatenate(ys)


def train_binarynet(seed: int, quick: bool) -> dict:
    """Both variants on synthetic images; selection on a synthetic validation split (never on real tables)."""
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.metrics import f1_score
    from ecu_studio.tools.tiny_cnn import TinyCNN
    xtr, ytr = binarynet_data(seed, 25 if quick else 70)
    xva, yva = binarynet_data(seed + 100, 8 if quick else 20)
    weights = len(ytr) / (len(REGIONS) * np.maximum(np.bincount(ytr, minlength=len(REGIONS)), 1))
    out = {'train_windows': int(len(ytr)), 'validation_windows': int(len(yva)),
           'class_counts_train': dict(zip(REGIONS, np.bincount(ytr, minlength=len(REGIONS)).tolist()))}
    tracemalloc.start()
    t0 = time.perf_counter()
    ftr = np.asarray([window_features(w) for w in xtr])
    gbm = HistGradientBoostingClassifier(max_depth=4, max_iter=200, class_weight='balanced', random_state=seed).fit(ftr, ytr)
    fit_gbm = time.perf_counter() - t0
    peak_gbm = tracemalloc.get_traced_memory()[1]
    tracemalloc.reset_peak()
    t0 = time.perf_counter()
    cnn = TinyCNN(len(REGIONS), seed=seed).fit(xtr, ytr, epochs=3 if quick else 6, seed=seed, class_weight=weights)
    fit_cnn = time.perf_counter() - t0
    peak_cnn = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    t0 = time.perf_counter()
    p_gbm = gbm.predict_proba(np.asarray([window_features(w) for w in xva]))
    ms_gbm = (time.perf_counter() - t0) * 1000 / len(xva)
    t0 = time.perf_counter()
    p_cnn = cnn.predict_proba(xva)
    ms_cnn = (time.perf_counter() - t0) * 1000 / len(xva)
    nodes = sum(len(p.nodes) for preds in gbm._predictors for p in preds)
    for name, p, fit, ms, peak, params in (('gbm_bytestats', p_gbm, fit_gbm, ms_gbm, peak_gbm, nodes),
                                           ('cnn_1d', p_cnn, fit_cnn, ms_cnn, peak_cnn, cnn.parameters)):
        pred = p.argmax(axis=1)
        out[name] = {'validation_accuracy': round(float(np.mean(pred == yva)), 4),
                     'validation_macro_f1': round(float(f1_score(yva, pred, average='macro')), 4),
                     'f1_by_region': dict(zip(REGIONS, np.round(f1_score(yva, pred, average=None, labels=range(len(REGIONS))), 4).tolist())),
                     'fit_seconds': round(fit, 2), 'ms_per_window': round(ms, 4), 'peak_python_mb': round(peak / 2 ** 20, 1),
                     'parameters' if name == 'cnn_1d' else 'tree_nodes': int(params)}
    out['selected'] = max(('gbm_bytestats', 'cnn_1d'), key=lambda n: out[n]['validation_macro_f1'])
    out['_models'] = {'gbm_bytestats': gbm, 'cnn_1d': cnn}
    return out


def table_probability(model_name, model, buf: bytes):
    """Per-byte probability of 'table' region (mean over the windows covering the byte, stride 16)."""
    starts, w = windows(buf, 16)
    if not len(starts):
        return np.zeros(len(buf))
    p = model.predict_proba(np.asarray([window_features(x) for x in w]) if model_name == 'gbm_bytestats' else w)[:, 0]
    acc, cnt = np.zeros(len(buf)), np.zeros(len(buf))
    for s, q in zip(starts, p):
        acc[s:s + WINDOW] += q
        cnt[s:s + WINDOW] += 1
    return acc / np.maximum(cnt, 1)


# ---------------------------------------------------------------- examples

class Fixed:
    """Scores of the models that are not fitted here."""
    def __init__(self):
        from ecu_studio.recognition.calibration_ranker import installed_ranker
        from ecu_studio.recognition.structure_rejector import installed_rejector
        self.v113, self.v110 = installed_ranker(), installed_rejector()
        # Shipped thresholds, as in ml_pipeline; no-AI: the rule's own validity flag.
        self.thresholds = [1e-9, self.v113.threshold if self.v113 else .5, self.v110.threshold if self.v110 else .5]

    def scores(self, a) -> list[float]:
        from ecu_studio.core.precision import surface_evidence
        ev = surface_evidence(a)
        return [ev['score'] if ev['valid'] else 0., self.v113.assess(a)['score'] if self.v113 else 0.,
                self.v110.assess(a)['score'] if self.v110 else 0.]


def _row(a, buf, it, group, table, fold, y, kind, fixed, tprob):
    from ecu_studio.recognition.structure_rejector import structural_features
    from ecu_studio.tools.ml_pipeline import fingerprint
    try:
        st = structural_features(a)
    except ValueError:
        return None
    ctx = context_features(buf, it, a) if buf is not None else np.zeros(len(CONTEXT_NAMES))
    if tprob is not None:
        size = S.DTYPES[it['dtype']][1]
        seg = tprob[max(it['offset'], 0):it['offset'] + it['rows'] * it['cols'] * size]
        binp = float(seg.mean()) if seg.size else 0.
    else:
        binp = 0.
    return {'group': group, 'table': table, 'fold': fold, 'y': y, 'kind': kind, 'struct': st, 'ctx': ctx,
            'fp': fingerprint(a), 'bin': binp, 'fixed': fixed.scores(a) if fixed else [], 'shape': a.shape}


def image_examples(tables, rng, variants, fixed, binarynet=None, synthetic_positives=0, size=4096) -> list[dict]:
    """Readings inside generated images. Real tables: true reading + all alternatives (group = table x variant).
    ``synthetic_positives`` > 0 adds that many synthetic tables per image as training material (group 'syn:...')."""
    out = []
    for t in tables:
        for v in range(variants):
            buf, truth = S.build_image(rng, [t['norm']], size=size, synthetic_share=0.)
            tprob = table_probability(*binarynet, buf) if binarynet else None
            maps = [u for u in truth if u['kind'] == 'map']
            real = [u for u in maps if u.get('source') == 'real']
            syn = [u for u in maps if u.get('source') != 'real'][:synthetic_positives]
            for u in real + syn:
                is_real = u.get('source') == 'real'
                group = f'{t["id"]}:{v}' if is_real else f'syn:{t["id"]}:{v}:{u["offset"]}'
                tab, fold = (t['id'], t['fold']) if is_real else ('synthetic', 'synthetic')
                it = S.interpretation(u)
                r = _row(S.read(buf, **it), buf, it, group, tab, fold, 1, 'true', fixed, tprob)
                if r:
                    out.append(r)
                for kind, alt in S.alternatives(buf, u, truth, rng):
                    r = _row(S.read(buf, **alt), buf, alt, group, tab, fold, 0, kind, fixed, tprob)
                    if r:
                        out.append(r)
    return out


def encoding_examples(tables, seed, fixed) -> list[dict]:
    """The 1.21 protocol (ml_pipeline.examples): encodings + easy/hard corruptions, no byte context."""
    from ecu_studio.tools.ml_pipeline import examples
    rows = examples([{'id': t['id'], 'values': t['values']} for t in tables], seed)
    fold = {t['id']: t['fold'] for t in tables}
    out, n = [], 0
    for r in rows:
        n += r['y'] == 1                    # examples() lists each encoding's positive before its negatives
        x = _row(r['values'], None, None, f'{r["table"]}:{n}', r['table'], fold[r['table']], r['y'],
                 'true' if r['y'] else r['kind'], fixed, None)
        if x:
            x['neg'] = r.get('neg')
            out.append(x)
    return out


# ---------------------------------------------------------------- candidates

FEATURE_SETS = {'struct': ('struct',), 'struct+fp': ('struct', 'fp'), 'fp': ('fp',), 'struct+ctx': ('struct', 'ctx'),
                'struct+ctx+bin': ('struct', 'ctx', 'bin'), 'all': ('struct', 'ctx', 'fp', 'bin')}


def matrix(rows, fs) -> np.ndarray:
    parts = []
    for key in FEATURE_SETS[fs]:
        parts.append(np.asarray([np.atleast_1d(r[key]) for r in rows], dtype=float))
    return np.hstack(parts)


def fitted(seed):
    from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    gbm = lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=150, learning_rate=.1, class_weight='balanced', random_state=seed)
    et = lambda: ExtraTreesClassifier(n_estimators=32, max_depth=6, min_samples_leaf=3, class_weight='balanced', n_jobs=1, random_state=seed)
    mlp = lambda: make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16,), alpha=1e-3, max_iter=400, early_stopping=True, n_iter_no_change=15, random_state=seed))
    return {  # name: (factory, feature set)
        'logreg': (lambda: make_pipeline(StandardScaler(), LogisticRegression(class_weight='balanced', max_iter=3000)), 'struct'),
        'extratrees_32x6': (et, 'struct'), 'gbm': (gbm, 'struct'), 'mlp_16': (mlp, 'struct'),
        'hybrid_gbm': (gbm, 'struct+fp'), 'similarity_knn5': (lambda: KNeighborsClassifier(n_neighbors=5), 'fp'),
        'mapnet_gbm': (gbm, 'struct+ctx'), 'mapnet_et': (et, 'struct+ctx'), 'mapnet_mlp': (mlp, 'struct+ctx'),
        'mapnet_bin_gbm': (gbm, 'struct+ctx+bin'), 'mapnet_all_gbm': (gbm, 'all'),
    }


FIXED = {'no_ai_surface_evidence': 0, 'shipped_ranker_v113': 1, 'shipped_synthetic_v110': 2}
FUSIONS = ('fusion_weighted_v113_mapnet', 'fusion_stacked', 'fusion_v113_hybrid')


def _fit_predict(factory, fs, train, test, weights=None):
    model = factory()
    x, y = matrix(train, fs), np.asarray([r['y'] for r in train])
    model.fit(x, y)
    return model, model.predict_proba(matrix(test, fs))[:, 1]


def _model_size(model) -> int:
    if hasattr(model, 'estimators_'):
        return int(sum(e.tree_.node_count for e in model.estimators_))
    if hasattr(model, '_predictors'):
        return int(sum(len(p.nodes) for preds in model._predictors for p in preds))
    steps = getattr(model, 'steps', None)
    last = steps[-1][1] if steps else model
    if hasattr(last, 'coefs_'):
        return int(sum(c.size for c in last.coefs_) + sum(b.size for b in last.intercepts_))
    if hasattr(last, 'coef_'):
        return int(last.coef_.size + last.intercept_.size)
    if hasattr(last, '_fit_X'):
        return int(last._fit_X.size)
    return 0


def pick_threshold(scores, y) -> float:
    from ecu_studio.tools.ml_pipeline import pick_threshold as pt
    return pt(scores, y)


def run_fold(train, test, seed, fixed_thresholds, inner=True) -> dict:
    """Scores, thresholds and sizes of every candidate for one outer fold."""
    out = {}
    real_train = [r for r in train if r['fold'] != 'synthetic']
    families = sorted({r['fold'] for r in real_train})
    cands = fitted(seed)
    oof = {name: np.zeros(len(real_train)) for name in cands}
    if inner and len(families) > 1:            # inner grouped CV (families in at most 3 buckets): thresholds, fusion
        for bucket in (families[k::3] for k in range(min(3, len(families)))):
            tr = [r for r in train if r['fold'] not in bucket]
            idx = [i for i, r in enumerate(real_train) if r['fold'] in bucket]
            va = [real_train[i] for i in idx]
            for name, (factory, fs) in cands.items():
                _, s = _fit_predict(factory, fs, tr, va)
                oof[name][idx] = s
    y_oof = np.asarray([r['y'] for r in real_train])
    for name, k in FIXED.items():
        s_test = np.asarray([r['fixed'][k] for r in test])
        s_oof = np.asarray([r['fixed'][k] for r in real_train])
        out[name] = {'scores': s_test, 'threshold': fixed_thresholds[k], 'oof': s_oof}
    for name, (factory, fs) in cands.items():
        t0 = time.perf_counter()
        model, s = _fit_predict(factory, fs, train, test)
        fit_s = time.perf_counter() - t0
        t0 = time.perf_counter()
        model.predict_proba(matrix(test[:200], fs))
        ms = (time.perf_counter() - t0) * 1000 / max(min(len(test), 200), 1)
        out[name] = {'scores': s, 'threshold': pick_threshold(oof[name], y_oof), 'oof': oof[name],
                     'fit_seconds': fit_s, 'ms_per_example': ms, 'size': _model_size(model), 'features': fs,
                     '_model': model}
    # Fusion: weights and stacking learned on the inner out-of-fold scores only.
    from sklearn.linear_model import LogisticRegression
    v113_oof, v113_test = out['shipped_ranker_v113']['oof'], out['shipped_ranker_v113']['scores']
    best = (-1, .5, .5)
    for w in np.linspace(0, 1, 11):
        s = w * v113_oof + (1 - w) * oof['mapnet_bin_gbm']
        th = pick_threshold(s, y_oof)
        from ecu_studio.tools.ml_pipeline import confusion
        f1 = confusion(s, y_oof, th)['f1']
        if f1 > best[0]:
            best = (f1, float(w), th)
    out['fusion_weighted_v113_mapnet'] = {'scores': best[1] * v113_test + (1 - best[1]) * out['mapnet_bin_gbm']['scores'],
                                          'threshold': best[2], 'weight_v113': best[1]}
    for name, parts in (('fusion_stacked', ('shipped_ranker_v113', 'no_ai_surface_evidence', 'hybrid_gbm', 'mapnet_bin_gbm')),
                        ('fusion_v113_hybrid', ('shipped_ranker_v113', 'hybrid_gbm'))):
        xo = np.column_stack([out[p]['oof'] for p in parts])
        xt = np.column_stack([out[p]['scores'] for p in parts])
        lr = LogisticRegression(max_iter=2000, class_weight='balanced').fit(xo, y_oof)
        s_oof = lr.predict_proba(xo)[:, 1]
        out[name] = {'scores': lr.predict_proba(xt)[:, 1], 'threshold': pick_threshold(s_oof, y_oof),
                     'coef': dict(zip(parts, np.round(lr.coef_[0], 3).tolist()))}
    return out


# ---------------------------------------------------------------- metrics

def evaluate(test_rows, scores, threshold, draws=500, seed=0, subset=None) -> dict:
    from ecu_studio.tools.ml_pipeline import confusion, ranking
    idx = [i for i, r in enumerate(test_rows) if subset is None or r['table'] in subset]
    if not idx:
        return {}
    rows = [test_rows[i] for i in idx]
    s = np.asarray(scores)[idx]
    th = np.asarray(threshold)[idx] if np.ndim(threshold) else np.full(len(idx), threshold)
    y = np.asarray([r['y'] for r in rows])
    pred = s >= th
    res = {**confusion(pred.astype(float), y, .5), **ranking(s, y)}
    kinds = sorted({r['kind'] for r in rows if r['y'] == 0})
    res['false_alarm_rate_by_kind'] = {k: round(float(np.mean(pred[[i for i, r in enumerate(rows) if r['kind'] == k]])), 3) for k in kinds}
    lost = {r['table'] for r, p in zip(rows, pred) if r['y'] == 1 and not p}
    res['tables'] = len({r['table'] for r in rows})
    res['tables_with_a_missed_true_reading'] = len(lost)
    # Exact reading (address, geometry, type, byte order): is the true reading the best-scored one of its group?
    groups = collections.defaultdict(list)
    for r, sc in zip(rows, s):
        groups[r['group']].append((sc, r['y'], r['kind']))
    wins, winners = [], collections.Counter()
    for g in groups.values():
        if not any(y for _, y, _ in g):
            continue
        top = max(g, key=lambda z: (z[0], z[1] == 0))          # ties count against the true reading
        wins.append(top[1] == 1)
        if top[1] == 0:
            winners[top[2]] += 1
    res['exact_top1'] = round(float(np.mean(wins)), 4) if wins else None
    res['wrong_reading_ranked_first'] = dict(winners.most_common())
    # Bootstrap over base tables.
    rng = np.random.default_rng(seed)
    tables = sorted({r['table'] for r in rows})
    by_t = {t: [i for i, r in enumerate(rows) if r['table'] == t] for t in tables}
    f1s, aps = [], []
    for _ in range(draws):
        pick = np.concatenate([by_t[t] for t in rng.choice(tables, len(tables))])
        f1s.append(confusion(pred[pick].astype(float), y[pick], .5)['f1'])
        ap = ranking(s[pick], y[pick])['pr_auc']
        if ap is not None:
            aps.append(ap)
    q = lambda v: [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] if v else None
    res['f1_95'], res['pr_auc_95'] = q(f1s), q(aps)
    return res


# ---------------------------------------------------------------- full detection (real scanner)

SCANNED_DTYPES = ('u8', 'u16', 'u16', 's16')      # what the scan considers without the u32 option


class LabAdvisor:
    """A fitted MapNet (optionally fused with v113) as the scan's preset advisor - lab only, never installed."""

    def __init__(self, model, fs, binarynet, v113=None, weight=0.):
        self.model, self.fs, self.binarynet, self.v113, self.weight = model, fs, binarynet, v113, weight
        self.threshold = .5
        self._cache = (None, None)

    def assess(self, a):
        return self.v113.assess(a) if self.v113 is not None else {'score': .5}

    def assess_candidate(self, image, m, a):
        if (m.dtype not in S.DTYPES or m.storage_order != 'row-major' or m.major_stride_bits or m.minor_stride_bits
                or m.equation):
            return self.assess(a)
        if self._cache[0] is not image:
            buf = bytes(image.original)
            self._cache = (image, (buf, table_probability(*self.binarynet, buf) if self.binarynet else None))
        buf, tprob = self._cache[1]
        it = {'offset': m.offset, 'rows': m.rows, 'cols': m.cols, 'dtype': m.dtype, 'endian': m.endian}
        row = _row(np.asarray(a, dtype=float), buf, it, '', '', '', 0, '', None, tprob)
        if row is None:
            return self.assess(a)
        score = float(self.model.predict_proba(matrix([row], self.fs))[0, 1])
        if self.v113 is not None:
            score = self.weight * self.v113.assess(a)['score'] + (1 - self.weight) * score
        return {'score': score}


def scan_image(buf: bytes, truth: list, config: str, advisor=None) -> dict:
    from unittest import mock
    from ecu_studio.core import precision
    from ecu_studio.core.model import BinaryImage, MapDefinition
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    from ecu_studio.recognition import calibration_ranker
    from ecu_studio.tools.structure_benchmark import score
    patches = []
    if config in ('without_v110', 'without_ai', 'mapnet_instead_of_v113', 'fusion_v113_mapnet'):
        patches.append(mock.patch.object(precision, '_structure_advisor', lambda: None))
    if config in ('without_v113', 'without_ai'):
        patches.append(mock.patch.object(calibration_ranker, 'installed_ranker', lambda: None))
    if advisor is not None:
        patches.append(mock.patch.object(calibration_ranker, 'installed_ranker', lambda: advisor))
    for p in patches:
        p.start()
    try:
        t0 = time.perf_counter()
        found = scan_calibration_candidates(BinaryImage(buf), use_definitions=False)
        seconds = time.perf_counter() - t0
    finally:
        for p in patches:
            p.stop()
    ref = [MapDefinition(name='t', offset=u['offset'], rows=u['rows'], cols=u['cols'], dtype=u['dtype'], endian=u['endian'])
           for u in truth if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3]
    areas = [m for m in found if min(m.rows, m.cols) > 1]
    sc = score(areas, ref)
    real = [u for u in truth if u.get('source') == 'real']
    real_exact = sum(any(m.offset == u['offset'] and {m.rows, m.cols} == {u['rows'], u['cols']}
                         and m.width == S.DTYPES[u['dtype']][1] for m in areas) for u in real)
    return {'reference': len(ref), 'candidates': len(areas), 'matched': round(sc['precision'] * len(areas)),
            'found_reference': round(sc['recall'] * len(ref)), 'exact': sc['exact_layouts'],
            'real_tables': len(real), 'real_exact': real_exact, 'seconds': seconds}


DETECTION_CONFIGS = ('shipped', 'without_v110', 'without_v113', 'without_ai', 'mapnet_instead_of_v113', 'fusion_v113_mapnet')


def detection_eval(test_tables, rng, fold_result, binarynet, v113, images_per_table=2) -> dict:
    model = fold_result['mapnet_bin_gbm']['_model']
    weight = fold_result['fusion_weighted_v113_mapnet']['weight_v113']
    advisors = {'mapnet_instead_of_v113': LabAdvisor(model, 'struct+ctx+bin', binarynet),
                'fusion_v113_mapnet': LabAdvisor(model, 'struct+ctx+bin', binarynet, v113, weight)}
    totals = {c: collections.Counter() for c in DETECTION_CONFIGS}
    for t in test_tables:
        for _ in range(images_per_table):
            buf, truth = S.build_image(rng, [t['norm']], size=8192, synthetic_share=0., dtypes=SCANNED_DTYPES)
            for c in DETECTION_CONFIGS:
                totals[c].update(scan_image(buf, truth, c, advisors.get(c)))
    return {c: dict(v) for c, v in totals.items()}


def detection_summary(totals: dict) -> dict:
    out = {}
    for c, v in totals.items():
        cand, ref = max(v.get('candidates', 0), 1), max(v.get('reference', 0), 1)
        out[c] = {'reference_tables': v.get('reference', 0), 'candidates': v.get('candidates', 0),
                  'exact': v.get('exact', 0), 'false_candidates': v.get('candidates', 0) - v.get('matched', 0),
                  'lost_tables': v.get('reference', 0) - v.get('found_reference', 0),
                  'precision': round(v.get('matched', 0) / cand, 3), 'recall': round(v.get('found_reference', 0) / ref, 3),
                  'exact_share': round(v.get('exact', 0) / ref, 3),
                  'real_open_tables_exact': str(v.get('real_exact', 0)) + '/' + str(v.get('real_tables', 0)),
                  'seconds_per_image': round(v.get('seconds', 0) / max(v.get('real_tables', 1), 1), 3)}
    return out


# ---------------------------------------------------------------- run

def run(corpus_path: Path, old_corpus: Path, seed: int, quick: bool, detect: bool = True) -> dict:
    import sklearn
    from ecu_studio.tools.open_corpus import load
    t_start = time.perf_counter()
    corpus = load(corpus_path)
    tables = real_maps(corpus)
    seen = v113_exposure(tables, old_corpus)
    folds = sorted({t['fold'] for t in tables})
    fixed = Fixed()
    print(f'[{time.strftime("%H:%M:%S")}] BinaryNet', flush=True)
    bn = train_binarynet(seed, quick)
    print(f'[{time.strftime("%H:%M:%S")}] examples', flush=True)
    binarynet = (bn['selected'], bn['_models'][bn['selected']])
    rng = np.random.default_rng(seed)
    variants = 2 if quick else 4
    img = {t['id']: image_examples([t], rng, variants, fixed, binarynet) for t in tables}
    syn_rng = np.random.default_rng(seed + 7)
    enc = {}
    for t in tables:
        enc[t['id']] = encoding_examples([t], seed + int(t['id'][:6], 16) % 1000, fixed)
    protocols = {}
    detection = collections.defaultdict(collections.Counter)
    for proto in ('image', 'encoding'):
        all_scores = collections.defaultdict(list)
        all_thr = collections.defaultdict(list)
        test_rows, per_fold, extra = [], {}, collections.defaultdict(list)
        for fold in folds:
            test = [r for t in tables if t['fold'] == fold for r in (img if proto == 'image' else enc)[t['id']]]
            train = [r for t in tables if t['fold'] != fold for r in (img if proto == 'image' else enc)[t['id']]]
            if proto == 'image':                     # synthetic tables: training material only
                train_tables = [t for t in tables if t['fold'] != fold]
                train += [r for r in image_examples(train_tables, syn_rng, 1, fixed, binarynet, synthetic_positives=3)
                          if r['fold'] == 'synthetic']
            print(f'[{time.strftime("%H:%M:%S")}] {proto} fold {fold}: train {len(train)} test {len(test)}', flush=True)
            res = run_fold(train, test, seed, fixed.thresholds, inner=True)
            if proto == 'image' and detect:
                for c, v in detection_eval([t for t in tables if t['fold'] == fold], np.random.default_rng(seed + 99),
                                           res, binarynet, fixed.v113, 1 if quick else 2).items():
                    detection[c].update(v)
            test_rows += test
            per_fold[fold] = {'test_tables': len({r['table'] for r in test}), 'train_examples': len(train),
                              'test_examples': len(test)}
            for name, r in res.items():
                all_scores[name] += list(r['scores'])
                all_thr[name] += [r['threshold']] * len(test)
                per_fold[fold].setdefault('f1', {})[name] = evaluate(test, r['scores'], r['threshold'], draws=0)['f1']
                r.pop('_model', None)
                for key in ('fit_seconds', 'ms_per_example', 'size', 'features', 'weight_v113', 'coef'):
                    if key in r:
                        extra[(name, key)].append(r[key])
        results = {}
        for name in all_scores:
            res = {'all': evaluate(test_rows, all_scores[name], all_thr[name], seed=seed),
                   'not_seen_by_v113': evaluate(test_rows, all_scores[name], all_thr[name], seed=seed,
                                                subset={t['id'] for t in tables} - seen)}
            for (n, key), vals in extra.items():
                if n == name:
                    res[key] = (vals if key in ('coef', 'features', 'weight_v113')
                                else round(float(np.mean(vals)), 4) if key != 'size' else int(np.max(vals)))
            results[name] = res
        protocols[proto] = {'per_fold': per_fold, 'results': results, 'examples': len(test_rows)}
    bn.pop('_models')
    return {'format': REPORT_FORMAT, 'seed': seed, 'quick': quick,
            'corpus': {'path': str(corpus_path), 'sha256': hashlib.sha256(Path(corpus_path).read_bytes()).hexdigest(),
                       'maps_used': len(tables), 'maps_by_fold': dict(collections.Counter(t['fold'] for t in tables)),
                       'seen_by_v113': len(seen)},
            'binarynet': bn, 'protocols': protocols, 'full_detection': detection_summary(detection) if detect else None,
            'environment': {'python': sys.version.split()[0], 'numpy': np.__version__, 'sklearn': sklearn.__version__,
                            'platform': platform.platform(), 'gpu': 'not used'},
            'wall_seconds': round(time.perf_counter() - t_start, 1),
            'promotion': 'none: the lab never writes into recognition/data'}


def markdown(reports: list[dict]) -> str:
    first = reports[0]
    seeds = ', '.join(str(r['seed']) for r in reports)
    lines = [f'# Hybrid-Labor – Vergleich (Seeds {seeds})', '',
             f'Korpus `{first["corpus"]["sha256"][:12]}…`: {first["corpus"]["maps_used"]} unabhängige Kennfelder, '
             f'Faltungen {first["corpus"]["maps_by_fold"]}; davon {first["corpus"]["seen_by_v113"]} vom Ranker v113 '
             'im Training/Validierung gesehen.', '']
    bn = first['binarynet']
    lines += ['## BinaryNet (synthetische Validierung)', '', '| Variante | Genauigkeit | Makro-F1 | F1 je Bereich | Größe | Training s | ms/Fenster |',
              '|---|---:|---:|---|---:|---:|---:|']
    for n in ('gbm_bytestats', 'cnn_1d'):
        b = bn[n]
        lines.append(f'| {n} | {b["validation_accuracy"]} | {b["validation_macro_f1"]} | {b["f1_by_region"]} | '
                     f'{b.get("parameters", b.get("tree_nodes"))} | {b["fit_seconds"]} | {b["ms_per_window"]} |')
    det = first.get('full_detection')
    if det:
        lines += ['', '## Vollständige Erkennung (echter Scanner, erzeugte Abbilder mit je einer offenen Testtabelle)', '',
                  '| Konfiguration | Referenz | Kandidaten | exakt | falsche Kandidaten | verlorene Tabellen | Präzision | '
                  'Trefferquote | offene Testtabellen exakt | s/Abbild |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        for c, v in det.items():
            lines.append(f'| {c} | {v["reference_tables"]} | {v["candidates"]} | {v["exact"]} | {v["false_candidates"]} | '
                         f'{v["lost_tables"]} | {v["precision"]} | {v["recall"]} | {v["real_open_tables_exact"]} | '
                         f'{v["seconds_per_image"]} |')
    for proto in ('image', 'encoding'):
        lines += ['', f'## Protokoll `{proto}`', '',
                  '| Kandidat | F1 | Präzision | Trefferquote | PR-AUC | exakt Top-1 | F1 95 % (Seed 1) | F1 ohne v113-Tabellen | '
                  'Tabellen mit verlorener Lesart | Größe | ms/Bsp. |', '|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|']
        names = list(first['protocols'][proto]['results'])
        for name in names:
            rs = [r['protocols'][proto]['results'][name] for r in reports]
            m = lambda f: round(float(np.mean([f(r) for r in rs])), 3)
            lines.append(f'| {name} | {m(lambda r: r["all"]["f1"])} | {m(lambda r: r["all"]["precision"])} | '
                         f'{m(lambda r: r["all"]["recall"])} | {m(lambda r: r["all"]["pr_auc"] or 0)} | '
                         f'{m(lambda r: r["all"]["exact_top1"] or 0)} | {rs[0]["all"]["f1_95"]} | '
                         f'{m(lambda r: r["not_seen_by_v113"].get("f1", 0))} | '
                         f'{m(lambda r: r["all"]["tables_with_a_missed_true_reading"])}/{rs[0]["all"]["tables"]} | '
                         f'{rs[0].get("size", "–")} | {rs[0].get("ms_per_example", "–")} |')
        lines += ['', 'F1 je ausgelassener Familie (Seed 1):', '']
        pf = first['protocols'][proto]['per_fold']
        lines += ['| Kandidat | ' + ' | '.join(f'{f} ({pf[f]["test_tables"]})' for f in pf) + ' |',
                  '|---|' + '---:|' * len(pf)]
        for name in names:
            lines.append(f'| {name} | ' + ' | '.join(str(pf[f]['f1'].get(name)) for f in pf) + ' |')
    return '\n'.join(lines) + '\n'


def main(argv=None):
    warnings.filterwarnings('ignore', message='.*converge.*')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--corpus', type=Path, required=True)
    ap.add_argument('--old-corpus', type=Path,
                    default=Path(__file__).resolve().parents[1] / 'recognition/data/training/calibration_corpus.json')
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--seeds', type=int, nargs='+', default=[1])
    ap.add_argument('--quick', action='store_true')
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    reports = [run(a.corpus, a.old_corpus, s, a.quick) for s in a.seeds]
    (a.out / 'report.json').write_text(json.dumps(reports, indent=1, ensure_ascii=False, default=float), encoding='utf-8')
    (a.out / 'report.md').write_text(markdown(reports), encoding='utf-8')
    print(markdown(reports))


if __name__ == '__main__':
    main()
