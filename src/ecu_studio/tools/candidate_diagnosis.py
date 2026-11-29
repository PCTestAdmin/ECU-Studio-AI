"""Why does the scan miss the exact reading of a table? Stage-by-stage diagnosis (1.22 lab, no scan change).

    python -m ecu_studio.tools.candidate_diagnosis --corpus ml/data/open_corpus_v1.json --out DIR [--images 3]

Every stage of ``scan_calibration_candidates`` is observed (record scan, grid scanners, structure scan, data-block
filter, contradiction filter, ranking with its rejection reasons, line/curve/load refutation, region classes). For
every table of a generated image the first stage that holds its exact reading (start, rows x cols in either order,
cell width) and the stage that drops it are recorded. Tables whose exact reading never appears are classified by the
nearest candidate of any stage: start, geometry, width, byte order, or no candidate in the area at all. Layout
attributes (count header in front, axes stored, twin neighbour) come from the generator's truth.

Real test tables come from the open corpus, their surroundings from ``synth_maps``. No private data.
"""
from __future__ import annotations
import argparse
import collections
import json
from pathlib import Path
from unittest import mock
import numpy as np

from ecu_studio.tools import synth_maps as S

STAGES = ('records', 'grid', 'structures', 'data_blocks', 'contradicted', 'ranked', 'after_lines', 'final')


def _key(m):
    return m.offset, frozenset((m.rows, m.cols)), m.width


def observe(buf: bytes) -> tuple[dict, dict, list]:
    """Run the real scan and capture the candidates after each stage."""
    from ecu_studio.core import scoped_scan as ss
    from ecu_studio.core.model import BinaryImage
    got = collections.defaultdict(list)
    diag = {}

    def wrap(name, fn, stage):
        def inner(*a, **k):
            out = fn(*a, **k)
            got[stage].extend(out)
            return out
        return mock.patch.object(ss, name, inner)

    orig_contra, orig_rank, orig_refuted = ss._contradicted_patterns, ss.rank_candidates, ss.refuted_by_curve_heads

    def contra(cands):
        got['data_blocks'] = list(cands)
        out = orig_contra(cands)
        got['contradicted'] = list(out)
        return out

    def rank(image, cands, **k):
        out = orig_rank(image, cands, **k)
        got['ranked'] = list(out)
        return out

    def refuted(kept, curves):
        got['after_lines'] = list(kept)
        return orig_refuted(kept, curves)

    patches = [wrap('scan_axis_records', ss.scan_axis_records, 'records'),
               wrap('discover_maps', ss.discover_maps, 'grid'), wrap('scan_u8', ss.scan_u8, 'grid'),
               wrap('scan_s16', ss.scan_s16, 'grid'), wrap('scan_32', ss.scan_32, 'grid'),
               wrap('scan_structures', ss.scan_structures, 'structures'),
               mock.patch.object(ss, '_contradicted_patterns', contra), mock.patch.object(ss, 'rank_candidates', rank),
               mock.patch.object(ss, 'refuted_by_curve_heads', refuted)]
    for p in patches:
        p.start()
    try:
        final = ss.scan_calibration_candidates(BinaryImage(buf), use_definitions=False, diagnostics=diag)
    finally:
        for p in patches:
            p.stop()
    got['final'] = [m for m in final if min(m.rows, m.cols) > 1]
    return got, diag, final


def classify(u: dict, got: dict, diag: dict, truth: list) -> dict:
    w = S.DTYPES[u['dtype']][1]
    key = (u['offset'], frozenset((u['rows'], u['cols'])), w)
    end = u['offset'] + u['rows'] * u['cols'] * w
    present = [s for s in STAGES if any(_key(m) == key for m in got.get(s, []))]
    out = {'dtype': u['dtype'], 'layout': u.get('layout', 'plain'), 'rows': u['rows'], 'cols': u['cols'],
           'present': present}
    if 'final' in present:
        out['cause'] = 'found'
        return out
    if present:
        first_missing = next(s for s in STAGES[STAGES.index(present[0]):] if s not in present)
        out['cause'] = {'data_blocks': 'filtered: outside data blocks', 'contradicted': 'filtered: contradicted pattern',
                        'ranked': 'rejected in ranking', 'after_lines': 'dropped: overlaps a line/axis',
                        'final': 'dropped after ranking (curve/load/region refutation)'}.get(first_missing, 'lost: ' + first_missing)
        if first_missing == 'ranked':
            reasons = [r['reason'] for r in diag.get('rejection_examples', [])
                       if r['offset'] == u['offset'] and {r['rows'], r['cols']} == {u['rows'], u['cols']}]
            out['cause'] += ': ' + (reasons[0] if reasons else 'beyond the result limit or unreported')
        return out
    every = [m for s in STAGES for m in got.get(s, [])]
    near = [m for m in every if m.offset < end and u['offset'] < m.offset + m.length and min(m.rows, m.cols) > 1]
    if not near:
        out['cause'] = 'no candidate in the area'
        return out

    def iou(m):
        inter = min(end, m.offset + m.length) - max(u['offset'], m.offset)
        return inter / (max(end, m.offset + m.length) - min(u['offset'], m.offset))
    best = max(near, key=iou)
    diffs = []
    if best.offset != u['offset']:
        diffs.append('start')
    if {best.rows, best.cols} != {u['rows'], u['cols']}:
        diffs.append('geometry')
    if best.width != w:
        diffs.append('width')
    if best.width == w and w > 1 and best.endian != u['endian']:
        diffs.append('byte order')
    out['cause'] = 'nearest candidate: ' + '+'.join(diffs or ['same reading?'])
    out['nearest'] = {'iou': round(iou(best), 3), 'layout': best.record_layout or 'grid',
                      'rows': best.rows, 'cols': best.cols, 'start_shift_cells': (best.offset - u['offset']) / w}
    if u.get('layout') == 'record' and not any(m.record_layout == 'candidate:nx,ny,x,y,z' and m.offset == u['offset']
                                                for m in every):
        out['record_header_not_recognised'] = True
    return out


def run(corpus_path: Path, images: int, seed: int) -> dict:
    from ecu_studio.tools.hybrid_lab import real_maps, SCANNED_DTYPES
    from ecu_studio.tools.open_corpus import load
    tables = real_maps(load(corpus_path))
    rng = np.random.default_rng(seed)
    rows = []
    for t in tables:
        for _ in range(images):
            buf, truth = S.build_image(rng, [t['norm']], size=8192, synthetic_share=0., dtypes=SCANNED_DTYPES)
            got, diag, _ = observe(buf)
            for u in truth:
                if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3:
                    r = classify(u, got, diag, truth)
                    r['source'] = 'real' if u.get('source') == 'real' else 'synthetic'
                    r['family'] = t['family'] if r['source'] == 'real' else 'synthetic'
                    rows.append(r)
    summary = {}
    for src in ('real', 'synthetic'):
        sel = [r for r in rows if r['source'] == src]
        summary[src] = {
            'tables': len(sel),
            'causes': dict(collections.Counter(r['cause'] for r in sel).most_common()),
            'by_dtype': {d: dict(collections.Counter(r['cause'] == 'found' for r in sel if r['dtype'] == d))
                         for d in sorted({r['dtype'] for r in sel})},
            'by_layout': {lay: dict(collections.Counter(r['cause'] == 'found' for r in sel if r['layout'] == lay))
                          for lay in sorted({r['layout'] for r in sel})},
            'record_header_not_recognised': sum(bool(r.get('record_header_not_recognised')) for r in sel),
            'start_shift_cells': dict(collections.Counter(
                r['nearest']['start_shift_cells'] for r in sel if 'nearest' in r and 'start' in r['cause']).most_common(12)),
            'nearest_layout': dict(collections.Counter(r['nearest']['layout'] for r in sel if 'nearest' in r).most_common())}
    return {'format': 'ecu-studio-candidate-diagnosis/1', 'seed': seed, 'images_per_table': images,
            'summary': summary, 'rows': rows}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--corpus', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--images', type=int, default=3)
    ap.add_argument('--seed', type=int, default=5)
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    rep = run(a.corpus, a.images, a.seed)
    (a.out / 'candidate_diagnosis.json').write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(rep['summary'], indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
