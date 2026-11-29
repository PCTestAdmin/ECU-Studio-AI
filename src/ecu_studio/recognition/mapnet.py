"""MapNet: is this reading of the bytes (start, rows x cols, cell type, byte order) the right one? (1.22, experimental)

Experimental and **off by default**. It is only used when ``ECU_STUDIO_EXPERIMENTAL_MAPNET`` names a model file; no
model ships. A MapNet score changes the geometry of a candidate that has no own evidence (no count header, no code
reference, no definition) - never its name, never its verification state, never the write check.

Model format: plain JSON gradient-boosted trees (``ecu-studio-mapnet/1``), checked on load (size, shapes, finite
values, tree edges pointing forward). No pickle, no code in the file. Inference is NumPy only.

Deep scan (``ECU_STUDIO_EXPERIMENTAL_MAPNET_DEEP=1`` in addition): ``propose`` adds new candidates next to axis
pairs no 2D candidate explains (bounded by that evidence; no blanket search).

Reading search (``search``), two stages per candidate:
  1. cheap: decode the surrounding cells once; for columns c-1, c, c+1 score every start (cell steps, within a
     few rows) and row count by row continuity inside against the jump at the borders (cumulative sums, vectorised);
     the candidate is "certain" and left alone when its own reading is already the cheap best;
  2. model: MapNet scores the cheap top readings, the original, the other byte order and the other cell width;
     the candidate is replaced only by a reading at least ``MARGIN`` better and at least ``MIN_SCORE``, without
     overlapping another kept candidate. Margin and minimum were fixed before any measurement.
"""
from __future__ import annotations
import json
import os
from pathlib import Path
import numpy as np

FORMAT = 'ecu-studio-mapnet/1'
ENV = 'ECU_STUDIO_EXPERIMENTAL_MAPNET'
MAX_BYTES = 4 * 1024 * 1024
MARGIN = .10
MIN_SCORE = .50
SEARCH_LAYOUTS = ('', 'candidate:row-pitch')
TOP_K = 12
MIN_OVERLAP = .5
CELL = {'u8': ('u1', 1), 's8': ('i1', 1), 'u16': ('u2', 2), 's16': ('i2', 2), 'u32': ('u4', 4), 's32': ('i4', 4),
        'f32': ('f4', 4)}
OTHER_WIDTH = {'u8': 'u16', 's8': 's16', 'u16': 'u8', 's16': 's8'}


# ---------------------------------------------------------------- decoding

def decode(buf: bytes, offset: int, count: int, dtype: str, endian: str) -> np.ndarray:
    code, size = CELL[dtype]
    if offset < 0 or count < 1 or offset + count * size > len(buf):
        raise ValueError('outside the image')
    a = np.frombuffer(buf, dtype=('>' if endian == 'big' else '<') + code, count=count, offset=offset)
    a = a.astype(np.float64)
    if not np.isfinite(a).all():
        raise ValueError('non-finite cells')
    return a


def reading(buf, it) -> np.ndarray:
    return decode(buf, it['offset'], it['rows'] * it['cols'], it['dtype'], it['endian']).reshape(it['rows'], it['cols'])


# ---------------------------------------------------------------- features

def _spread(a) -> float:
    lo, hi = np.percentile(a, [5, 95])
    return float(hi - lo) or 1.


def _vjump(a2: np.ndarray, spread: float) -> float:
    return float(np.median(np.abs(np.diff(a2, axis=0)))) / spread if a2.shape[0] > 1 else 1.


def _hjump(a2: np.ndarray, spread: float) -> float:
    return float(np.median(np.abs(np.diff(a2, axis=1)))) / spread if a2.shape[1] > 1 else 1.


def _restride(flat: np.ndarray, cols: int) -> np.ndarray | None:
    rows = flat.size // cols
    return flat[:rows * cols].reshape(rows, cols) if cols >= 2 and rows >= 2 else None


CONTEXT_NAMES = ('stride_ratio', 'cols-1_vs', 'cols+1_vs', 'swap_vs', 'jump_before', 'jump_after', 'row_above',
                 'row_below', 'endian_ratio', 'msb_constant', 'half_type_ratio', 'double_type_ratio', 'wrap_share',
                 'row_break', 'col_break', 'aligned_type', 'aligned_4', 'byte_entropy', 'zero_bytes', 'ff_bytes',
                 'u16_header', 'u8_header', 'cell_size')


def context_features(buf: bytes, it: dict, a: np.ndarray) -> np.ndarray:
    """What the bytes around and under a reading say about it (scale free, bounded). Version 2."""
    size = CELL[it['dtype']][1]
    o, r, c = it['offset'], it['rows'], it['cols']
    flat = a.ravel()
    spread = _spread(flat)
    v0, h0 = _vjump(a, spread), _hjump(a, spread)
    typical = max(v0, h0, 1e-3)
    alt = {k: _restride(flat, k) for k in (c - 1, c + 1, r)}
    vm = _vjump(alt[c - 1], spread) if alt[c - 1] is not None else 1.
    vp = _vjump(alt[c + 1], spread) if alt[c + 1] is not None else 1.
    vs = _vjump(alt[r], spread) if alt[r] is not None and r != c else v0
    end = o + r * c * size
    try:
        around = decode(buf, o - c * size, c, it['dtype'], it['endian'])
        row_above = min(float(np.median(np.abs(around - a[0]))) / spread / typical, 50.)
        jump_before = min(abs(around[-1] - a[0, 0]) / spread / typical, 50.)
    except ValueError:
        row_above = jump_before = 50.
    try:
        after = decode(buf, end, c, it['dtype'], it['endian'])
        row_below = min(float(np.median(np.abs(after - a[-1]))) / spread / typical, 50.)
        jump_after = min(abs(after[0] - a[-1, -1]) / spread / typical, 50.)
    except ValueError:
        row_below = jump_after = 50.
    region = np.frombuffer(buf, dtype=np.uint8, count=end - o, offset=o)
    if size > 1 and it['dtype'] != 'f32':
        other = 'little' if it['endian'] == 'big' else 'big'
        sw = decode(buf, o, r * c, it['dtype'], other).reshape(r, c)
        s2 = _spread(sw)
        endian_ratio = (v0 + h0) / (_vjump(sw, s2) + _hjump(sw, s2) + 1e-3)
        cells = region.reshape(-1, size)
        msb = cells[:, 0] if it['endian'] == 'big' else cells[:, -1]
        msb_const = float(np.unique(msb).size == 1)
    else:
        endian_ratio, msb_const = 1., 0.

    def ratio(dtype, cols):
        if dtype is None or cols < 2:
            return 1.
        try:
            n = (r * c * size) // CELL[dtype][1]
            b = _restride(decode(buf, o, n, dtype, it['endian']), cols)
        except ValueError:
            return 1.
        if b is None:
            return 1.
        sb = _spread(b)
        return (v0 + h0) / (_vjump(b, sb) + _hjump(b, sb) + 1e-3)
    half = {'u16': 'u8', 's16': 'u8', 'u32': 'u16', 's32': 'u16', 'f32': 'u16'}.get(it['dtype'])
    double = {'u8': 'u16', 's8': 'u16', 'u16': 'u32', 's16': 'u32'}.get(it['dtype'])
    half_ratio = ratio(half, c * 2)
    double_ratio = ratio(double, c // 2) if c % 2 == 0 else 1.
    full = float(256 ** size) if it['dtype'] != 'f32' else 1e9
    wrap = float(np.mean(np.abs(np.diff(flat)) > full / 2)) if flat.size > 1 else 0.
    rows_d = np.abs(np.diff(a, axis=0)).mean(axis=1) if r > 1 else np.zeros(1)
    cols_d = np.abs(np.diff(a, axis=1)).mean(axis=0) if c > 1 else np.zeros(1)
    row_break = min(float(rows_d.max() / (np.median(rows_d) + spread * 1e-3)), 50.)
    col_break = min(float(cols_d.max() / (np.median(cols_d) + spread * 1e-3)), 50.)
    counts = np.bincount(region, minlength=256) / max(region.size, 1)
    entropy = float(-(counts[counts > 0] * np.log2(counts[counts > 0])).sum()) / 8
    header = 0.
    if o >= 4:
        for fmt in ('>u2', '<u2'):
            x, y = np.frombuffer(buf, dtype=fmt, count=2, offset=o - 4)
            header = max(header, float({int(x), int(y)} == {r, c}))
    hdr_u8 = float(o >= 2 and {buf[o - 2], buf[o - 1]} == {r, c})
    return np.array([min(v0 / (min(vm, vp) + 1e-3), 20.), min(vm / (v0 + 1e-3), 20.), min(vp / (v0 + 1e-3), 20.),
                     min(vs / (v0 + 1e-3), 20.), jump_before, jump_after, row_above, row_below,
                     min(endian_ratio, 20.), msb_const, min(half_ratio, 20.), min(double_ratio, 20.), wrap,
                     row_break, col_break, float(o % size == 0), float(o % 4 == 0), entropy,
                     float(np.mean(region == 0)), float(np.mean(region == 0xFF)), header, hdr_u8, float(size)])


def features(buf: bytes, it: dict, a: np.ndarray | None = None) -> np.ndarray:
    from ecu_studio.recognition.structure_rejector import structural_features
    a = reading(buf, it) if a is None else a
    return np.concatenate([structural_features(a), context_features(buf, it, a)])


# ---------------------------------------------------------------- model

class MapNet:
    """Gradient-boosted trees in plain arrays; prediction = sigmoid(baseline + sum of leaf values)."""

    def __init__(self, doc: dict):
        self.doc = doc
        self.baseline = float(doc['baseline'])
        self.n_features = int(doc['n_features'])
        self.trees = [{k: np.asarray(t[k]) for k in ('feature', 'threshold', 'left', 'right', 'leaf', 'value')}
                      for t in doc['trees']]
        self.depth = max(int(t['depth']) for t in doc['trees'])
        # all trees in one flat node table: every tree is walked at the same time (one loop over the depth)
        base = np.cumsum([0] + [len(t['feature']) for t in self.trees[:-1]])
        cat = lambda k: np.concatenate([t[k] for t in self.trees])
        self._root = base.astype(np.int64)
        self._feature = cat('feature').astype(np.int64)
        self._threshold = cat('threshold').astype(np.float64)
        self._left = np.concatenate([t['left'] + b for t, b in zip(self.trees, base)]).astype(np.int64)
        self._right = np.concatenate([t['right'] + b for t, b in zip(self.trees, base)]).astype(np.int64)
        self._leaf = cat('leaf').astype(bool)
        self._feature[self._leaf] = 0                                   # leaves are never split on
        self._value = cat('value').astype(np.float64)

    @classmethod
    def from_sklearn(cls, model, meta: dict) -> 'MapNet':
        trees = []
        for preds in model._predictors:
            n = preds[0].nodes
            trees.append({'feature': n['feature_idx'].astype(int).tolist(), 'threshold': n['num_threshold'].tolist(),
                          'left': n['left'].astype(int).tolist(), 'right': n['right'].astype(int).tolist(),
                          'leaf': n['is_leaf'].astype(int).tolist(), 'value': n['value'].tolist(),
                          'depth': int(n['depth'].max())})
        doc = {'format': FORMAT, 'baseline': float(np.ravel(model._baseline_prediction)[0]),
               'n_features': int(model.n_features_in_), 'context_names': list(CONTEXT_NAMES), 'trees': trees, **meta}
        return cls(validate(doc))

    def save(self, path) -> None:
        Path(path).write_bytes(json.dumps(self.doc, allow_nan=False, separators=(',', ':')).encode('utf-8'))

    @classmethod
    def load(cls, path) -> 'MapNet':
        path = Path(path)
        if path.stat().st_size > MAX_BYTES:
            raise ValueError('MapNet model file too large')
        return cls(validate(json.loads(path.read_text(encoding='utf-8'))))

    def predict(self, x: np.ndarray) -> np.ndarray:
        x = np.atleast_2d(np.asarray(x, dtype=np.float64))
        if x.shape[1] != self.n_features:
            raise ValueError('wrong feature count')
        node = np.broadcast_to(self._root, (len(x), len(self._root))).copy()     # samples x trees
        rows = np.arange(len(x))[:, None]
        for _ in range(self.depth + 1):
            inner = ~self._leaf[node]
            if not inner.any():
                break
            go_left = x[rows, self._feature[node]] <= self._threshold[node]
            node = np.where(inner, np.where(go_left, self._left[node], self._right[node]), node)
        raw = self.baseline + self._value[node].sum(axis=1)
        return 1. / (1. + np.exp(-np.clip(raw, -35, 35)))


def validate(doc: dict) -> dict:
    if doc.get('format') != FORMAT:
        raise ValueError('unknown MapNet format')
    n_feat = doc.get('n_features')
    if not isinstance(n_feat, int) or not 1 <= n_feat <= 256 or not np.isfinite(doc.get('baseline', np.nan)):
        raise ValueError('invalid MapNet header')
    trees = doc.get('trees')
    if not isinstance(trees, list) or not 1 <= len(trees) <= 2000:
        raise ValueError('invalid tree count')
    for t in trees:
        n = len(t['feature'])
        if not 1 <= n <= 4096 or any(len(t[k]) != n for k in ('threshold', 'left', 'right', 'leaf', 'value')):
            raise ValueError('inconsistent tree')
        if not 0 <= int(t.get('depth', -1)) <= 32:
            raise ValueError('invalid tree depth')
        for i in range(n):
            if t['leaf'][i] not in (0, 1):
                raise ValueError('invalid leaf flag')
            if t['leaf'][i] == 0:
                if not 0 <= t['feature'][i] < n_feat or not (i < t['left'][i] < n and i < t['right'][i] < n):
                    raise ValueError('invalid split')
        if not (np.isfinite(t['threshold']).all() and np.isfinite(t['value']).all()):
            raise ValueError('non-finite tree values')
    return doc


_LOADED: dict = {}
DEEP_ENV = 'ECU_STUDIO_EXPERIMENTAL_MAPNET_DEEP'


def deep_scan() -> bool:
    """Slower experimental mode: also propose new candidates next to unexplained axis pairs (``propose``)."""
    return os.environ.get(DEEP_ENV, '').strip() == '1'


def installed() -> MapNet | None:
    """The experimental model named by the environment, else None (default: MapNet is not used)."""
    path = os.environ.get(ENV, '').strip()
    if not path:
        return None
    if path not in _LOADED:
        try:
            _LOADED[path] = MapNet.load(path)
        except (OSError, ValueError, KeyError, TypeError):
            _LOADED[path] = None
    return _LOADED[path]


# ---------------------------------------------------------------- reading search

def cheap_readings(buf: bytes, it: dict, margin_rows: int | None = None, top: int = TOP_K,
                   min_overlap: float = MIN_OVERLAP):
    """Stage 1: (score, reading) for the best readings by row continuity inside against the jumps at the borders,
    and the cheap score of the original reading itself. Only readings that keep at least ``min_overlap`` of the
    original bytes are considered (a correction, not a discovery). Score: log(smaller border jump) minus the mean
    of log(mean inner row jump) and log(largest inner row jump) - the largest catches two tables read as one."""
    size = CELL[it['dtype']][1]
    o, r0, c0 = it['offset'], it['rows'], it['cols']
    k = margin_rows if margin_rows is not None else min(8, max(2, r0 // 2 + 1))
    lo_cell = max(-(o // size), -k * (c0 + 1))
    hi_cell = min((len(buf) - o) // size, (r0 + k) * (c0 + 1))
    start = o + lo_cell * size
    v = decode(buf, start, hi_cell - lo_cell, it['dtype'], it['endian'])
    spread = _spread(v) or 1.
    v = v / spread
    o_hi = o + r0 * c0 * size
    found, own = [], None
    for c in (c0 - 1, c0, c0 + 1):
        if c < 3 or v.size < 4 * c:
            continue
        a = np.abs(v[c:] - v[:-c])                                   # vertical neighbour differences
        cs = np.concatenate([[0.], np.cumsum(a)])
        rowd = (cs[c:] - cs[:-c]) / c                                # mean jump between row at j and row at j+c
        hs = np.concatenate([[0.], np.cumsum(np.abs(np.diff(v)))])
        n = rowd.size
        big_m = -(-n // c)
        # all phases at once: seq[p, t] = jump between rows t and t+1 of the grid starting at cell p
        seq = np.concatenate([rowd, np.zeros(big_m * c - n)]).reshape(big_m, c).T
        m_p = ((n - np.arange(c) + c - 1) // c)[:, None, None]       # valid jumps per phase
        if big_m < 3:
            continue
        ph = np.arange(c)[:, None, None]
        q = np.concatenate([np.zeros((c, 1)), np.cumsum(seq, axis=1)], axis=1)
        col = np.arange(big_m)
        run_max = np.maximum.accumulate(np.where(col[None, None, :] >= col[None, :, None], seq[:, None, :], -np.inf),
                                        axis=2)
        i = col[None, :, None]                                        # first row index
        rr = np.arange(3, min(big_m + 1, r0 + 2 * k + 1))[None, None, :]
        last = i + rr - 1
        ok = last <= m_p
        lc = np.minimum(last, big_m)
        inner = np.where(ok, (q[ph, lc] - q[ph, i]) / (rr - 1), np.inf)
        imax = np.where(ok, run_max[ph, i, np.maximum(lc - 1, 0)], np.inf)
        # a border outside the decoded window is unknown: judge by the other border only
        above = np.where(i >= 1, seq[ph, np.maximum(i - 1, 0)], np.inf)
        below = np.where(last < m_p, seq[ph, np.minimum(last, big_m - 1)], np.inf)
        border = np.minimum(np.minimum(above, below), 50.)
        s_cells = ph + i * c
        hrow = (hs[np.minimum(s_cells + rr * c - 1, hs.size - 1)] - hs[np.minimum(s_cells, hs.size - 1)]) / np.maximum(rr * c - 1, 1)
        with np.errstate(invalid='ignore', divide='ignore'):
            score = np.log(border + 1e-3) - .5 * np.log(inner + .5 * hrow + 1e-3) - .5 * np.log(imax + 1e-3)
        offs = start + s_cells * size
        inter = np.maximum(0, np.minimum(offs + rr * c * size, o_hi) - np.maximum(offs, o))
        known = (i >= 1) | (last < m_p)                               # at least one border inside the window
        score = np.where(ok & known & (inter >= min_overlap * (o_hi - o)) & np.isfinite(score), score, -np.inf)
        if c == c0:
            hit = (offs == o) & (rr == r0) & ok
            if hit.any():
                own = float(score[hit][0])
        for f in np.argsort(score, axis=None)[::-1][:top]:
            pp, ii, jj = np.unravel_index(f, score.shape)
            if np.isfinite(score[pp, ii, jj]):
                found.append((float(score[pp, ii, jj]), {'offset': int(offs[pp, ii, 0]), 'rows': int(rr[0, 0, jj]),
                                                         'cols': c, 'dtype': it['dtype'], 'endian': it['endian']}))
    found.sort(key=lambda z: -z[0])
    uniq, seen = [], set()
    for s, rd in found:
        key = (rd['offset'], rd['rows'], rd['cols'])
        if key not in seen and rd['offset'] + rd['rows'] * rd['cols'] * size <= len(buf):
            seen.add(key)
            uniq.append((s, rd))
    return uniq[:top], own


def variants(it: dict) -> list[dict]:
    out = []
    if CELL[it['dtype']][1] > 1:
        out.append(dict(it, endian='little' if it['endian'] == 'big' else 'big'))
    other = OTHER_WIDTH.get(it['dtype'])
    if other:
        k = CELL[it['dtype']][1] / CELL[other][1]
        cols = it['cols'] * k
        if float(cols).is_integer() and cols >= 3:
            out.append(dict(it, dtype=other, cols=int(cols)))
    return out


def search(buf: bytes, found: list, model: MapNet, stats: dict | None = None, tolerance: float = .05) -> list:
    """Stage 1 + 2 over the candidates without own evidence; returns the (possibly) corrected list.
    All readings of all uncertain candidates go through the model in one batch."""
    from ecu_studio.core.model import MapDefinition
    stats = stats if stats is not None else {}
    spans = [((m.candidate_region_start if m.candidate_region_start is not None else m.offset), m.offset + m.length)
             for m in found]
    jobs, rows = [], []                                  # (index, pool, row range)
    for idx, m in enumerate(found):
        # only pure data-pattern candidates of the scan: no code/structure/definition evidence, no linked axes
        if (m.record_layout not in SEARCH_LAYOUTS or m.source != 'heuristic' or m.verified or m.axes_x or m.axes_y
                or m.dtype not in CELL or min(m.rows, m.cols) < 3 or m.storage_order != 'row-major' or m.equation
                or m.major_stride_bits or m.minor_stride_bits):
            continue
        it = {'offset': m.offset, 'rows': m.rows, 'cols': m.cols, 'dtype': m.dtype, 'endian': m.endian}
        stats['searched'] = stats.get('searched', 0) + 1
        try:
            cheap, own = cheap_readings(buf, it)
        except ValueError:
            continue
        best_cheap = cheap[0][0] if cheap else -np.inf
        if own is not None and own >= best_cheap - tolerance:
            stats['certain'] = stats.get('certain', 0) + 1          # own reading already the cheap best
            continue
        pool, first = [], len(rows)
        cheap_of = {id(rd): sc for sc, rd in cheap}
        for rd in [it] + [rd for _, rd in cheap if rd != it] + variants(it):
            try:
                rows.append(features(buf, rd))
                pool.append(rd)
            except ValueError:
                if not pool:
                    break                                    # the original itself cannot be read: leave it
        if pool and pool[0] is it and len(pool) > 1:
            jobs.append((idx, pool, first, [cheap_of.get(id(rd)) for rd in pool], own))
        else:
            del rows[first:]
    out = list(found)
    if not jobs:
        return out
    stats['model_readings'] = stats.get('model_readings', 0) + len(rows)
    x = np.vstack(rows)
    p_all = np.concatenate([model.predict(x[i:i + 256]) for i in range(0, len(x), 256)])
    for idx, pool, first, cheap_scores, own in jobs:
        m = found[idx]
        p = p_all[first:first + len(pool)]
        best = int(np.argmax(p))
        if best == 0:
            continue
        if cheap_scores[best] is None:                       # cell type / byte order variant: no cheap vote
            if p[best] < max(MIN_SCORE, p[0] + 2 * MARGIN):
                continue
        elif p[best] < max(MIN_SCORE, p[0] + MARGIN) or (own is not None and cheap_scores[best] <= own):
            stats['cheap_disagrees'] = stats.get('cheap_disagrees', 0) + int(p[best] >= max(MIN_SCORE, p[0] + MARGIN))
            continue
        rd = pool[best]
        lo, hi = rd['offset'], rd['offset'] + rd['rows'] * rd['cols'] * CELL[rd['dtype']][1]
        if any(j != idx and lo < e and s < hi for j, (s, e) in enumerate(spans)):
            stats['blocked_by_overlap'] = stats.get('blocked_by_overlap', 0) + 1
            continue
        new = MapDefinition(**m.asdict())
        new.offset, new.rows, new.cols, new.dtype, new.endian = rd['offset'], rd['rows'], rd['cols'], rd['dtype'], rd['endian']
        new.candidate_region_start = None
        new.notes = (m.notes + f' Experimentelle MapNet-Lesart (vorher {m.rows}×{m.cols} {m.dtype} @ 0x{m.offset:X}, '
                     f'Wert {p[0]:.2f} → {p[best]:.2f}); ungeprüft.').strip()
        new.verified = False
        spans[idx] = (lo, hi)
        stats['replaced'] = stats.get('replaced', 0) + 1
        out[idx] = new
    return out


# ---------------------------------------------------------------- candidate generation (bounded by axis evidence)

AXIS_LAYOUTS = ('candidate:count-axis', 'candidate:record-axis')
GEN_MIN_SCORE = .70          # stricter than a correction: a proposal has no scan candidate behind it
GEN_DTYPES = ('u8', 'u16', 's16')


def _axis_pairs(found) -> list[tuple]:
    """Adjacent 1D axis candidates (gap <= 4 bytes) that no 2D candidate explains (none within 8 bytes)."""
    axes = sorted((m for m in found if min(m.rows, m.cols) == 1 and m.record_layout in AXIS_LAYOUTS
                   and max(m.rows, m.cols) >= 3), key=lambda m: m.offset)
    maps = [(m.offset, m.offset + m.length) for m in found if min(m.rows, m.cols) > 1]
    pairs = []
    for a, b in zip(axes, axes[1:]):
        lo, hi = a.offset, b.offset + b.length
        if 0 <= b.offset - (a.offset + a.length) <= 4 and not any(s < hi + 8 and lo - 8 < e for s, e in maps):
            pairs.append((a, b))
    return pairs


def propose(buf: bytes, found: list, model: MapNet, stats: dict | None = None, limit: int = 200) -> list:
    """New 2D candidates next to unexplained axis pairs (before or after them, either dimension order, three cell
    types); MapNet picks at most one reading per pair, only above ``GEN_MIN_SCORE`` and without overlap."""
    from ecu_studio.core.model import MapDefinition
    stats = stats if stats is not None else {}
    spans = [(m.offset, m.offset + m.length) for m in found]
    new = []
    for a, b in _axis_pairs(found)[:limit]:
        nx, ny = max(a.rows, a.cols), max(b.rows, b.cols)
        stats['axis_pairs'] = stats.get('axis_pairs', 0) + 1
        pool = []
        for dtype in GEN_DTYPES:
            size = CELL[dtype][1]
            for rows, cols in {(ny, nx), (nx, ny)}:
                n = rows * cols * size
                after = b.offset + b.length
                after += (-after) % size
                before = a.offset - n
                before -= before % size
                for off in (after, before):
                    it = {'offset': off, 'rows': rows, 'cols': cols, 'dtype': dtype, 'endian': a.endian or 'big'}
                    if off >= 0 and off + n <= len(buf) and min(rows, cols) >= 3:
                        pool.append(it)
        rows_x, keep = [], []
        for it in pool:
            try:
                rows_x.append(features(buf, it))
                keep.append(it)
            except ValueError:
                continue
        if not rows_x:
            continue
        stats['model_readings'] = stats.get('model_readings', 0) + len(rows_x)
        p = model.predict(np.vstack(rows_x))
        best = int(np.argmax(p))
        if p[best] < GEN_MIN_SCORE:
            continue
        it = keep[best]
        lo, hi = it['offset'], it['offset'] + it['rows'] * it['cols'] * CELL[it['dtype']][1]
        if any(lo < e and s < hi for s, e in spans):
            stats['blocked_by_overlap'] = stats.get('blocked_by_overlap', 0) + 1
            continue
        spans.append((lo, hi))
        m = MapDefinition(name=f'Kandidat @ 0x{lo:08X}', offset=lo, rows=it['rows'], cols=it['cols'],
                          dtype=it['dtype'], endian=it['endian'], source='heuristic', confidence=.3,
                          record_layout='', label_origin='Experimenteller MapNet-Vorschlag')
        m.notes = (f'Experimenteller MapNet-Vorschlag neben Achsenpaar 0x{a.offset:X}/0x{b.offset:X} '
                   f'(Wert {p[best]:.2f}); ungeprüft, kein Strukturbeleg.')
        new.append(m)
        stats['proposed'] = stats.get('proposed', 0) + 1
    return found + new
