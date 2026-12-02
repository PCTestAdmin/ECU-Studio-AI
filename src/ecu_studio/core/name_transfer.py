"""Carry map names and layouts from a defined software version to a sister version.

A definition (XDF/A2L) exists for the source image; the target is a related
software version without one. Both images are aligned by anchors: 32-byte
windows that occur exactly once in each file, kept as a monotone chain. A map
moves by the shift of the nearest anchor and is only proposed when the target
confirms it:

- ``identisch``: the bytes at the new place equal the source bytes,
- ``gleicher Kopf``: a stored header (counts and axes) is equal, values changed,
- ``ähnliche Werte``: same shape, values correlate (>= MIN_CORR),
- ``gleiche Umgebung``: a flat block (zeros, one value) equal at the shifted
  place; only the neighbouring anchors place it - weakest. Both anchors around
  the block must agree on the shift, or the bytes right before or after the
  block (not flat themselves) must be equal at the shifted place (1.21.0).

Independently of the source, ``confirm_by_detection`` marks a proposal whose
target place holds a table the target's own scan found (same start, size, cell
width and byte order; any detection layer, the measured rates in
MEASURED_DETECTED cover all of them). That is a second, independent argument
for the location, not for the name, function, data type or scaling. A detected
table whose axes lie elsewhere than the moved axes does not confirm.

Axes move only where the target bytes confirm them (relocated_axis); otherwise
the source's axis values are not carried over (they would label the target
table with values it may not have) and the proposal says so.

Proposals stay unverified ("transfer-proposed"); nothing is written into the
firmware. Measured against the sister's own definition in tools/name_transfer_benchmark.
"""
from __future__ import annotations
import bisect
from dataclasses import dataclass, replace
import numpy as np
from .model import FORMATS, BinaryImage, MapDefinition
from .axis_groups import relocated_axis

WINDOW = 32
STEP = 16           # source window spacing
MIN_CORR = .95
MIN_DISTINCT_BYTES = 4   # fewer distinct bytes: a flat block, location not provable
FLAT_CONTEXT = 16        # bytes before/after a flat block that confirm its place when anchors disagree
FLAT_NEEDS_PLACE = True  # 1.21.0: MSD80/MEVD17.2 sister versions (development): wrong flat transfers 9 % -> 2 %
# After 1.21.0-rc1: two images whose anchors cover less than this share of the source windows are not sister
# versions; nothing is transferred. Development data (full images, A2L function as reference): sister versions
# 1.8 ... 80 % anchored windows, other ECU families 0.03 / 0.04 % (54 / 75 anchors, mostly flat blocks) with
# 24 of 24 evaluable function assignments wrong. Two weakly related MSD80 pairs (0.01 / 0.05 %) lose 44 right
# assignments (0 wrong, 257 not evaluable).
MIN_ANCHOR_SHARE = .005
UNRELATED = ('Die Dateien sind keine Schwesterstände: nur {0} gemeinsame Anker ({1:.2%} der Fenster, '
             'nötig {2:.1%}). Es wird nichts übertragen.')


def _same_context(src: bytes, dst: bytes, s: int, t: int, n: int) -> bool:
    """Non-flat bytes directly before or after a block are equal in both images."""
    for a0, b0 in ((s - FLAT_CONTEXT, t - FLAT_CONTEXT), (s + n, t + n)):
        if a0 < 0 or b0 < 0:
            continue
        a, b = src[a0:a0 + FLAT_CONTEXT], dst[b0:b0 + FLAT_CONTEXT]
        if len(a) == FLAT_CONTEXT and a == b and len(set(a)) > 1:
            return True
    return False
EVIDENCE = ('identisch', 'gleicher Kopf', 'ähnliche Werte', 'gleiche Umgebung')


@dataclass
class Transfer:
    source: MapDefinition
    target: MapDefinition
    evidence: str
    shift: int
    detected_in_target: bool = False
    axes_dropped: tuple = ()          # 'X'/'Y': source axis not found at the moved place, values not carried over
    detection_conflict: str = ''      # target detection: same table, other axes


class Transfers(list):
    """Result of transfer_names; ``refused`` says why nothing was transferred (empty if not refused)."""
    refused: str = ''


def _refused(text: str) -> Transfers:
    out = Transfers()
    out.refused = text
    return out


def _informative(w: bytes) -> bool:
    return len(set(w)) >= 6        # erased/constant/padding windows are not unique evidence


def anchors(source: bytes, target: bytes) -> list[tuple[int, int]]:
    """Monotone chain of (source offset, target offset) of windows unique in both images."""
    tpos: dict[bytes, int] = {}
    dup = set()
    for t in range(0, len(target) - WINDOW + 1, 2):
        w = target[t:t + WINDOW]
        if w in tpos:
            dup.add(w)
        else:
            tpos[w] = t
    seen: dict[bytes, int] = {}
    sdup = set()
    for s in range(0, len(source) - WINDOW + 1, STEP):
        w = source[s:s + WINDOW]
        if w in seen:
            sdup.add(w)
        seen[w] = s
    pairs = sorted((s, tpos[w]) for w, s in seen.items()
                   if w not in sdup and w in tpos and w not in dup and _informative(w))
    # Longest chain increasing in both offsets (blocks keep their order between versions).
    tails, prev, idx = [], [-1] * len(pairs), []
    for i, (_, t) in enumerate(pairs):
        k = bisect.bisect_left(tails, t)
        if k == len(tails):
            tails.append(t); idx.append(i)
        else:
            tails[k] = t; idx[k] = i
        prev[i] = idx[k - 1] if k else -1
    chain, i = [], idx[-1] if idx else -1
    while i >= 0:
        chain.append(pairs[i]); i = prev[i]
    return chain[::-1]


def _header_span(m: MapDefinition) -> int:
    """Bytes of a stored header in front of the values (0 if none known)."""
    if m.candidate_region_start is not None and m.candidate_region_start < m.offset:
        return m.offset - m.candidate_region_start
    return 0


def transfer_names(source: BinaryImage, target: BinaryImage, maps: list[MapDefinition], *,
                   cancelled=None) -> list[Transfer]:
    src, dst = source.read(0, source.size), target.read(0, target.size)
    chain = anchors(src, dst)
    windows = max(1, (len(src) - WINDOW) // STEP + 1)
    if not chain or len(chain) < MIN_ANCHOR_SHARE * windows:
        return _refused(UNRELATED.format(len(chain), len(chain) / windows, MIN_ANCHOR_SHARE))
    starts = [s for s, _ in chain]
    out = Transfers()
    for m in maps:
        if cancelled and cancelled():
            return []
        k = bisect.bisect_right(starts, m.offset) - 1
        options = []
        for j in (k, k + 1):
            if 0 <= j < len(chain):
                options.append(chain[j][1] - chain[j][0])
        best = None
        agree = len(set(options)) == 1
        for shift in dict.fromkeys(options):
            t = m.offset + shift
            if t < 0 or t + m.length > len(dst):
                continue
            a, b = src[m.offset:m.offset + m.length], dst[t:t + m.length]
            if len(set(a)) < MIN_DISTINCT_BYTES:
                # Flat blocks (zeros, one value) match anywhere: only the neighbouring
                # anchors place them - the weakest class. Anchors that disagree mean
                # an insertion near the block: then its own neighbourhood must decide.
                if a == b and (agree or not FLAT_NEEDS_PLACE
                               or _same_context(src, dst, m.offset, t, m.length)):
                    best = best or ('gleiche Umgebung', shift)
                continue
            if a == b:
                best = ('identisch', shift); break
            head = _header_span(m)
            if head and src[m.offset - head:m.offset] == dst[t - head:t]:
                best = best or ('gleicher Kopf', shift); continue
            moved = replace(m, offset=t)
            try:
                x = source.matrix(m).astype(float).ravel(); y = target.matrix(moved).astype(float).ravel()
            except (ValueError, IndexError):
                continue
            if np.ptp(x) > 0 and np.ptp(y) > 0 and np.corrcoef(x, y)[0, 1] >= MIN_CORR:
                if best is None or EVIDENCE.index(best[0]) > EVIDENCE.index('ähnliche Werte'):
                    best = ('ähnliche Werte', shift)
        if best is None:
            continue
        evidence, shift = best
        note = (f'Name aus dem Schwesterstand übernommen ({evidence}, Verschiebung {shift:+d} Byte). '
                'Ungeprüft: Funktion und Skalierung am Zielstand bestätigen.')
        # Axes and a stored header move with the map only where the target confirms them.
        region = m.candidate_region_start
        # Compared with the stated axis cell width (unknown: the widest cell, so more bytes must agree).
        ax = relocated_axis(source, target, m.axis_x_offset, m.cols, shift,
                            FORMATS[m.axis_x_dtype][1] if m.axis_x_dtype in FORMATS else 0, m.axis_x_step)
        ay = relocated_axis(source, target, m.axis_y_offset, m.rows, shift,
                            FORMATS[m.axis_y_dtype][1] if m.axis_y_dtype in FORMATS else 0, m.axis_y_step)
        dropped = tuple(name for name, old, new in (('X', m.axis_x_offset, ax), ('Y', m.axis_y_offset, ay))
                        if old is not None and new is None)
        if dropped:
            note += (' ' + '/'.join(dropped) + '-Achse am Zielort nicht bestätigt (Bytes abweichend): '
                     'Achswerte des Schwesterstands nicht übernommen.')
        # Issue #51: the source's ECU address and external axis names describe the SOURCE file. The target's
        # address mapping is not known here, so its address is unknown; an axis name stays only where the
        # axis itself was confirmed at the target. The source values are kept in the note as provenance.
        refs = {'X': m.axis_x_ref if m.axis_x_offset is not None and ax is not None else '',
                'Y': m.axis_y_ref if m.axis_y_offset is not None and ay is not None else ''}
        origin = []
        if m.ecu_address is not None:
            origin.append(f'ECU-Adresse im Schwesterstand 0x{m.ecu_address:X}')
        for axis, old in (('X', m.axis_x_ref), ('Y', m.axis_y_ref)):
            if old and not refs[axis]:
                origin.append(f'{axis}-Achsobjekt im Schwesterstand „{old}“ (am Zielort nicht bestätigt)')
        if origin:
            note += ' Herkunft: ' + '; '.join(origin) + '.'
        moved = replace(m, offset=m.offset + shift, source='transfer-proposed', verified=False,
                        ecu_address=None, axis_x_ref=refs['X'], axis_y_ref=refs['Y'],
                        candidate_region_start=region + shift if region is not None and region + shift >= 0 else None,
                        axis_x_offset=ax, axis_y_offset=ay,
                        axes_x=[] if 'X' in dropped else m.axes_x, axes_y=[] if 'Y' in dropped else m.axes_y,
                        # a dropped axis has no stored bytes at the target: its cell type goes with it
                        **{f'axis_{k.lower()}_{f}': v for k in dropped
                           for f, v in (('dtype', ''), ('type_source', ''), ('step', 0))},
                        label_origin=f'Namensübertragung · {evidence}', label_evidence=note,
                        notes=(m.notes + ' ' + note).strip())
        out.append(Transfer(m, moved, evidence, shift, axes_dropped=dropped))
    return out


# The share of correct transfers per evidence class was measured only on development data of unclear provenance
# (MED17.1.62, MSD80 sister versions); the numbers stay in docs/VALIDIERUNG_1.19.0.md § 7 as history and are not
# shown as a rate for other files. Evidence classes are listed from strongest to weakest (EVIDENCE).
NOT_VALIDATED = ('Belegarten von stark nach schwach: identisch, gleicher Kopf, ähnliche Werte, gleiche Umgebung. '
                 'Trefferquoten nur an Entwicklungsdaten gemessen, nicht unabhängig validiert.')


def _axes_differ(t: MapDefinition, hit: MapDefinition) -> list[str]:
    """Axes both readings place, at different addresses (orientation-independent)."""
    mine = {o for o in (t.axis_x_offset, t.axis_y_offset) if o is not None}
    theirs = {o for o in (hit.axis_x_offset, hit.axis_y_offset) if o is not None}
    if not mine or not theirs or mine & theirs == mine or mine & theirs == theirs:
        return []
    return [f'0x{o:X}' for o in sorted(theirs - mine)]


def confirm_by_detection(transfers: list[Transfer], detected: list[MapDefinition]) -> int:
    """Flag transfers that land on a table the target's own detection found; returns their number."""
    tables = {(m.offset, tuple(sorted((m.rows, m.cols))), m.width): m for m in detected}
    count = 0
    for tr in transfers:
        t = tr.target
        hit = tables.get((t.offset, tuple(sorted((t.rows, t.cols))), t.width))
        if hit is None or (t.width > 1 and hit.endian != t.endian):
            continue
        other = _axes_differ(t, hit)
        if other:
            tr.detection_conflict = 'Erkennung im Zielstand: dieselbe Tabelle, Achsen aber bei ' + ', '.join(other)
            note = tr.detection_conflict + ' – Achsen prüfen.'
            if note not in t.notes:
                t.notes = (t.notes + ' ' + note).strip()
            continue
        tr.detected_in_target = True
        count += 1
        note = f'Lage unabhängig bestätigt: die Erkennung im Zielstand findet hier dieselbe Tabelle ({hit.label_origin or hit.record_layout}).'
        if note not in t.notes:
            t.notes = (t.notes + ' ' + note).strip()
            t.label_evidence = (t.label_evidence + ' ' + note).strip()
    return count


def definition_maps(path: str, image: BinaryImage) -> list[MapDefinition]:
    """Maps of an XDF/A2L/RomRaider/CSV definition for the image it belongs to."""
    from ecu_studio.tools.structure_benchmark import _reference
    return [m for m in _reference(path, image) if m.rows * m.cols >= 2]
