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

def _lerp(a, b, t):
    # numpy's own interpolation for the 'linear' percentile method (same rounding)
    return np.where(t >= .5, b - (b - a) * (1 - t), a + (b - a) * t)


def _q(sorted_values: np.ndarray, qs) -> np.ndarray:
    """Percentiles of already sorted values, as ``np.percentile`` (linear) computes them, without its overhead."""
    n = sorted_values.size
    pos = np.asarray(qs, dtype=np.float64) / 100. * (n - 1)
    lo = np.floor(pos).astype(np.int64)
    hi = np.minimum(lo + 1, n - 1)
    return _lerp(sorted_values[lo], sorted_values[hi], pos - lo)


def _pct(x, qs) -> np.ndarray:
    return _q(np.sort(x, axis=None), qs)


def _median(x) -> float:
    s = np.sort(x, axis=None)
    n = s.size
    return float(s[n // 2]) if n % 2 else float((s[n // 2 - 1] + s[n // 2]) / 2)


def _spread(a) -> float:
    lo, hi = _pct(a, (5, 95))
    return float(hi - lo) or 1.


def _vjump(a2: np.ndarray, spread: float) -> float:
    return _median(np.abs(np.diff(a2, axis=0))) / spread if a2.shape[0] > 1 else 1.


def _hjump(a2: np.ndarray, spread: float) -> float:
    return _median(np.abs(np.diff(a2, axis=1))) / spread if a2.shape[1] > 1 else 1.


def structural(a: np.ndarray) -> np.ndarray:
    """``structure_rejector.structural_features`` with the same values, computed with fewer NumPy calls (that
    function also serves the shipped ranker and stays untouched)."""
    a = np.asarray(a, dtype=np.float64)
    if a.ndim != 2 or min(a.shape) < 3 or a.size > 4096 or not np.isfinite(a).all():
        raise ValueError('Ungültige 2D-Oberfläche')
    s = np.sort(a, axis=None)
    p05, p95 = _q(s, (5, 95))
    scale = max(1., float(p95 - p05))
    n = s.size
    med = float(s[n // 2]) if n % 2 else float((s[n // 2 - 1] + s[n // 2]) / 2)
    z = np.clip((a - med) / scale, -6., 6.)
    dx, dy = np.diff(z, axis=1), np.diff(z, axis=0)
    ax, ay = np.abs(dx), np.abs(dy)
    ddx = np.abs(np.diff(z, n=2, axis=1)) if z.shape[1] > 3 else np.array([0.])
    ddy = np.abs(np.diff(z, n=2, axis=0)) if z.shape[0] > 3 else np.array([0.])
    x50, x90, x99 = _pct(ax, (50, 90, 99))
    y50, y90, y99 = _pct(ay, (50, 90, 99))
    flat = z.ravel()
    return np.array([np.log1p(a.shape[0]), np.log1p(a.shape[1]), np.std(z), x50, y50, x90, y90, x99, y99,
                     _pct(ddx, (75,))[0], _pct(ddy, (75,))[0], np.std(z.mean(axis=0)), np.std(z.mean(axis=1)),
                     np.mean(ax < .004), np.mean(ay < .004), np.mean(dx > 0), np.mean(dy > 0),
                     np.mean(np.abs(flat) < .03), (1 + np.count_nonzero(np.diff(s))) / a.size,
                     max(a.max() - a.min(), 0.) / max(scale, 1.)], dtype=np.float64)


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
        row_above = min(_median(np.abs(around - a[0])) / spread / typical, 50.)
        jump_before = min(abs(around[-1] - a[0, 0]) / spread / typical, 50.)
    except ValueError:
        row_above = jump_before = 50.
    try:
        after = decode(buf, end, c, it['dtype'], it['endian'])
        row_below = min(_median(np.abs(after - a[-1])) / spread / typical, 50.)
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
    row_break = min(float(rows_d.max() / (_median(rows_d) + spread * 1e-3)), 50.)
    col_break = min(float(cols_d.max() / (_median(cols_d) + spread * 1e-3)), 50.)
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
    a = reading(buf, it) if a is None else a
    return np.concatenate([structural(a), context_features(buf, it, a)])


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
    """The other cell width. The byte order is not varied: it comes from the architecture detection (evidence
    MapNet must not overrule), and the open-data lab showed byte-order alternatives as the least reliable class."""
    out = []
    other = OTHER_WIDTH.get(it['dtype'])
    if other:
        k = CELL[it['dtype']][1] / CELL[other][1]
        cols = it['cols'] * k
        if float(cols).is_integer() and cols >= 3:
            out.append(dict(it, dtype=other, cols=int(cols)))
    return out


def reread(m, rd: dict, size: int, note: str):
    """The candidate ``m`` with another reading ``rd`` (offset/rows/cols/dtype/endian), as an unchecked proposal.

    Issue #32: everything that described the OLD reading is dropped instead of being carried over - linked axes
    (values, addresses, names, cell types, steps), the ECU address, the region start, type alternatives and the
    evidence class with its rate. Name, kind and source stay; the old reading is kept in the note. The result is
    validated against the image and is never verified."""
    from dataclasses import replace
    new = replace(m, offset=rd['offset'], rows=rd['rows'], cols=rd['cols'], dtype=rd['dtype'], endian=rd['endian'],
                  verified=False, candidate_region_start=None, ecu_address=None,
                  axes_x=[], axes_y=[], axis_x_offset=None, axis_y_offset=None, axis_x_ref='', axis_y_ref='',
                  axis_x_dtype='', axis_y_dtype='', axis_x_step=0, axis_y_step=0,
                  axis_x_type_source='', axis_y_type_source='', type_alternatives=[], dtype_alternatives=[],
                  evidence_tier='', calibrated_rate=None, notes=(m.notes + ' ' + note).strip())
    new.validate(size)
    return new


def search(buf: bytes, found: list, model: MapNet, stats: dict | None = None, tolerance: float = .05) -> list:
    """Stage 1 + 2 over the candidates without own evidence; returns the (possibly) corrected list.
    All readings of all uncertain candidates go through the model in one batch."""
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
        try:
            new = reread(m, rd, len(buf), f'Experimentelle MapNet-Lesart (vorher {m.rows}×{m.cols} {m.dtype} @ '
                                          f'0x{m.offset:X}, Wert {p[0]:.2f} → {p[best]:.2f}); ungeprüft.')
        except ValueError:
            continue
        spans[idx] = (lo, hi)
        stats['replaced'] = stats.get('replaced', 0) + 1
        out[idx] = new
    return out


# ---------------------------------------------------------------- candidate generation (bounded by axis evidence)

AXIS_LAYOUTS = ('candidate:count-axis', 'candidate:record-axis')
GEN_MIN_SCORE = .70          # stricter than a correction: a proposal has no scan candidate behind it
GEN_DTYPES = ('u8', 'u16', 's16')


class _Axis:
    """A strictly increasing run of cells: axis evidence found by ``monotonic_runs``."""
    def __init__(self, offset, n, dtype, endian):
        self.offset, self.rows, self.cols, self.dtype, self.endian = offset, 1, n, dtype, endian
        self.length = n * CELL[dtype][1]


def monotonic_runs(buf: bytes, min_len: int = 4, max_len: int = 32) -> list:
    """Strictly increasing runs (u8, u16 both byte orders, cell aligned) of ``min_len``..``max_len`` cells with at
    least three different steps sizes or a non-trivial range - typical axis point lists. Vectorised."""
    out = []
    for dtype, endian in (('u16', 'big'), ('u16', 'little'), ('u8', 'big')):
        size = CELL[dtype][1]
        n = len(buf) // size
        if n < min_len:
            continue
        a = np.frombuffer(buf, dtype=('>' if endian == 'big' else '<') + CELL[dtype][0], count=n).astype(np.int64)
        up = np.diff(a) > 0
        edges = np.flatnonzero(np.diff(np.concatenate([[0], up.astype(np.int8), [0]])))
        for s0, e0 in zip(edges[::2], edges[1::2]):
            steps = np.diff(a[s0:e0 + 1])
            # split at a step far above the run's typical step: an axis followed by a rising table row
            cut = np.flatnonzero(steps > 4 * np.median(steps)) if steps.size >= 3 else np.zeros(0, int)
            bounds = [0] + [int(c) + 1 for c in cut] + [steps.size + 1]
            for b0, b1 in zip(bounds, bounds[1:]):
                length = b1 - b0
                if not min_len <= length <= max_len:
                    continue
                v = a[s0 + b0:s0 + b1]
                if len(np.unique(np.diff(v))) < 2 or v[-1] - v[0] < length:   # plain counters are no axes
                    continue
                out.append(_Axis(int((s0 + b0) * size), int(length), dtype, endian))
    return out


def _axis_pairs(found, buf: bytes | None = None) -> list[tuple]:
    """Adjacent axes (gap <= 4 bytes, same cell type and byte order) that no 2D candidate explains (none within
    8 bytes). Axes: 1D axis candidates of the scan, plus monotonic runs when ``buf`` is given."""
    axes = [m for m in found if min(m.rows, m.cols) == 1 and m.record_layout in AXIS_LAYOUTS
            and max(m.rows, m.cols) >= 3]
    if buf is not None:
        axes += monotonic_runs(buf)
    axes.sort(key=lambda m: m.offset)
    maps = sorted((m.offset, m.offset + m.length) for m in found if min(m.rows, m.cols) > 1)
    starts = np.asarray([s for s, _ in maps], dtype=np.int64)
    ends = np.maximum.accumulate(np.asarray([e for _, e in maps], dtype=np.int64)) if maps else starts

    def explained(lo, hi):
        j = int(np.searchsorted(starts, hi + 8))          # maps starting before hi + 8
        return j > 0 and ends[j - 1] > lo - 8
    by_start = {}
    for m in axes:
        by_start.setdefault(m.offset, []).append(m)
    by_end = {}
    for m in axes:
        by_end.setdefault(m.offset + m.length, []).append(m)

    def chained(x, before):
        # rows of a monotonic table: another run of the same length and type directly before / after
        keys = [x.offset - g for g in range(5)] if before else [x.offset + x.length + g for g in range(5)]
        pool = by_end if before else by_start
        return any(y is not x and y.length == x.length and (y.dtype, y.endian) == (x.dtype, x.endian)
                   for k in keys for y in pool.get(k, ()))
    pairs, seen = [], set()
    for a in axes:
        end = a.offset + a.length
        for gap in range(0, 5):
            for b in by_start.get(end + gap, ()):
                if (b.dtype, b.endian) != (a.dtype, a.endian) or (a.offset, b.offset) in seen:
                    continue
                if (a.length == b.length and (chained(a, True) or chained(b, False))):
                    continue
                if not explained(a.offset, b.offset + b.length):
                    seen.add((a.offset, b.offset))
                    pairs.append((a, b))
    return pairs


def propose(buf: bytes, found: list, model: MapNet, stats: dict | None = None, limit: int = 200) -> list:
    """New 2D candidates next to unexplained axis pairs (before or after them, either dimension order, three cell
    types); MapNet picks at most one reading per pair, only above ``GEN_MIN_SCORE`` and without overlap."""
    from ecu_studio.core.model import MapDefinition
    stats = stats if stats is not None else {}
    spans = [(m.offset, m.offset + m.length) for m in found]
    new = []
    for a, b in _axis_pairs(found, buf)[:limit]:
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
        quick = []                                         # cheap measures first: the model sees the two smoothest readings, the best one swapped and the best width contrast
        for it in pool:
            try:
                z = reading(buf, it)
            except ValueError:
                continue
            sp, flat, c = _spread(z), z.ravel(), it['cols']
            near = [_vjump(w, sp) for w in (_restride(flat, c - 1), _restride(flat, c + 1)) if w is not None]
            v0 = _vjump(z, sp)
            # smoothest reading and the reading whose width stands out most against width +-1
            quick.append((v0 + _hjump(z, sp), v0 / (min(near, default=1.) + 1e-3), it, z))
        picks = []
        uniq = {}
        for q in quick:                                    # s16 identical to u16 (no negative cells): one of them
            uniq.setdefault((q[2]['offset'], q[2]['rows'], q[2]['cols'], CELL[q[2]['dtype']][1], q[3].tobytes()), q)
        quick = list(uniq.values())
        smooth = sorted(quick, key=lambda q: q[0])
        if smooth:
            picks += smooth[:2]
            top = smooth[0][2]                             # rows and columns swapped: only the model can tell
            picks += [q for q in quick if q[2]['offset'] == top['offset'] and q[2]['dtype'] == top['dtype']
                      and (q[2]['rows'], q[2]['cols']) == (top['cols'], top['rows']) and top['rows'] != top['cols']
                      and all(q[2] is not p[2] for p in picks)][:1]
        for q in sorted(quick, key=lambda q: q[1])[:1]:
            if all(q[2] is not p[2] for p in picks):
                picks.append(q)
        rows_x, keep = [], []
        for _, _, it, z in picks:
            try:
                rows_x.append(features(buf, it, z))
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
