"""Grid-free table geometry discovery: inferred row pitch plus code-reference anchors.

Two independent evidence sources, both geometry-only (NOT map identification):

1. Row-pitch inference: a 2-D table stored row-major repeats its shape every
   ``cols`` elements, so element k and k+cols differ much less than the region's
   span. Runs of such similar row pairs give the row count without fixed grids.
2. Code references (C16x/ST10 firmware): the program loads table addresses as
   ``MOV Rw,#page`` + ``MOV Rw,#offset`` pairs. A referenced address is a strong
   *start* hint; it is not proof of a table, and code also references rows or
   cells inside tables. Observed on Siemens MS43; MS42 code uses other forms,
   where this source simply yields nothing.
3. Interpolation calls (Infineon TriCore, e.g. Siemens MSD80): a4 = table data,
   a5/a6 = headers of its X/Y axes, see tricore_refs. Start, shape and axes come
   from the code; the cell width from the next known object.

Benchmarked against real MS43/MS42 images with matching XDF files (see
tools/structure_benchmark.py). Labels/units still require XDF/A2L metadata.
"""
from __future__ import annotations
import bisect
import re
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from .model import BinaryImage, MapDefinition
from .axis_arrays import scan_count_axes, axis_at, quantity_hint, CountAxis, MIN_POINTS, MAX_POINTS
from .cpu_refs import detect_cpu, GENERIC_LAYOUT
from .tricore_refs import call_descriptors, cell_widths
from .precision import preferred_sign
from .parallel import ordered_map

# Signed views: two's-complement tables (e.g. Bosch ME7 ignition maps) wrap around
# zero when read unsigned and look rough.
PARALLEL_MIN_BYTES = 256 * 1024   # smaller data: worker start-up costs more than it saves
VIEWS = (("u8", 1, "big"), ("s8", 1, "big"), ("u16", 2, "little"), ("s16", 2, "little"), ("u16", 2, "big"))
COLS = range(4, 17)
MIN_ROWS = 4
PAIR_TOL = .30
SHAPE_TOL = .08
TAIL_MAX = .50
MIN_PITCH_SCORE = 1.  # rejects small smooth-by-chance windows in random data
ANCHOR_SCORE = 10.
AXIS_LOOKBACK = 128   # code bytes between the axis loads and the table load
AXIS_PAIR_GAP = 20    # code bytes between the Y and X axis loads of one 2-D lookup
AXIS_FIT_MAX = .75
ANCHORING_FAMILIES = ('68k',)   # other-CPU references strong enough to fix a start
REFERENCE_LAYOUT = 'candidate:code-reference'
PITCH_LAYOUT = 'candidate:row-pitch'
POINTER_LAYOUT = 'candidate:pointer-descriptor'
CALL_LAYOUT = 'candidate:code-call'
AXIS_TYPE_SOURCE = 'Achse mit Anzahl-Kopf, aus Code-Referenz (in dieser Breite gelesen)'
PRELOOKUP_ORIGIN = 'TriCore-Aufruf + Achsensuche (ungeprüft)'
RECORD_ORIGIN = 'TriCore-Aufruf + Datensatzkopf (ungeprüft)'
CURVE_ORIGIN = 'TriCore-Kennlinienroutine + Datensatzkopf (ungeprüft)'
POINTER_TRIPLE_ORIGIN = 'TriCore-Zeigertripel + Achsen (ungeprüft)'
# Axes accepted through code only (tricore_refs.CODE_AXES, quality phase 4): the shape follows from the
# code and the counts; the breakpoints say nothing about the quantity.
CODE_AXES_NOTE = (' Achsen nur durch den Programmcode belegt (Routine liest sie als Achse), Stützstellen nicht '
                  'streng steigend: ')
PRE_FUNCTION_NOTE = 'Achsen aus den einzigen zwei Achsensuchen derselben Routine vor dem Aufruf'
# 1.21.0 Stable (decision E2): finds that rest on the TriCore code evidence added in 1.21.0-rc2 (curve routines,
# axes only the code reads as axes, the two axis searches of one routine) stay on but carry this mark at the start
# of their evidence and note. Geometry, type, origin and evidence level are unchanged.
EXPERIMENTAL_CODE_NOTE = ('Experimentell (TriCore-Programmcode): Beleg nur an zwei TriCore-Linien eines Datengebers '
                          'gemessen. ')


def experimental_code_basis(call, origin: str) -> bool:
    """True when a code-call find rests on the TriCore code evidence added in 1.21.0-rc2 (decision E2)."""
    return call is not None and (origin == CURVE_ORIGIN or bool(getattr(call, 'axis_state', ''))
                                 or (bool(getattr(call, 'prelookup', False))
                                     and getattr(call, 'pre_scope', '') == 'function'))
CODE_AXES_STATES = {'plateau': 'wiederholte Stützstellen', 'blank': 'alle Stützstellen gleich (nicht bedatet)'}
_MOV_IMM = re.compile(rb"\xE6[\xF0-\xFF]..", re.S)


def _values(raw: bytes, width: int, endian: str, signed: bool = False) -> np.ndarray:
    kind = "i" if signed else "u"
    dt = np.dtype(kind + "1") if width == 1 else np.dtype(("<" if endian == "little" else ">") + kind + "2")
    return np.frombuffer(raw[:len(raw) // width * width], dtype=dt).astype(np.float64)


def _runs_forward(good: np.ndarray, c: int) -> np.ndarray:
    """run[p] = consecutive similar row pairs starting at p with pitch c."""
    n = len(good)
    g = np.concatenate([good, np.zeros((-n) % c, bool)]).reshape(-1, c)
    rows = np.arange(g.shape[0])[:, None]
    # Row index of the next dissimilar pair at or below each row, per column.
    stop = np.where(g, g.shape[0], rows)
    stop = np.minimum.accumulate(stop[::-1], axis=0)[::-1]
    return (stop - rows).astype(np.int32).reshape(-1)[:n]


def _interleaved_constant(raw: bytes) -> bool:
    """Every other byte identical: 16-bit data, not an 8-bit table."""
    b = np.frombuffer(raw, np.uint8)
    return len(b) >= 8 and bool(np.all(b[0::2] == b[0]) or np.all(b[1::2] == b[1]))


def _p90(a: np.ndarray) -> np.ndarray:
    flat = a.reshape(len(a), -1)
    k = int(.9 * (flat.shape[1] - 1))
    return np.partition(flat, k, axis=1)[:, k]


def _rough_stack(blocks: np.ndarray, with_tail: bool = True):
    """(h, v, tail) per block of a (n, rows, cols) stack, relative to a robust
    span: a few outliers must neither inflate the span nor hide in a mean."""
    flat = blocks.reshape(len(blocks), -1)
    k = max(1, flat.shape[1] // 20)
    part = np.partition(flat, (k, flat.shape[1] - 1 - k), axis=1)
    s = part[:, flat.shape[1] - 1 - k] - part[:, k]
    s = np.where(s > 0, s, flat.max(1) - flat.min(1)).astype(np.float64)
    dh = np.abs(np.diff(blocks, axis=2))
    dv = np.abs(np.diff(blocks, axis=1))
    with np.errstate(divide='ignore', invalid='ignore'):
        h = dh.mean(axis=(1, 2)) / s
        v = dv.mean(axis=(1, 2)) / s
        tail = (_p90(dh) + _p90(dv)) / (2 * s) if with_tail else np.zeros_like(s)
    return h, v, tail, s


def _phase_costs(blocks: np.ndarray) -> np.ndarray:
    h, v, _, s = _rough_stack(blocks, with_tail=False)
    return np.where(s > 0, h + v, np.inf)


def _roughness(m: np.ndarray):
    """(h, v, tail) for one block, or None for constant blocks."""
    h, v, tail, s = _rough_stack(m[None])
    return None if s[0] <= 0 else (float(h[0]), float(v[0]), float(tail[0]))


def _redundant_signed(dtype: str, block: np.ndarray) -> bool:
    """A signed reading without negative values duplicates the unsigned one."""
    return dtype[0] == 's' and block.size > 0 and block.min() >= 0


def _block_cost(m: np.ndarray) -> float | None:
    r = _roughness(m)
    return None if r is None else r[0] + r[1]


def _sliding_extreme(x: np.ndarray, k: int, fn) -> np.ndarray:
    """fn (np.maximum/np.minimum) over every window of k values, O(n) (van Herk/Gil-Werman)."""
    n = len(x)
    pad = (-n) % k
    fill = -np.inf if fn is np.maximum else np.inf
    blocks = np.concatenate([x, np.full(pad, fill)]).reshape(-1, k)
    prefix = fn.accumulate(blocks, axis=1).reshape(-1)
    suffix = fn.accumulate(blocks[:, ::-1], axis=1)[:, ::-1].reshape(-1)
    m = n - k + 1
    return fn(suffix[:m], prefix[k - 1:k - 1 + m])


def _window_sums(v: np.ndarray, k: int) -> np.ndarray:
    """Exact sums of every window of k integer values (int64 prefix sums)."""
    c = np.concatenate([[0], np.cumsum(v, dtype=np.int64)])
    return c[k:] - c[:-k]


def pitch_candidates(buf: bytes, base: int = 0, *, cancelled=None, views=VIEWS) -> list[tuple]:
    """(score, offset, rows, cols, dtype, endian, width) from row-pitch runs."""
    out = []
    for dtype, w, endian in views:
        x = _values(buf, w, endian, dtype[0] == "s")
        xi = x.astype(np.int64)
        n = len(x)
        maxv = 255 if w == 1 else 65535
        at_max = (x == maxv).astype(np.int64)
        for c in COLS:
            if cancelled and cancelled():
                return []
            if n < 3 * c:
                continue
            # Window statistics in O(n) per pitch; integer sums keep them exact.
            span = _sliding_extreme(x, 2 * c, np.maximum) - _sliding_extreme(x, 2 * c, np.minimum)
            m = len(span)
            d = (xi[c:] - xi[:-c])
            pair = _window_sums(np.abs(d), c)[:m] / c
            # Rows offset by a near-constant step (monotone grids) share their shape.
            dm = _window_sums(d, c)[:m] / c
            dsd = np.sqrt(np.maximum(_window_sums(d * d, c)[:m] / c - dm * dm, 0))
            similar = (pair <= PAIR_TOL * span) | ((dsd <= SHAPE_TOL * span) & (np.abs(dm) <= .6 * span))
            saturated = _window_sums(at_max, 2 * c) / (2 * c)
            good = (span >= (6 if w == 1 else 12)) & similar & (saturated < .5)
            good = np.concatenate([good, np.zeros(n - len(good), bool)])
            run = _runs_forward(good, c)
            prev = np.concatenate([np.zeros(c, bool), good[:-c]])
            starts, stops = [], []
            covered, covered_stop = -1, -1
            for p0 in np.flatnonzero(good & ~prev & (run >= MIN_ROWS - 1)).tolist():
                stop = p0 + (int(run[p0]) + 1) * c
                # Starts within the first row of a searched run are its phase
                # shifts, unless their run reaches further.
                if p0 < covered and stop <= covered_stop:
                    continue
                covered, covered_stop = p0 + c, stop
                starts.append(p0)
                stops.append(stop)
            for p, rows, (h, v, tail) in _evaluate_runs(x, c, np.array(starts, np.int64), np.array(stops, np.int64)):
                if h > .25 or v > .30 or tail > TAIL_MAX:
                    continue
                if w == 1 and _interleaved_constant(buf[p:p + min(64, rows * c)]):
                    continue
                score = (1 - min(1., 2 * (h + v))) * np.log2(rows * c)
                if score < MIN_PITCH_SCORE or _redundant_signed(dtype, x[p:p + rows * c]):
                    continue
                out.append((float(score), int(p) * w + base, rows, c, dtype, endian, w))
    return out


def _pitch_task(chunk: bytes, base: int, view: int) -> list[tuple]:
    """Process-pool task: one data region in one view (module level, picklable)."""
    return pitch_candidates(chunk, base, views=(VIEWS[view],))


_STACK_CELLS = 1 << 21   # elements per vectorised batch


def _batches(keys: np.ndarray, cells: int):
    """Index groups of equal key, split so one stack stays below _STACK_CELLS."""
    for key in np.unique(keys):
        idx = np.flatnonzero(keys == key)
        step = max(1, _STACK_CELLS // max(1, int(key) * cells))
        for i in range(0, len(idx), step):
            yield int(key), idx[i:i + step]


def _evaluate_runs(x: np.ndarray, c: int, starts: np.ndarray, stops: np.ndarray):
    """(start, rows, (h, v, tail)) for each similar-row run [start, stop) at pitch c.

    Column phase: a wrong start puts the row-wrap jump inside rows, so all c
    shifts of a run are compared on the same row count. Runs are evaluated in
    stacks of equal row count (vectorised; same result as one by one).
    """
    if len(starts) == 0:
        return []
    shift = np.zeros(len(starts), np.int64)
    common = (stops - starts - (c - 1)) // c
    phased = common >= MIN_ROWS
    lane = np.arange(c)
    for rows, idx in _batches(np.where(phased, common, 0), c * c):
        if rows < MIN_ROWS:
            continue
        # Window views instead of (runs x shifts x cells) index arrays: same values, far less memory traffic.
        win = sliding_window_view(x, rows * c)
        blocks = win[starts[idx][:, None] + lane[None, :]]
        costs = _phase_costs(blocks.reshape(len(idx) * c, rows, c)).reshape(len(idx), c)
        shift[idx] = np.argmin(costs, axis=1)
    p = starts + shift
    rows = (stops - p) // c
    out = []
    for r, idx in _batches(np.where(rows >= MIN_ROWS, rows, 0), c):
        if r < MIN_ROWS:
            continue
        h, v, tail, s = _rough_stack(sliding_window_view(x, r * c)[p[idx]].reshape(len(idx), r, c))
        for k in np.flatnonzero(s > 0).tolist():
            out.append((int(p[idx[k]]), r, (float(h[k]), float(v[k]), float(tail[k]))))
    out.sort()
    return out


_LOOKUP = re.compile(rb"\xE6\xFC(..)\xE6\xFD(..)\xE6\xFE(..)\xE6\xFF(..)", re.S)
# Where the dump sits in the C16x address space. Siemens MS4x images start at 0;
# Bosch ME7.x flashes are mapped at 0x800000 (VAG ME7.5: 60 of 83 lookup calls
# hit an XDF map only with that base).
C16X_BASES = (0, 0x800000, 0x400000, 0x200000, 0x100000, 0x80000)
MIN_BASE_VOTES = 5


def c16x_base(data: bytes) -> int:
    """Load address of the image, voted by lookup calls whose axis pointer hits a valid axis.

    Not cached: a module-level cache keyed by the image kept whole firmware
    files alive. A scan computes the base once and passes it on
    (scan_structures ``base``).
    """
    calls = [tuple(int.from_bytes(g, 'little') for g in m.groups()) for m in _LOOKUP.finditer(data)]
    votes = {}
    for base in C16X_BASES:
        n = 0
        for off, page, aoff, apage in calls:
            table = ((page << 14) | (off & 0x3FFF)) - base
            desc = ((apage << 14) | (aoff & 0x3FFF)) - base
            n += 0 <= table < len(data) and 0 <= desc < len(data) and axis_at(data, desc) is not None
        votes[base] = n
    best = max(votes, key=votes.get)
    return best if votes[best] >= max(MIN_BASE_VOTES, 2 * votes[0] + 1) else 0


def c16x_reference_positions(data: bytes, lo: int, hi: int, base: int | None = None) -> dict[int, list[int]]:
    """{file offset in [lo, hi): code positions} from nearby MOV Rw,#page / MOV Rw,#offset loads."""
    base = c16x_base(data) if base is None else base
    imm = [(m.start(), data[m.start() + 2] | data[m.start() + 3] << 8) for m in _MOV_IMM.finditer(data)]
    pages = range((lo + base) >> 14, ((hi + base - 1) >> 14) + 1)
    found: dict[int, set[int]] = {}
    for i, (pos, val) in enumerate(imm):
        if val not in pages:
            continue
        # Only the directly neighbouring load: with several tables on one page,
        # wider pairing mixes page and offset of different lookups.
        for j in (i - 1, i + 1):
            if 0 <= j < len(imm) and abs(imm[j][0] - pos) <= 8:
                p2, v2 = imm[j]
                a = ((val << 14) | (v2 & 0x3FFF)) - base
                if lo <= a < hi:
                    found.setdefault(a, set()).add(min(pos, p2))
    return {a: sorted(p) for a, p in found.items()}


def c16x_reference_anchors(data: bytes, lo: int, hi: int, base: int | None = None) -> list[int]:
    """File offsets in [lo, hi) built by nearby MOV Rw,#page / MOV Rw,#offset loads."""
    return sorted(c16x_reference_positions(data, lo, hi, base))


def lookup_descriptors(data: bytes, lo: int, hi: int, base: int | None = None) -> dict[int, tuple]:
    """{table: (x_axis, y_axis or None)} from C16x lookup calls (Bosch ME7 style).

    MOV R12/R13 carry the table address, MOV R14/R15 the address of its axis
    data: a count-prefixed X axis, often followed directly by the Y axis.
    """
    base = c16x_base(data) if base is None else base
    found = {}
    for m in _LOOKUP.finditer(data):
        off, page, aoff, apage = (int.from_bytes(g, 'little') for g in m.groups())
        table = ((page << 14) | (off & 0x3FFF)) - base
        desc = ((apage << 14) | (aoff & 0x3FFF)) - base
        if not (lo <= table < hi and lo <= desc < hi) or table in found:
            continue
        x_axis = axis_at(data, desc)
        if x_axis:
            found[table] = (x_axis, axis_at(data, x_axis.end))
    return found


def _counted_values(data: bytes, header: int, offset: int, n: int, width: int) -> CountAxis | None:
    """n strictly increasing values (unsigned or signed) at offset, or None."""
    if not MIN_POINTS <= n <= MAX_POINTS or offset + n * width > len(data):
        return None
    raw = data[offset:offset + n * width]
    for kind in ('u', 'i'):
        v = np.frombuffer(raw, np.dtype(kind + '1') if width == 1 else np.dtype('<' + kind + '2')).astype(np.int64)
        if np.all(np.diff(v) > 0):
            return CountAxis(header, offset, n, width, tuple(int(x) for x in v))
    return None


def inline_records(data: bytes, a: int, end: int) -> list[tuple]:
    """Readings of a referenced Bosch ME7 record with its axes stored in front.

    Maps: ``nx, ny, X[nx], Y[ny], Z[ny][nx]``; curves: ``n, X[n], Z[n]``. Counts
    and axes share their width (8-bit, or 16-bit little endian); the data follows
    directly. Returns (cost, data_offset, rows, cols, width, endian, dtype, x, y).
    On VAG ME7.5 these explain most code references that miss an XDF start.
    """
    out = []
    for cw in (1, 2):
        if a % cw or a + 2 * cw > end:
            continue
        nx = int.from_bytes(data[a:a + cw], 'little')
        ny = int.from_bytes(data[a + cw:a + 2 * cw], 'little')
        x = _counted_values(data, a, a + 2 * cw, nx, cw)
        y = x and _counted_values(data, a + cw, x.end, ny, cw)
        if x and y and nx >= 3 and ny >= 3:
            f = _axis_fit(data, y.end, ny, nx, end)
            if f:
                cost, w, endian, dtype = f
                out.append((cost, y.end, ny, nx, w, endian, dtype, x, y))
        x = _counted_values(data, a, a + cw, nx, cw)
        if x and nx >= 3:
            f = _axis_fit(data, x.end, 1, nx, end)
            if f:
                cost, w, endian, dtype = f
                out.append((cost + .1, x.end, 1, nx, w, endian, dtype, x, None))
    return out


DENSO_TYPES = {0x04: ('u8', 1), 0x08: ('u16', 2), 0x10: ('u16', 2)}
MIN_DESCRIPTORS = 5


def _increasing_axis(data: bytes, offset: int, n: int, width: int) -> CountAxis | None:
    dt = {1: '>u1', 2: '>u2', 4: '>f4'}[width]
    # Widen before differencing: unsigned differences wrap (5 - 10 = 251 as u8),
    # which made falling or zig-zag arrays pass as increasing.
    v = np.frombuffer(data[offset:offset + n * width], dt).astype(np.float64)
    if len(v) != n or not np.all(np.isfinite(v)) or not np.all(np.diff(v) > 0):
        return None
    return CountAxis(offset, offset, n, width, tuple(float(x) if width == 4 else int(x) for x in v))


def pointer_descriptors(data: bytes, lo: int = 0, hi: int | None = None) -> dict[int, tuple]:
    """Denso (SH-2) table descriptors: ``nx, ny (u16), &X, &Y, &Z (u32), type``.

    All big endian on 4-byte boundaries; the axes lie directly in front of the
    data (&Y - &X = nx values, &Z - &Y = ny values), so a descriptor names start,
    shape and axes. Returns {data_offset: (rows, cols, dtype, width, x, y)}.
    On Subaru 5EAT Denso ROMs every RomRaider table is reached this way.
    """
    hi = len(data) if hi is None else hi
    v = np.frombuffer(data[:len(data) // 4 * 4], '>u4').astype(np.int64)
    if len(v) < 5:
        return {}
    nx, ny = v[:-4] >> 16, v[:-4] & 0xFFFF
    p1, p2, p3 = v[1:-3], v[2:-2], v[3:-1]
    sel = (nx >= 2) & (nx <= MAX_POINTS) & (ny >= 2) & (ny <= MAX_POINTS) & (p1 < p2) & (p2 < p3) & (p3 < len(data))
    found = {}
    for i in np.nonzero(sel)[0].tolist():
        rx, ry, z = int(nx[i]), int(ny[i]), int(p3[i])
        aw = (int(p2[i]) - int(p1[i])) // rx
        kind = DENSO_TYPES.get(data[i * 4 + 16]) if i * 4 + 16 < len(data) else None
        if aw not in (1, 2, 4) or aw * rx != p2[i] - p1[i] or aw * ry != z - p2[i] or not kind or \
                not lo <= z < hi or z % kind[1] or z + rx * ry * kind[1] > len(data):
            continue
        x = _increasing_axis(data, int(p1[i]), rx, aw)
        y = x and _increasing_axis(data, int(p2[i]), ry, aw)
        if x and y:
            found[z] = (ry, rx, kind[0], kind[1], x, y)
    return found if len(found) >= MIN_DESCRIPTORS else {}


CURVE_POINTS = range(4, 33)
CURVE_COST_MAX = .25   # GM P01 / VAG ME7.5: same exact curves as .35 with ~15 % fewer candidates


def gap_curve(data: bytes, a: int, b: int):
    """(cost, n, width, endian, dtype) of a curve exactly filling [a, b), or None.

    Without an axis prefix the length of a curve is unknown; when the code also
    references the next address, the gap between both is the curve. Accepted
    only for smooth readings (mean step <= CURVE_COST_MAX of the span).
    """
    best = None
    for dtype, w, endian in VIEWS:
        if a % w or (b - a) % w or (b - a) // w not in CURVE_POINTS:
            continue
        x = _values(data[a:b], w, endian, dtype[0] == "s")
        span = x.max() - x.min()
        if span <= 0 or _redundant_signed(dtype, x):
            continue
        cost = float(np.abs(np.diff(x)).mean() / span)
        if cost <= CURVE_COST_MAX and (best is None or cost < best[0]):
            best = (cost, len(x), w, endian, dtype)
    return best


def _fixed_cols_fit(data: bytes, a: int, cols: int, end: int):
    """Best (cost, rows, width, endian, dtype) for a known column count at a."""
    best = None
    for dtype, w, endian in VIEWS:
        if a % w:
            continue
        raw = data[a:min(end, a + 64 * cols * w)]
        if w == 1 and _interleaved_constant(raw[:64]):
            continue
        x = _values(raw, w, endian, dtype[0] == "s")
        rows = _rows_from(x, cols, len(x) // cols) if len(x) >= 2 * cols else 0
        if rows < 2 or _redundant_signed(dtype, x[:rows * cols]):
            continue
        cost = _block_cost(x[:rows * cols].reshape(rows, cols))
        if cost is not None and cost < AXIS_FIT_MAX and (best is None or cost < best[0]):
            best = (cost, rows, w, endian, dtype)
    return best


def referenced_axes(address: int, refs: dict[int, list[int]], axes_by_header: dict) -> tuple | None:
    """(x_axis, y_axis or None) for a referenced table or curve.

    MS43 lookups load Y, then X, then the table: the closest axis load before
    the table is X, and Y follows a few instructions earlier. A farther second
    axis belongs to other code, so the object is a curve with one axis.
    """
    for q in refs.get(address, ()):
        before = sorted(((p - q, ax) for h, ax in axes_by_header.items() for p in refs.get(h, ())
                         if -AXIS_LOOKBACK <= p - q < 0), key=lambda t: -t[0])
        if not before:
            continue
        x_rel, x_axis = before[0]
        y_rel, y_axis = next(((rel, ax) for rel, ax in before[1:] if ax != x_axis), (None, None))
        return x_axis, y_axis, y_axis is not None and x_rel - y_rel <= AXIS_PAIR_GAP
    return None


def _axis_fit(data: bytes, a: int, rows: int, cols: int, end: int, views=VIEWS):
    """Best (cost, width, endian, dtype) for an axis-given shape at a, or None."""
    best = None
    for dtype, w, endian in views:
        if a % w or a + rows * cols * w > end:
            continue
        if w == 1 and _interleaved_constant(data[a:a + min(64, rows * cols)]):
            continue
        x = _values(data[a:a + rows * cols * w], w, endian, dtype[0] == "s")
        if _redundant_signed(dtype, x):
            continue
        if rows == 1:
            span = x.max() - x.min()
            cost = float(np.abs(np.diff(x)).mean() / span) if span > 0 else None
        else:
            cost = _block_cost(x.reshape(rows, cols))
        if cost is None:
            cost = 0.   # constant tables are valid when the axes define the shape
        if cost < AXIS_FIT_MAX and (best is None or cost < best[0]):
            best = (cost, w, endian, dtype)
    return best


def _rows_from(x: np.ndarray, c: int, maxrows: int, tol: float = PAIR_TOL) -> int:
    r = 1
    while r < maxrows:
        a, b = x[(r - 1) * c:r * c], x[r * c:(r + 1) * c]
        if len(b) < c:
            break
        pair = np.concatenate([a, b])
        span = pair.max() - pair.min()
        if span > 0 and np.abs(b - a).mean() > tol * span:
            break
        r += 1
    return r


def anchored_fit(data: bytes, a: int, b: int):
    """Best (cost, rows, cols, width, endian, dtype) starting exactly at anchor a."""
    length = b - a
    best = None
    for dtype, w, endian in VIEWS:
        if a % w:
            continue
        raw = data[a:a + min(length, 1200)]
        if w == 1 and _interleaved_constant(raw[:64]):
            continue
        x = _values(raw, w, endian, dtype[0] == "s")
        n = len(x)
        if _redundant_signed(dtype, x):
            continue
        for c in range(4, 25):
            # A gap exactly filled by r x c explains packed neighbouring tables.
            if n % c == 0 and n // c >= 4 and n * w == length:
                cost = _block_cost(x.reshape(-1, c))
                if cost is not None and cost < .45:
                    cand = (cost - .08, n // c, c, w, endian, dtype)
                    best = cand if best is None or cand < best else best
            r = _rows_from(x, c, n // c)
            if r >= 4:
                cost = _block_cost(x[:r * c].reshape(r, c))
                if cost is not None and cost < .45:
                    cand = (cost, r, c, w, endian, dtype)
                    best = cand if best is None or cand < best else best
    return best


def sign_alternatives(data: bytes, off: int, cells: int, width: int, dtype: str,
                      endian: str = 'little') -> list[str]:
    """The other sign reading when the bytes decide it (some cell has its top bit set).

    Without such a cell both readings give the same values and nothing is uncertain.
    """
    raw = np.frombuffer(data[off:off + cells * width], np.uint8)
    top = raw if width == 1 else raw[1::2] if endian == 'little' else raw[0::2]   # high byte of each cell
    if dtype[1:] not in ('8', '16') or not (top & 0x80).any():
        return []
    return [('u' if dtype[0] == 's' else 's') + dtype[1:]]


def _cell_type_note(call, dtype: str) -> str:
    """Where the sign of a TriCore call table comes from."""
    if call.cell_signed is None:
        return ' Vorzeichen aus der Lesart ohne Überlauf benachbarter Zellen, sonst vorzeichenlos (ungeprüft).'
    return f' Datentyp {dtype}: Vorzeichen aus den Ladebefehlen der Interpolationsroutine.'


def scan_structures(image: BinaryImage, start: int = 0, end: int | None = None, *,
                    max_results: int = 400, cancelled=None, axes=None,
                    regions: list[tuple[int, int]] | None = None, calls=None,
                    architecture=None, base: int | None = None) -> list[MapDefinition]:
    """Non-overlapping table-shaped regions in [start, end); offsets are absolute.

    ``regions`` limits the smoothness-only (row-pitch) search, e.g. to data-like
    blocks of an image without a known calibration window.

    ``axes`` are count-prefixed breakpoint arrays (see axis_arrays), scanned here
    when not given. They fix the shape of code-referenced tables and are never
    reported as 2-D tables themselves.

    ``calls`` are TriCore interpolation calls (tricore_refs.call_descriptors),
    computed here when not given.

    ``architecture`` (core.architecture.Architecture) limits the code decoders to
    the established architecture: C16x page/offset loads and ME7 lookup calls only
    on C16x, the auto-detected 8/16-bit and 68k loads and the SH-2 pointer
    descriptors only where no other architecture is established. Without it all
    decoders run (decoder-level use and tests); the application scan always
    passes it (scoped_scan).

    ``base`` is the C16x load address (c16x_base), computed here when not given.
    """
    end = image.size if end is None else min(end, image.size)
    if end - start < 64:
        return []
    data = image.read(0, image.size)
    if axes is None:
        axes = scan_count_axes(data, start, end)
    from .architecture import C16X
    # C16x decoders read chance byte pairs of other code as MOV Rw,#imm16
    # (1.19.0: a page+offset "reference" on a string list of an ARM image).
    c16x = architecture is None or architecture.name == C16X
    other = architecture is None or not architecture.known
    if c16x and base is None:
        base = c16x_base(data)
    refs = c16x_reference_positions(data, start, end, base) if c16x else {}
    descriptors = lookup_descriptors(data, start, end, base) if c16x else {}
    # Other CPUs (HC11, 8051, 68k): address loads with an auto-detected memory map.
    cpu, generic = detect_cpu(data) if other else (None, set())
    generic_only = {a for a in generic if start <= a < end} - set(refs) - set(descriptors)
    # Pointer descriptors (Denso SH-2) name start, shape, type and axes outright.
    pointed = pointer_descriptors(data, start, end) if other else {}
    # TriCore interpolation calls name start, shape and axes; the cell width
    # follows from the next object the calls name (see tricore_refs.cell_widths).
    calls = call_descriptors(data, start, end) if calls is None else calls
    call_width = cell_widths(calls, list(calls) + list(getattr(calls, 'named', ()))
                             + [ax.header for c in calls.values() for ax in (c.x_axis, c.y_axis) if ax])
    anchors = sorted(set(refs) | set(descriptors) | generic_only | set(pointed) | set(calls))
    axes_by_header = {ax.header: ax for ax in axes}
    axis_spans = sorted((ax.header, ax.end) for ax in axes)

    def in_axis(a):
        k = bisect.bisect_right(axis_spans, (a, float('inf'))) - 1
        return k >= 0 and axis_spans[k][0] <= a < axis_spans[k][1]

    # Firmware with ME7-style lookup calls also stores records with their axes in front.
    with_inline = len(descriptors) >= MIN_BASE_VOTES
    inline_starts, generic_confirmed = set(), set()
    proposals = [(ANCHOR_SCORE + 2.5, z, r, c, dtype, 'big', w, (x, y))
                 for z, (r, c, dtype, w, x, y) in pointed.items()]
    for z, call in calls.items():
        w = call_width.get(z)
        if w is None:
            continue
        rows = call.y_axis.count if call.y_axis else 1
        # TriCore is little endian. The sign comes from the routine's table loads
        # when they agree (tricore_refs.routine_cells); otherwise the smoother reading.
        views = tuple(v for v in VIEWS if v[1] == w and (w == 1 or v[2] == 'little'))
        if call.cell_signed is not None:
            views = tuple(v for v in views if (v[0][0] == 's') == call.cell_signed)
        else:
            # The routine does not show the sign: the reading without wrapping neighbours
            # (precision.preferred_sign) instead of the smoother one (1.21.0).
            pick = preferred_sign(data[z:z + rows * call.x_axis.count * w], rows, call.x_axis.count, w, 'little')
            if pick is not None:
                views = tuple(v for v in views if v[0][0] == pick) or views
        f = _axis_fit(data, z, rows, call.x_axis.count, end, views)
        cost, dtype = (f[0], f[3]) if f else (1., ('s' if call.cell_signed else 'u') + ('8' if w == 1 else '16'))
        proposals.append((ANCHOR_SCORE + 2.4 - cost, z, rows, call.x_axis.count, dtype, 'little', w,
                          (call.x_axis, call.y_axis)))
    # (score, offset, rows, cols, dtype, endian, width, (x_axis, y_axis) | None)
    for a, b in zip(anchors, anchors[1:] + [end]):
        if cancelled and cancelled():
            return []
        if a in pointed or a in calls:
            continue
        if with_inline and a in refs and a not in descriptors:
            records = inline_records(data, a, end)
            if records:
                cost, z, r, c, w, endian, dtype, x_axis, y_axis = min(records, key=lambda o: o[0])
                proposals.append((ANCHOR_SCORE + 2.2 - cost, z, r, c, dtype, endian, w, (x_axis, y_axis)))
                inline_starts.add(z)
                continue
        if a in generic_only and cpu.family in ANCHORING_FAMILIES:
            # 32-bit absolute operands name exact starts: fit the table there.
            f = anchored_fit(data, a, b) if b - a >= 16 and not in_axis(a) else None
            if f:
                cost, r, c, w, endian, dtype = f
                proposals.append((ANCHOR_SCORE + 1 - cost, a, r, c, dtype, endian, w, None))
                generic_confirmed.add(a)
            curve = gap_curve(data, a, b)
            if curve:
                cost, n, w, endian, dtype = curve
                proposals.append((ANCHOR_SCORE + .5 - cost / 2, a, 1, n, dtype, endian, w, None))
                generic_confirmed.add(a)
            continue
        if in_axis(a) or a in generic_only:
            continue    # other-CPU references only confirm data-found tables (below)
        if a in descriptors:
            # Lookup call names the axis data: X fixes the columns; the rows come
            # from the following axis or the data, whichever reads smoother.
            x_axis, y_axis = descriptors[a]
            options = []
            if y_axis:
                f = _axis_fit(data, a, y_axis.count, x_axis.count, end)
                if f:
                    cost, w, endian, dtype = f
                    options.append((cost, y_axis.count, w, endian, dtype, (x_axis, y_axis)))
            f = _fixed_cols_fit(data, a, x_axis.count, end)
            if f:
                cost, r, w, endian, dtype = f
                options.append((cost, r, w, endian, dtype, (x_axis, None)))
            if options:
                cost, r, w, endian, dtype, pair = min(options, key=lambda o: o[0])
                proposals.append((ANCHOR_SCORE + 1.8 - cost, a, r, x_axis.count, dtype, endian, w, pair))
                continue
        found = referenced_axes(a, refs, axes_by_header)
        x_axis, y_axis, adjacent = found if found else (None, None, False)
        # Competing readings of one referenced address, strongest evidence first:
        # both axes loaded together > both axes, Y farther away > data fit > curve.
        if y_axis:
            f = _axis_fit(data, a, y_axis.count, x_axis.count, end)
            if f:
                cost, w, endian, dtype = f
                bonus = 2. if adjacent else 1.5
                proposals.append((ANCHOR_SCORE + bonus - cost, a, y_axis.count, x_axis.count, dtype, endian, w,
                                  (x_axis, y_axis)))
                if adjacent:
                    continue
        f = anchored_fit(data, a, b) if b - a >= 16 else None
        if f:
            cost, r, c, w, endian, dtype = f
            # A nearby axis matching the fitted width is still X of this table.
            x_only = (x_axis, None) if x_axis and x_axis.count == c else None
            proposals.append((ANCHOR_SCORE + 1 - cost, a, r, c, dtype, endian, w, x_only))
        if x_axis and not adjacent:
            f = _axis_fit(data, a, 1, x_axis.count, end)
            if f:
                cost, w, endian, dtype = f
                proposals.append((ANCHOR_SCORE + .5 - cost / 2, a, 1, x_axis.count, dtype, endian, w, (x_axis, None)))
        elif with_inline and not x_axis:
            curve = gap_curve(data, a, b)
            if curve:
                cost, n, w, endian, dtype = curve
                proposals.append((ANCHOR_SCORE + .3 - cost / 2, a, 1, n, dtype, endian, w, None))
    # An empty list means "no data-like block": nothing to search, not everything.
    tasks = []
    for lo, hi in ([(start, end)] if regions is None else regions):
        lo, hi = max(lo, start), min(hi, end)
        if hi - lo >= 64:
            # Even start keeps 16-bit views aligned with the image.
            lo -= lo % 2
            tasks += [(data[lo:hi], lo, v) for v in range(len(VIEWS))]
    # One task per region and view on several CPU cores; joined in the same
    # order, so the result equals the sequential run (core/parallel.py).
    parts = ordered_map(_pitch_task, tasks, cancelled=cancelled,
                        parallel=sum(len(t[0]) for t in tasks) >= PARALLEL_MIN_BYTES * len(VIEWS))
    if parts is None:
        return []
    pitched = [c for part in parts for c in part]
    generic_sorted = sorted(generic_only)
    # Objects TriCore code passes to routines one by one (data, axis headers, records):
    # a smooth run across one of them spans several objects and is dropped (1.21.0; MSD80
    # development data: 140 of 161 such pitch readings were confusions or partials, none exact).
    addressed = sorted(set(getattr(calls, 'addressed', ())) - set(anchors))
    for score, off, rows, c, dtype, endian, w in pitched:
        k = bisect.bisect_left(generic_sorted, off - 2)
        if k < len(generic_sorted) and generic_sorted[k] <= off + 2 and generic_sorted[k] % w == 0:
            # A code load of (almost) this start confirms the table and fixes its start.
            off, score = generic_sorted[k], score + 1.
            generic_confirmed.add(off)
        i = bisect.bisect_right(addressed, off)
        if i < len(addressed) and addressed[i] < off + rows * c * w:
            continue
        i = bisect.bisect_right(anchors, off)
        if i < len(anchors) and anchors[i] < off + rows * c * w:
            # A referenced address inside the run usually starts the next table.
            rows = (anchors[i] - off) // (c * w)
            if rows < MIN_ROWS:
                continue
        proposals.append((score, off, rows, c, dtype, endian, w, None))
    if cancelled and cancelled():
        return []
    # Code also references single rows inside tables; a curve reading there must
    # not displace the table, so curves only fill space no 2-D reading claimed.
    proposals.sort(key=lambda p: (p[2] == 1, -p[0]))
    taken, chosen = list(axis_spans), []
    counts = [0, 0]   # 2-D readings, curves: curves come last and get their own budget
    for score, off, rows, c, dtype, endian, w, pair in proposals:
        # Interpolation calls are bounded by the code itself; they must not use up
        # the budget of the smoothness search (MSD80: 4 exact pitch tables lost).
        called = pair is not None and off in calls and pair[0] is calls[off].x_axis
        if not called and counts[rows == 1] >= max_results:
            continue
        stop = off + rows * c * w
        k = bisect.bisect_left(taken, (off, off))
        if (k < len(taken) and taken[k][0] < stop) or (k > 0 and taken[k - 1][1] > off):
            continue
        taken.insert(k, (off, stop))
        referenced = score >= ANCHOR_SCORE
        if called and calls[off].prelookup:
            n = len(calls[off].sites)
            if getattr(calls[off], 'pre_scope', '') == 'function':
                evidence = (f'Interpolationsaufruf im Programmcode (TriCore, Aufrufstellen: {n}) übergibt den '
                            f'Datenstart; Achsen aus den einzigen zwei Achsensuchen derselben Routine vor dem Aufruf '
                            f'(der einzelne Codepfad ist nicht belegt): X @ 0x{pair[0].header:X} '
                            f'({pair[0].count} Punkte), Y @ 0x{pair[1].header:X} ({pair[1].count} Punkte); '
                            f'Zellbreite {w} Byte füllt die Lücke zum nächsten Objekt exakt.')
            else:
                evidence = (f'Interpolationsaufruf im Programmcode (TriCore, Aufrufstellen: {n}) übergibt den Datenstart; '
                            f'Achsen aus den beiden vorangehenden Achsensuchen desselben Codepfads: '
                            f'X @ 0x{pair[0].header:X} ({pair[0].count} Punkte), Y @ 0x{pair[1].header:X} '
                            f'({pair[1].count} Punkte); Zellbreite {w} Byte füllt die Lücke zum nächsten Objekt exakt.')
            evidence += _cell_type_note(calls[off], dtype)
            origin = PRELOOKUP_ORIGIN
        elif called and getattr(calls[off], 'curve', ''):
            # Quality phase 5 (tricore_refs.CODE_CURVES): a curve routine receives the record head.
            n = len(calls[off].sites)
            if calls[off].curve == 'exact':
                evidence = (f'Kennlinienroutine im Programmcode (TriCore, Aufrufstellen: {n}) erhält den Datensatzkopf '
                            f'@ 0x{pair[0].header:X}: Anzahl und {pair[0].count} Stützstellen stehen vor den Werten; '
                            f'Wertebreite {w} Byte: die Werte füllen die Lücke zum nächsten im Programmcode genannten '
                            f'Objekt exakt.')
            else:
                evidence = (f'Kennlinienroutine im Programmcode (TriCore, Aufrufstellen: {n}) erhält den Datensatzkopf '
                            f'@ 0x{pair[0].header:X}: Anzahl und {pair[0].count} Stützstellen stehen vor den Werten; '
                            f'Wertebreite {w} Byte nur aus der Kennlinienroutine abgeleitet (bei ihren anderen Zielen '
                            f'füllen Werte dieser Breite die Lücke zum nächsten genannten Objekt; ungeprüft).')
            evidence += _cell_type_note(calls[off], dtype)
            origin = CURVE_ORIGIN
        elif called and getattr(calls[off], 'pointer', False):
            evidence = (f'Zeigertripel im Programmspeicher @ 0x{calls[off].sites[0]:X} nennt Datenstart und Achsen: '
                        f'X @ 0x{pair[0].header:X} ({pair[0].count} Punkte), Y @ 0x{pair[1].header:X} '
                        f'({pair[1].count} Punkte); Zellbreite {w} Byte aus dem nächsten benannten Objekt.')
            evidence += _cell_type_note(calls[off], dtype)
            origin = POINTER_TRIPLE_ORIGIN
        elif called and calls[off].record:
            n = len(calls[off].sites)
            evidence = (f'Interpolationsaufruf im Programmcode (TriCore, Aufrufstellen: {n}) übergibt einen '
                        f'Datensatzkopf @ 0x{pair[0].header:X}: Anzahl und Stützstellen beider Achsen stehen vor den '
                        f'Daten (X {pair[0].count} Punkte à {pair[0].width} Byte, Y {pair[1].count} Punkte à '
                        f'{pair[1].width} Byte); X/Y-Zuordnung nach Datensatzreihenfolge (ungeprüft)'
                        + (f'; Zellbreite {w} Byte aus den Ladebefehlen der Interpolationsroutine.'
                           if calls[off].cell_width else f'; Zellbreite {w} Byte aus dem nächsten benannten Objekt.'))
            evidence += _cell_type_note(calls[off], dtype)
            origin = RECORD_ORIGIN
        elif called:
            n = len(calls[off].sites)
            evidence = (f'Interpolationsaufruf im Programmcode (TriCore, Aufrufstellen: {n}) '
                        f'übergibt Datenstart und Achsen: X @ 0x{pair[0].header:X} ({pair[0].count} Punkte)'
                        + (f', Y @ 0x{pair[1].header:X} ({pair[1].count} Punkte)' if pair[1] else '')
                        + (f'; Zellbreite {w} Byte aus den Ladebefehlen der Interpolationsroutine.'
                           if calls[off].cell_width else f'; Zellbreite {w} Byte aus dem nächsten benannten Objekt.'))
            evidence += _cell_type_note(calls[off], dtype)
            data_reg, axis_regs = getattr(calls[off], 'registers', (4, (5, 6)))
            if (data_reg, axis_regs) != (4, (5, 6)):
                evidence += (f' Registerbelegung aus dem Aufrufverhalten der Routine abgeleitet: Daten in a{data_reg}, '
                             'Achsköpfe in ' + '/'.join(f'a{r}' for r in axis_regs) + ' (X/Y-Reihenfolge ungeprüft).')
            origin = 'TriCore-Aufruf + Achsen (ungeprüft)'
        elif off in pointed:
            evidence = ('Beschreibungsblock mit Zeigern auf Achsen und Daten (Anzahl X/Y, Datentyp) '
                        f'nennt Start und Größe; X @ 0x{pair[0].offset:X} ({pair[0].count} Punkte), '
                        f'Y @ 0x{pair[1].offset:X} ({pair[1].count} Punkte).')
            origin = 'Zeiger-Beschreibungsblock + Achsen (ungeprüft)'
        elif off in inline_starts and pair:
            evidence = ('Datensatz im Programmcode referenziert; Größe und Achsen aus dem vorangestellten '
                        f'Kopf (Anzahl + Stützstellen) @ 0x{pair[0].header:X}'
                        + (f', {pair[0].count}×{pair[1].count} Punkte.' if pair[1] else f', {pair[0].count} Punkte.'))
            origin = 'Code-Referenz + Kopf mit Achsen (ungeprüft)'
        elif pair and pair[1]:
            evidence = ('Startadresse im Programmcode referenziert; Größe aus den zuvor geladenen Achsen '
                        f'X @ 0x{pair[0].header:X} ({pair[0].count} Punkte) und '
                        f'Y @ 0x{pair[1].header:X} ({pair[1].count} Punkte).')
            origin = 'Code-Referenz + Achsen (ungeprüft)'
        elif pair and rows == 1:
            evidence = ('Startadresse im Programmcode referenziert; Kennlinie mit der zuvor geladenen Achse '
                        f'X @ 0x{pair[0].header:X} ({pair[0].count} Punkte).')
            origin = 'Code-Referenz + Achse (ungeprüft)'
        elif pair:
            evidence = ('Startadresse im Programmcode referenziert; Spaltenzahl passt zur zuvor geladenen Achse '
                        f'X @ 0x{pair[0].header:X}, Zeilenzahl aus Datenwiederholung abgeleitet.')
            origin = 'Code-Referenz + X-Achse (ungeprüft)'
        elif off in generic_confirmed:
            evidence = (f'Startadresse von {cpu.family}-Ladebefehlen referenziert (Speicherbasis '
                        f'0x{cpu.base:04X}, automatisch erkannt; Prozessorfamilie nicht kalibriert); '
                        f'Zeilenabstand {c} Werte aus Datenwiederholung abgeleitet.')
            origin = f'{cpu.family}-Code-Referenz + Zeilenabstand (ungeprüft)'
        else:
            evidence = ('Startadresse im Programmcode referenziert (Seite+Offset-Ladebefehle); '
                        if referenced else '') + f'Zeilenabstand {c} Werte aus Datenwiederholung abgeleitet.'
            origin = 'Code-Referenz + Zeilenabstand (ungeprüft)' if referenced else 'Zeilenabstand-Analyse (ungeprüft)'
        state = getattr(calls[off], 'axis_state', '') if called else ''
        if state:
            evidence += CODE_AXES_NOTE + ', '.join(CODE_AXES_STATES[s] for s in state.split('+')) + '.'
        if called and experimental_code_basis(calls[off], origin):
            evidence = EXPERIMENTAL_CODE_NOTE + evidence
        m = MapDefinition(
            name=f'Strukturkandidat @ 0x{off:08X}', offset=off, rows=rows, cols=c, dtype=dtype, endian=endian,
            source='heuristic', confidence=round(min(.45, .45 * (score - ANCHOR_SCORE if referenced else score / 8)), 3),
            record_layout=(CALL_LAYOUT if called else POINTER_LAYOUT if off in pointed else
                           GENERIC_LAYOUT if off in generic_confirmed else
                           REFERENCE_LAYOUT if referenced else PITCH_LAYOUT),
            label_origin=origin,
            label_evidence=evidence + ' Geometrie-Hypothese, KEIN identifiziertes Kennfeld.',
            notes=evidence)
        sign_proven = called and calls[off].cell_signed is not None
        if not sign_proven:
            m.dtype_alternatives = sign_alternatives(data, off, rows * c, w, dtype, endian)
        if pair:
            m.axes_x = [float(v) for v in pair[0].values]
            m.axes_y = [float(v) for v in pair[1].values] if pair[1] else []
            m.axis_x_offset = pair[0].offset
            m.axis_y_offset = pair[1].offset if pair[1] else None
            # Cell type the axis points were read with (code reference / count head), not the value type.
            m.axis_x_dtype, m.axis_x_type_source = pair[0].dtype, AXIS_TYPE_SOURCE
            if pair[1]:
                m.axis_y_dtype, m.axis_y_type_source = pair[1].dtype, AXIS_TYPE_SOURCE
            hints = [f'X {quantity_hint(pair[0])}'] + ([f'Y {quantity_hint(pair[1])}'] if pair[1] else [])
            m.axes_info = (f'Rohachsen aus Code-Referenz: X @ 0x{pair[0].offset:X}'
                           + (f', Y @ 0x{pair[1].offset:X}' if pair[1] else '')
                           + '; Einheiten und Skalierung ungeprüft. '
                           + ' · '.join(h for h in hints if not h.endswith(' ')))
        chosen.append(m)
        counts[rows == 1] += not called
    return sorted(chosen, key=lambda m: m.offset)
