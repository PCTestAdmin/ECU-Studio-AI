"""Synthetic calibration images with ground truth and hard negatives (1.22 development, never shipped data).

Synthetic data complements real (open) tables; it never replaces an independent test. Everything here is generated
from documented geometric processes or from tables of the open corpus the caller passes in (already split by role,
so a test table never appears in a training image).

Pieces:
  * ``surface`` / ``axis`` / ``curve``: realistic shapes (ramps, saturation, ridges, bowls, plateaus, steps,
    quantisation, repeated axis points), any size from 3 x 3 to 24 x 24.
  * ``build_image``: a byte image laid out like a calibration area - plain tables, count-prefixed records
    (nx, ny, axis x, axis y, values), tables before their axes, curves, padding, text, adjacent tables without gap,
    and **synthetic** code-like blocks. Returns the bytes and the exact truth (offset, rows, cols, dtype, endian).
  * ``build_image_b``: the same kind of image under different placement rules (test of generator dependence).
  * ``alternatives``: wrong readings of the same bytes - the failure modes of a scan: width +-1, start +-1 byte /
    one cell / one row, other byte order, other type, rows and columns swapped, half a table, two tables merged,
    an axis read as a table, code read as a table.
  * ``mine_hard``: the negatives a model scores highest (hard negative mining).

Code-like blocks are synthetic instruction streams (opcode vocabulary, register fields, pointer words); they are no
real instruction set and results against them are synthetic-domain only.
"""
from __future__ import annotations
import struct
import numpy as np

DTYPES = {'u8': ('B', 1), 's8': ('b', 1), 'u16': ('H', 2), 's16': ('h', 2), 'u32': ('I', 4), 'f32': ('f', 4)}
SURFACES = ('ramp', 'saturating', 'ridge', 'bowl', 'plateau', 'steps', 'lambda', 'torque')
NEGATIVE_KINDS = ('width+1', 'width-1', 'start+1byte', 'start-1byte', 'start+1cell', 'start-1row', 'endian',
                  'dtype', 'swap-dims', 'half', 'merged', 'axis-as-map', 'code-as-map')


# ---------------------------------------------------------------- shapes

def surface(rng, rows: int, cols: int, family: str | None = None) -> np.ndarray:
    """Values in [0, 1], smooth along both axes like engine maps (load x speed)."""
    family = family or str(rng.choice(SURFACES))
    y, x = np.meshgrid(np.linspace(0, 1, rows), np.linspace(0, 1, cols), indexing='ij')
    x = x ** rng.uniform(.6, 1.6)                 # axes are rarely equidistant in the table's own units
    y = y ** rng.uniform(.6, 1.6)
    a, b = rng.uniform(.2, 1.), rng.uniform(.2, 1.)
    if family == 'ramp':
        z = a * x + b * y + rng.uniform(-.5, .5) * x * y
    elif family == 'saturating':
        z = (1 - np.exp(-rng.uniform(1.5, 6) * x)) * (.3 + .7 * y ** rng.uniform(.5, 2))
    elif family == 'ridge':                        # ignition-like: rises with speed, falls with load, ridge
        z = a * x - b * y + .4 * np.exp(-((x - rng.uniform(.3, .7)) ** 2) / .05)
    elif family == 'bowl':                         # volumetric efficiency hill
        cx, cy = rng.uniform(.3, .8), rng.uniform(.4, .9)
        z = 1 - ((x - cx) ** 2 * rng.uniform(.8, 3) + (y - cy) ** 2 * rng.uniform(.8, 3))
    elif family == 'plateau':
        z = np.clip(a * x + b * y, rng.uniform(.1, .4), rng.uniform(.6, .95))
    elif family == 'steps':                         # piecewise linear in one axis, linear in the other
        knots = np.sort(rng.uniform(0, 1, 3))
        z = np.interp(x, [0, *knots, 1], np.sort(rng.uniform(0, 1, 5))) + .3 * y
    elif family == 'lambda':                        # mostly flat, enrichment corner
        z = .5 + .5 * np.clip((x - .6) * 2, 0, 1) * np.clip((y - .5) * 2, 0, 1)
        z = z + rng.uniform(0, .05) * x
    else:                                           # torque-like: monotone, concave in both axes
        z = np.sqrt(x + .05) * (.2 + .8 * y) ** rng.uniform(.5, 1.)
    if rng.random() < .3:                           # repeated breakpoint: two identical neighbouring rows/columns
        if rows > 3 and rng.random() < .5:
            k = int(rng.integers(1, rows))
            z[k] = z[k - 1]
        elif cols > 3:
            k = int(rng.integers(1, cols))
            z[:, k] = z[:, k - 1]
    z = z + rng.normal(0, rng.uniform(0, .01), z.shape)
    span = float(np.ptp(z)) or 1.
    return (z - z.min()) / span


def axis(rng, n: int) -> np.ndarray:
    """Strictly increasing breakpoints in [0, 1]; sometimes the last points repeat (padded axis)."""
    steps = rng.uniform(.3, 1.5, n) ** rng.uniform(1, 2)
    v = np.cumsum(steps)
    v = (v - v[0]) / ((v[-1] - v[0]) or 1.)
    if n > 4 and rng.random() < .15:
        v[-2:] = v[-3]
    return v


def curve(rng, n: int) -> np.ndarray:
    x = np.linspace(0, 1, n)
    kind = rng.integers(0, 3)
    z = x ** rng.uniform(.4, 2.5) if kind == 0 else 1 - x ** rng.uniform(.4, 2.5) if kind == 1 else \
        np.exp(-((x - rng.uniform(.2, .8)) ** 2) / rng.uniform(.02, .2))
    return (z - z.min()) / (np.ptp(z) or 1.)


# ---------------------------------------------------------------- encoding

def quantise(values01: np.ndarray, dtype: str, rng) -> np.ndarray:
    """Raw cell values of a normalised table for a storage type (scaled, offset, never the full range)."""
    lo, span = {'u8': (0, 255), 's8': (-128, 255), 'u16': (0, 65535), 's16': (-32768, 65535),
                'u32': (0, 2 ** 24), 'f32': (-500., 5000.)}[dtype]
    use = span * rng.uniform(.15, .95)
    base = lo + rng.uniform(0, span - use)
    raw = base + values01 * use
    return raw if dtype == 'f32' else np.rint(raw)


def pack(raw: np.ndarray, dtype: str, endian: str) -> bytes:
    code, _ = DTYPES[dtype]
    return struct.pack(('>' if endian == 'big' else '<') + code * raw.size, *(
        [float(v) for v in raw.ravel()] if dtype == 'f32' else [int(v) for v in raw.ravel()]))


def read(buf: bytes, offset: int, rows: int, cols: int, dtype: str, endian: str) -> np.ndarray:
    """Values of an interpretation; raises ValueError outside the buffer."""
    code, size = DTYPES[dtype]
    n = rows * cols
    if offset < 0 or offset + n * size > len(buf) or rows < 1 or cols < 1:
        raise ValueError('outside the image')
    a = np.asarray(struct.unpack_from(('>' if endian == 'big' else '<') + code * n, buf, offset), dtype=float)
    if not np.isfinite(a).all():
        raise ValueError('non-finite values')
    return a.reshape(rows, cols)


def code_like(rng, n: int) -> bytes:
    """Synthetic code-like bytes: opcode vocabulary with register/immediate fields, absolute pointers, calls."""
    ops16 = rng.integers(0, 65536, 24)
    out = bytearray()
    base_ptr = int(rng.choice([0x80000000, 0xA0000000, 0xD0000000, 0x00080000]))
    while len(out) < n:
        r = rng.random()
        if r < .55:                                  # 16-bit op: fixed high nibble pattern, register fields
            op = int(ops16[rng.integers(0, len(ops16))]) & 0xF0F0 | int(rng.integers(0, 16)) << 8 | int(rng.integers(0, 16))
            out += struct.pack('<H', op)
        elif r < .85:                                # 32-bit op with an immediate
            out += struct.pack('<HH', int(ops16[rng.integers(0, len(ops16))]), int(rng.integers(0, 65536)))
        else:                                        # absolute address / call target
            out += struct.pack('<I', base_ptr + int(rng.integers(0, 0x40000)) * 2)
    return bytes(out[:n])


# ---------------------------------------------------------------- images

def build_image(rng, tables01: list[np.ndarray] | None = None, *, size: int = 16384, synthetic_share: float = .5,
                dtypes=('u8', 'u16', 'u16', 's16', 'u32', 'f32'), endian: str | None = None) -> tuple[bytes, list[dict]]:
    """A calibration-like image. ``tables01`` are normalised real tables (one role only); the rest is generated.

    Truth entries: kind ('map' | 'axis' | 'curve' | 'code'), offset, rows, cols, dtype, endian, layout, source
    ('real:<index>' or 'synthetic'), and for maps the offsets of their axes when stored.
    """
    endian = endian or str(rng.choice(['big', 'little']))
    pool = list(tables01 or [])
    rng.shuffle(pool)
    buf, truth = bytearray(), []

    def align(k):
        while len(buf) % k:
            buf.append(int(rng.choice([0x00, 0xFF])))

    def put(kind, raw, dtype, rows, cols, **extra):
        align(DTYPES[dtype][1])
        truth.append({'kind': kind, 'offset': len(buf), 'rows': rows, 'cols': cols, 'dtype': dtype,
                      'endian': endian, **extra})
        buf.extend(pack(raw, dtype, endian))

    while len(buf) < size:
        r = rng.random()
        if r < .55:                                    # a 2D table, real or synthetic
            if pool and rng.random() >= synthetic_share:
                z, source = pool.pop(), 'real'
            else:
                rows, cols = int(rng.integers(3, 25)), int(rng.integers(3, 25))
                z, source = surface(rng, rows, cols), 'synthetic'
            rows, cols = z.shape
            dtype = str(rng.choice(dtypes))
            layout = str(rng.choice(['plain', 'record', 'axes-after']))
            ax_dtype = 'u16' if dtype in ('u8', 's8', 'u16', 's16') else dtype
            ax, ay = quantise(axis(rng, cols), ax_dtype, rng), quantise(axis(rng, rows), ax_dtype, rng)
            if layout == 'record':                     # count header + axes before the values
                put('header', np.asarray([cols, rows]), 'u16', 1, 2)
                put('axis', ax, ax_dtype, 1, cols, axis_of=len(truth) + 2)
                put('axis', ay, ax_dtype, 1, rows, axis_of=len(truth) + 1)
                put('map', quantise(z, dtype, rng), dtype, rows, cols, layout=layout, source=source)
            else:
                put('map', quantise(z, dtype, rng), dtype, rows, cols, layout=layout, source=source)
                if layout == 'axes-after':
                    put('axis', ax, ax_dtype, 1, cols)
                    put('axis', ay, ax_dtype, 1, rows)
                elif rng.random() < .3:                 # twin table without gap (bank 1 / bank 2): merge risk
                    twin = surface(rng, int(rng.integers(3, 25)), cols)
                    put('map', quantise(twin, dtype, rng), dtype, twin.shape[0], cols, layout='twin', source='synthetic')
            if rng.random() < .3:                       # padding between records
                buf.extend(bytes([int(rng.choice([0, 0xFF]))]) * int(rng.integers(1, 32)))
        elif r < .7:
            n = int(rng.integers(4, 33))
            dtype = str(rng.choice(['u8', 'u16', 's16']))
            put('axis', quantise(axis(rng, n), 'u16', rng), 'u16', 1, n)
            put('curve', quantise(curve(rng, n), dtype, rng), dtype, 1, n)
        elif r < .85:
            n = int(rng.integers(256, 2048))
            truth.append({'kind': 'code', 'offset': len(buf), 'rows': 1, 'cols': n, 'dtype': 'u8', 'endian': endian})
            buf.extend(code_like(rng, n))
        elif r < .93:
            n = int(rng.integers(16, 256))
            truth.append({'kind': 'fill', 'offset': len(buf), 'rows': 1, 'cols': n, 'dtype': 'u8', 'endian': endian})
            buf.extend(bytes([int(rng.choice([0, 0xFF]))]) * n)
        else:
            text = b''.join(bytes(rng.choice(list(b'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_ .-'), int(rng.integers(4, 16))))
                            + b'\x00' for _ in range(int(rng.integers(2, 12))))
            truth.append({'kind': 'text', 'offset': len(buf), 'rows': 1, 'cols': len(text), 'dtype': 'u8', 'endian': endian})
            buf.extend(text)
    return bytes(buf), truth


# ---------------------------------------------------------------- layout B (independent placement rules)

LAYOUTS_B = ('plain', 'record-u8', 'record-rows-first', 'counts-after-axes', 'axes-y-first', 'packed', 'curve-after')


def build_image_b(rng, tables01: list[np.ndarray] | None = None, *, size: int = 16384, synthetic_share: float = .5,
                  dtypes=('u8', 'u16', 'u16', 's16'), endian: str | None = None) -> tuple[bytes, list[dict]]:
    """A second, independently ruled image generator to test whether a model learned ``build_image``'s habits.

    Differences to ``build_image``: no 0x00/0xFF alignment padding (gaps are filled with scalar constants), counts
    as u8 or rows-first, counts after the axes, y axis before x axis, packed series of two or three tables with the
    same column count, curves directly after a table, typical OEM sizes (8, 12, 16, 20 and odd sizes), scalar blocks
    between records, and no text. Truth entries have the same keys as in ``build_image``.
    """
    endian = endian or str(rng.choice(['big', 'little']))
    pool = list(tables01 or [])
    rng.shuffle(pool)
    buf, truth = bytearray(), []

    def scalars(n_bytes):                               # calibration constants instead of fill bytes
        if n_bytes <= 0:
            return
        vals = rng.integers(1, 4000, (n_bytes + 1) // 2)
        buf.extend(pack(vals.astype(float), 'u16', endian)[:n_bytes])

    def align(k):
        scalars((-len(buf)) % k)

    def put(kind, raw, dtype, rows, cols, **extra):
        align(DTYPES[dtype][1])
        truth.append({'kind': kind, 'offset': len(buf), 'rows': rows, 'cols': cols, 'dtype': dtype,
                      'endian': endian, **extra})
        buf.extend(pack(raw, dtype, endian))

    def dims():
        common = (8, 12, 16, 16, 20, 10, 6)
        pick = lambda: int(rng.choice(common)) if rng.random() < .6 else int(rng.integers(3, 23))
        return pick(), pick()

    def table():
        if pool and rng.random() >= synthetic_share:
            return pool.pop(), 'real'
        rows, cols = dims()
        return surface(rng, rows, cols), 'synthetic'

    while len(buf) < size:
        r = rng.random()
        if r < .6:
            z, source = table()
            rows, cols = z.shape
            dtype = str(rng.choice(dtypes))
            layout = str(rng.choice(LAYOUTS_B))
            ax_dtype = str(rng.choice(['u16', 'u16', 'u8'])) if dtype in ('u8', 's8') else 'u16'
            ax, ay = quantise(axis(rng, cols), ax_dtype, rng), quantise(axis(rng, rows), ax_dtype, rng)
            if layout == 'record-u8':
                put('header', np.asarray([cols, rows]), 'u8', 1, 2)
                put('axis', ax, ax_dtype, 1, cols)
                put('axis', ay, ax_dtype, 1, rows)
            elif layout == 'record-rows-first':
                put('header', np.asarray([rows, cols]), 'u16', 1, 2)
                put('axis', ay, ax_dtype, 1, rows)
                put('axis', ax, ax_dtype, 1, cols)
            elif layout == 'counts-after-axes':
                put('axis', ax, ax_dtype, 1, cols)
                put('axis', ay, ax_dtype, 1, rows)
                put('header', np.asarray([cols, rows]), 'u16', 1, 2)
            elif layout == 'axes-y-first':
                put('axis', ay, ax_dtype, 1, rows)
                put('axis', ax, ax_dtype, 1, cols)
            put('map', quantise(z, dtype, rng), dtype, rows, cols, layout=layout, source=source)
            if layout == 'packed':                       # series of tables with the same column count, no gap
                for _ in range(int(rng.integers(1, 3))):
                    twin = surface(rng, int(rng.choice((4, 6, 8, 12, 16))), cols)
                    put('map', quantise(twin, dtype, rng), dtype, twin.shape[0], cols, layout='packed', source='synthetic')
            elif layout == 'curve-after':
                n = int(rng.integers(6, 17))
                put('curve', quantise(curve(rng, n), dtype, rng), dtype, 1, n)
            if rng.random() < .4:
                scalars(int(rng.integers(2, 24)))
        elif r < .75:                                   # curve with axis behind it
            n = int(rng.integers(4, 25))
            dtype = str(rng.choice(['u8', 'u16', 's16']))
            put('curve', quantise(curve(rng, n), dtype, rng), dtype, 1, n)
            put('axis', quantise(axis(rng, n), 'u16', rng), 'u16', 1, n)
        elif r < .9:
            n = int(rng.integers(256, 2048))
            truth.append({'kind': 'code', 'offset': len(buf), 'rows': 1, 'cols': n, 'dtype': 'u8', 'endian': endian})
            buf.extend(code_like(rng, n))
        else:
            scalars(int(rng.integers(16, 128)))
    return bytes(buf), truth


# ---------------------------------------------------------------- wrong readings

def interpretation(t: dict, **change) -> dict:
    return {k: t[k] for k in ('offset', 'rows', 'cols', 'dtype', 'endian')} | change


def alternatives(buf: bytes, t: dict, truth: list[dict], rng) -> list[tuple[str, dict]]:
    """Wrong readings of the bytes of map ``t`` (only those that fit into the image)."""
    o, r, c, d, e = t['offset'], t['rows'], t['cols'], t['dtype'], t['endian']
    size = DTYPES[d][1]
    out = [('width+1', interpretation(t, cols=c + 1)), ('start+1byte', interpretation(t, offset=o + 1)),
           ('start-1byte', interpretation(t, offset=o - 1)), ('start+1cell', interpretation(t, offset=o + size)),
           ('start-1row', interpretation(t, offset=o - c * size))]
    if c > 3:
        out.append(('width-1', interpretation(t, cols=c - 1)))
    if size > 1 and d != 'f32':
        out.append(('endian', interpretation(t, endian='little' if e == 'big' else 'big')))
    other = {'u8': 'u16', 's8': 'u16', 'u16': 'u8', 's16': 'u8', 'u32': 'u16', 'f32': 'u32'}[d]
    k = DTYPES[d][1] / DTYPES[other][1]
    if float(c * k).is_integer() and c * k >= 3:
        out.append(('dtype', interpretation(t, dtype=other, cols=int(c * k))))
    if r != c:
        out.append(('swap-dims', interpretation(t, rows=c, cols=r)))
    if r >= 6:
        out.append(('half', interpretation(t, rows=r // 2)))
    nxt = next((u for u in truth if u['kind'] == 'map' and u['offset'] == o + r * c * size and u['cols'] == c
                and u['dtype'] == d), None)
    if nxt is not None:
        out.append(('merged', interpretation(t, rows=r + nxt['rows'])))
    axes = [u for u in truth if u['kind'] == 'axis' and u['cols'] >= 9]
    if axes:
        u = axes[int(rng.integers(0, len(axes)))]
        side = int(np.sqrt(u['cols']))
        out.append(('axis-as-map', interpretation(u, rows=side, cols=u['cols'] // side)))
    code = [u for u in truth if u['kind'] == 'code' and u['cols'] >= r * c * size + 8]
    if code:
        u = code[int(rng.integers(0, len(code)))]
        start = u['offset'] + int(rng.integers(0, u['cols'] - r * c * size)) // size * size
        out.append(('code-as-map', interpretation(t, offset=start)))
    keep = []
    for kind, alt in out:
        try:
            v = read(buf, **alt)
        except (ValueError, struct.error):
            continue
        if min(v.shape) >= 3 and np.isfinite(v).all() and np.abs(v).max() < 1e12:
            keep.append((kind, alt))
    return keep


def mine_hard(scores, rows: list[dict], k: int) -> list[dict]:
    """The ``k`` negatives with the highest score (the model's worst false alarms)."""
    order = np.argsort(-np.asarray(scores, dtype=float))
    return [rows[i] for i in order if rows[i]['y'] == 0][:k]
