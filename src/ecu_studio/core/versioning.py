"""Small, local, source-locked revision snapshots with atomic single-undo restore.

Snapshots refer to exact bytes of the *same original image*, not to a similar
ECU file. Patch overlays are stored; no ECU checksum / flashing is performed.
"""
from __future__ import annotations
import bisect
from datetime import datetime, timezone
from dataclasses import dataclass
import hashlib
from typing import Any

from .model import BinaryImage, MapDefinition, map_from_record


@dataclass(frozen=True)
class RevisionPreview:
    label: str
    changed_bytes: int
    changes: tuple[tuple[int, int, int], ...]  # offset, current, requested
    selected_map: str | None = None


def make_snapshot(image: BinaryImage, label: str, note: str = '',
                  maps: list[MapDefinition] | None = None) -> dict:
    """Byte state of the image; with ``maps`` also the definitions of this version."""
    label = label.strip()
    if not label or len(label) > 120:
        raise ValueError('Versionsname muss 1–120 Zeichen lang sein')
    if len(note) > 10_000:
        raise ValueError('Kommentar ist zu lang')
    snap = {
        'schema': 1,
        'label': label,
        'note': note,
        'created_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'original_sha256': image.digest,
        'size': image.size,
        'patches': image.patch_records(),
        'snapshot_sha256': hashlib.sha256(image.materialize()).hexdigest(),
    }
    if maps is not None:
        for m in maps:
            m.validate(image.size)
        snap['maps'] = [m.asdict() for m in maps]
    return snap


def _merged(spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[list[int]] = []
    for lo, hi in spans:
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return [(lo, hi) for lo, hi in out]


def snapshot_maps(image: BinaryImage, snap: dict) -> list[MapDefinition] | None:
    """Definitions stored with a version (None for versions that hold bytes only)."""
    records = snap.get('maps')
    if records is None:
        return None
    if not isinstance(records, list):
        raise ValueError('Ungültige Kennfeldliste im Versionsstand')
    # Read-only history: the stored records are validated through MapDefinition,
    # which carries fields from newer versions through any round-trip unchanged.
    maps = [map_from_record(r, set()) for r in records]
    for m in maps:
        m.validate(image.size)
    return maps


# Fields that describe or rate a definition without changing what is stored where or how it is converted.
ANNOTATION_FIELDS = frozenset({
    'source', 'confidence', 'notes', 'verified', 'label_origin', 'label_evidence', 'type_score', 'type_alternatives',
    'folder', 'favorite', 'evidence_tier', 'calibrated_rate', 'kind', 'function', 'function_source', 'axes_info',
    'dtype_alternatives', 'scaling_source'})


def occupied_spans(m: MapDefinition) -> list[tuple[int, int]]:
    """Byte ranges that hold the cells of a map (issue #52). Packed maps: one range. Padded or strided layouts:
    only the cell bytes, not the gaps between them (the write-protection envelope stays the full span)."""
    if m.length == m.rows * m.cols * m.width:
        return [(m.offset, m.offset + m.length)]
    starts = sorted({m.cell_offset(r, c) for r in range(m.rows) for c in range(m.cols)})
    return _merged([(s, s + m.width) for s in starts])


def _count_in(changed: list[int], spans) -> int:
    return sum(bisect.bisect_left(changed, hi) - bisect.bisect_left(changed, lo) for lo, hi in spans)


def _definition_changes(defs_a: list[MapDefinition], defs_b: list[MapDefinition]) -> dict:
    """Added, removed and modified definitions between two versions (issue #50).

    A definition is matched by its name when the name is unique in both versions, else by name and offset
    when that is unique; definitions that still cannot be matched one-to-one are reported as ambiguous
    instead of being guessed. Modified fields are split into stored-data/conversion fields and annotation."""
    def index(maps):
        by_name, by_key = {}, {}
        for m in maps:
            by_name.setdefault(m.name, []).append(m)
            by_key.setdefault((m.name, m.offset), []).append(m)
        return by_name, by_key
    name_a, key_a = index(defs_a)
    name_b, key_b = index(defs_b)
    pairs, ambiguous = [], set()
    for name in set(name_a) & set(name_b):
        if len(name_a[name]) == 1 and len(name_b[name]) == 1:
            pairs.append((name_a[name][0], name_b[name][0]))
            continue
        offsets = {m.offset for m in name_a[name]} | {m.offset for m in name_b[name]}
        for off in offsets:
            left, right = key_a.get((name, off), []), key_b.get((name, off), [])
            if len(left) == 1 and len(right) == 1:
                pairs.append((left[0], right[0]))
            elif left and right:
                ambiguous.add(name)
    matched_a = {id(x) for x, _ in pairs}
    matched_b = {id(y) for _, y in pairs}
    added = sorted(m.name for m in defs_b if id(m) not in matched_b and m.name not in ambiguous)
    removed = sorted(m.name for m in defs_a if id(m) not in matched_a and m.name not in ambiguous)
    modified, annotated = {}, {}
    for x, y in sorted(pairs, key=lambda p: (p[0].name, p[0].offset)):
        da, db = x.asdict(), y.asdict()
        fields = sorted(k for k in set(da) | set(db) if da.get(k) != db.get(k))
        label = x.name if len(name_a.get(x.name, [])) == 1 else f'{x.name} @ 0x{x.offset:X}'
        data = [f for f in fields if f not in ANNOTATION_FIELDS]
        notes = [f for f in fields if f in ANNOTATION_FIELDS]
        if data:
            modified[label] = data
        if notes:
            annotated[label] = notes
    return {'definitions_added': added, 'definitions_removed': removed, 'definitions_modified': modified,
            'definitions_annotation_changed': annotated, 'definitions_ambiguous': sorted(ambiguous)}


def compare_snapshots(image: BinaryImage, a: dict, b: dict, maps: list[MapDefinition]) -> dict:
    """Two freely chosen versions of one original: changed bytes, maps and definitions (read-only).

    Changed bytes count for a map only where they hold one of its cells; bytes in the padding of strided
    layouts count as outside all maps (issue #52)."""
    bytes_a, bytes_b = validate_snapshot(image, a), validate_snapshot(image, b)
    changed = sorted(pos for pos in set(bytes_a) | set(bytes_b)
                     if bytes_a.get(pos, image.original[pos]) != bytes_b.get(pos, image.original[pos]))
    touched, all_spans = {}, []
    if changed:
        for m in maps:
            if m.offset + m.length <= changed[0] or m.offset > changed[-1]:
                continue
            spans = occupied_spans(m)
            all_spans.extend(spans)
            n = _count_in(changed, spans)
            if n:
                touched[m.name] = touched.get(m.name, 0) + n
    covered = _count_in(changed, _merged(sorted(all_spans)))
    defs_a, defs_b = snapshot_maps(image, a), snapshot_maps(image, b)
    out = {'changed_bytes': len(changed), 'maps_changed': touched, 'bytes_outside_maps': len(changed) - covered}
    if defs_a is None or defs_b is None:
        out.update({k: None for k in ('definitions_added', 'definitions_removed', 'definitions_modified',
                                      'definitions_annotation_changed', 'definitions_ambiguous')})
    else:
        out.update(_definition_changes(defs_a, defs_b))
    return out


def validate_snapshot(image: BinaryImage, snap: dict) -> dict[int, int]:
    if not isinstance(snap, dict) or snap.get('schema') != 1:
        raise ValueError('Ungültige Snapshot-Version')
    if snap.get('original_sha256') != image.digest or snap.get('size') != image.size:
        raise ValueError('Snapshot gehört nicht zum gleichen Original-BIN-Stand (SHA-256/Größe)')
    records = snap.get('patches')
    if not isinstance(records, list) or len(records) > image.size:
        raise ValueError('Ungültige Patch-Liste')
    restored: dict[int, int] = {}
    for pair in records:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError('Ungültiges Patch-Format')
        pos, value = pair
        if type(pos) is not int or type(value) is not int or not (0 <= pos < image.size and 0 <= value <= 255):
            raise ValueError('Ungültiges Patch-Byte')
        if pos in restored:
            raise ValueError('Doppelter Snapshot-Patch')
        if value == image.original[pos]:
            raise ValueError('Snapshot enthält redundantes Patch-Byte')
        restored[pos] = value
    # Compute digest of desired state, if present; protects stored snapshots
    if 'snapshot_sha256' in snap:
        out = bytearray(image.original)
        for pos, byte in restored.items():
            out[pos] = byte
        if hashlib.sha256(out).hexdigest() != snap['snapshot_sha256']:
            raise ValueError('Snapshot-Integrität stimmt nicht (SHA-256)')
    return restored


def plan_restore(image: BinaryImage, snap: dict, selected_map: MapDefinition | None = None) -> RevisionPreview:
    """Non-mutating diff against a snapshot; optionally only selected map bytes.

    Selective restore applies the saved state for the selected range while
    preserving all other bytes, including edits outside known maps.
    """
    overlay = validate_snapshot(image, snap)
    if selected_map is not None:
        selected_map.validate(image.size)
        allowed = {selected_map.cell_offset(r,c)+j for r in range(selected_map.rows)
                   for c in range(selected_map.cols) for j in range(selected_map.width)}
        lo, hi = selected_map.offset, selected_map.offset + selected_map.length
    else:
        lo, hi = 0, image.size
    changed_positions = sorted(pos for pos in set(image._patches) | set(overlay)
                               if lo <= pos < hi and (selected_map is None or pos in allowed))
    changes = tuple((pos, image.byte(pos), overlay.get(pos, image.original[pos]))
                    for pos in changed_positions if image.byte(pos) != overlay.get(pos, image.original[pos]))
    return RevisionPreview(str(snap.get('label', 'Unbenannt')), len(changes), changes,
                           selected_map.name if selected_map else None)


def apply_restore(image: BinaryImage, preview: RevisionPreview, *, approval=None) -> bool:
    """Restore in one undo step; reject stale previews without partial writes."""
    if not preview.changes:
        return False
    last = -1
    for pos, before, after in preview.changes:
        if pos <= last or not 0 <= pos < image.size or image.byte(pos) != before or not 0 <= after <= 255:
            raise ValueError('Vorschau ist veraltet oder inkonsistent – erneut vergleichen')
        last = pos
    return image.commit(preview.changes, label='Version wiederherstellen: '+preview.label, approval=approval)


def validate_snapshot_set(image: BinaryImage, snapshots: Any) -> list[dict]:
    if not isinstance(snapshots, list):
        raise ValueError('Versionsstände müssen als Liste gespeichert sein')
    for snap in snapshots:
        validate_snapshot(image, snap)
        snapshot_maps(image, snap)
        if len(str(snap.get('label', ''))) > 120 or len(str(snap.get('note', ''))) > 10_000:
            raise ValueError('Snapshot-Text zu lang')
    return snapshots
