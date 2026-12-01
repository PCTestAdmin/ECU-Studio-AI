"""MapNet reading search (1.22 lab experiment, not part of the scan).

Finding from the hybrid lab: the scanner proposes the exact reading of an open test table only for about a third of
the tables, and when it proposes it, it almost always keeps it. Ranking is not the bottleneck; candidate readings
are. This step looks around a scan candidate *without own evidence* (plain smoothness or row pitch; never record
headers, code references or definitions) for a better reading of the same bytes:

    start within one row (cell steps), columns +-1, rows +-3; same type and byte order

and replaces the candidate only when MapNet scores the best reading at least ``MARGIN`` higher and at least
``MIN_SCORE``, and the new span does not overlap another kept candidate. Margin and minimum are fixed in advance
(not tuned on test data). The replacement is marked in the notes; it never becomes verified, never gets a name and
never bypasses the write check.

    python -m ecu_studio.tools.reading_search --corpus ml/data/open_corpus_v1.json --out DIR [--seed 1]
"""
from __future__ import annotations
import argparse
import collections
import json
import time
import warnings
from pathlib import Path
import numpy as np

from ecu_studio.tools import synth_maps as S
from ecu_studio.tools import hybrid_lab as L

SEARCH_LAYOUTS = ('', 'candidate:row-pitch')
MARGIN = .10
MIN_SCORE = .50
FEATURE_SET = 'struct+ctx+bin'


def readings_around(m, size: int) -> list[dict]:
    w = S.DTYPES[m.dtype][1]
    base = {'offset': m.offset, 'rows': m.rows, 'cols': m.cols, 'dtype': m.dtype, 'endian': m.endian}
    out = [base]
    for c in (m.cols - 1, m.cols, m.cols + 1):
        if c < 3:
            continue
        for k in range(-(c + 1), c + 2):
            for r in range(max(3, m.rows - 3), m.rows + 4):
                it = dict(base, offset=m.offset + k * w, rows=r, cols=c)
                if it != base and 0 <= it['offset'] and it['offset'] + r * c * w <= size and r * c <= 4096:
                    out.append(it)
    return out


class Searcher:
    def __init__(self, model, binarynet):
        self.model, self.binarynet = model, binarynet
        self.stats = collections.Counter()

    def scores(self, buf, tprob, readings) -> np.ndarray:
        rows, keep = [], []
        for i, it in enumerate(readings):
            try:
                a = S.read(buf, **it)
            except ValueError:
                continue
            r = L._row(a, buf, it, '', '', '', 0, '', None, tprob)
            if r is not None:
                rows.append(r)
                keep.append(i)
        s = np.full(len(readings), -1.)
        if rows:
            s[keep] = self.model.predict_proba(L.matrix(rows, FEATURE_SET))[:, 1]
        return s

    def refine(self, buf: bytes, found: list) -> list:
        from ecu_studio.recognition.mapnet import reread
        tprob = L.table_probability(*self.binarynet, buf) if self.binarynet else None
        spans = [(m.offset, m.offset + m.length) for m in found]
        out = []
        for i, m in enumerate(found):
            # issue #32: only unproven, packed data-pattern candidates; verified or definition-backed ones never
            if (m.record_layout not in SEARCH_LAYOUTS or m.dtype not in S.DTYPES or min(m.rows, m.cols) < 3
                    or m.storage_order != 'row-major' or m.equation or m.verified or m.source != 'heuristic'
                    or m.major_stride_bits or m.minor_stride_bits):
                out.append(m)
                continue
            self.stats['searched'] += 1
            readings = readings_around(m, len(buf))
            s = self.scores(buf, tprob, readings)
            best = int(np.argmax(s))
            if best == 0 or s[best] < max(MIN_SCORE, s[0] + MARGIN):
                out.append(m)
                continue
            it = readings[best]
            w = S.DTYPES[m.dtype][1]
            lo, hi = it['offset'], it['offset'] + it['rows'] * it['cols'] * w
            if any(j != i and lo < e and s_ < hi for j, (s_, e) in enumerate(spans)):
                self.stats['blocked_by_overlap'] += 1
                out.append(m)
                continue
            try:
                new = reread(m, dict(it, dtype=m.dtype, endian=m.endian), len(buf),
                             f'Lesart durch MapNet-Suche geändert (vorher {m.rows}×{m.cols} @ 0x{m.offset:X}, '
                             f'Wert {s[0]:.2f} → {s[best]:.2f}); ungeprüft.')
            except ValueError:
                out.append(m)
                continue
            spans[i] = (lo, hi)
            self.stats['replaced'] += 1
            out.append(new)
        return out


def score_found(found, truth) -> collections.Counter:
    from ecu_studio.core.model import MapDefinition
    from ecu_studio.tools.structure_benchmark import score
    ref = [MapDefinition(name='t', offset=u['offset'], rows=u['rows'], cols=u['cols'], dtype=u['dtype'], endian=u['endian'])
           for u in truth if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3]
    areas = [m for m in found if min(m.rows, m.cols) > 1]
    sc = score(areas, ref)
    real = [u for u in truth if u.get('source') == 'real']
    real_exact = sum(any(m.offset == u['offset'] and {m.rows, m.cols} == {u['rows'], u['cols']}
                         and m.width == S.DTYPES[u['dtype']][1] for m in areas) for u in real)
    return collections.Counter({'reference': len(ref), 'candidates': len(areas), 'matched': round(sc['precision'] * len(areas)),
                                'found_reference': round(sc['recall'] * len(ref)), 'exact': sc['exact_layouts'],
                                'real_tables': len(real), 'real_exact': real_exact})


def run(corpus_path: Path, seed: int, images_per_table: int = 3) -> dict:
    from ecu_studio.core.model import BinaryImage
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    from ecu_studio.tools.open_corpus import load
    t0 = time.perf_counter()
    tables = L.real_maps(load(corpus_path))
    bn = L.train_binarynet(seed, quick=False)
    binarynet = (bn['selected'], bn['_models'][bn['selected']])
    rng = np.random.default_rng(seed)
    examples = {t['id']: L.image_examples([t], rng, 4, None, binarynet) for t in tables}
    syn_rng = np.random.default_rng(seed + 7)
    totals = {'shipped': collections.Counter(), 'shipped+reading_search': collections.Counter()}
    stats = collections.Counter()
    det_rng = np.random.default_rng(seed + 99)
    for fold in sorted({t['fold'] for t in tables}):
        train_tables = [t for t in tables if t['fold'] != fold]
        train = [r for t in train_tables for r in examples[t['id']]]
        train += [r for r in L.image_examples(train_tables, syn_rng, 1, None, binarynet, synthetic_positives=3)
                  if r['fold'] == 'synthetic']
        factory, fs = L.fitted(seed)['mapnet_bin_gbm']
        assert fs == FEATURE_SET
        model = factory().fit(L.matrix(train, fs), np.asarray([r['y'] for r in train]))
        searcher = Searcher(model, binarynet)
        for t in (t for t in tables if t['fold'] == fold):
            for _ in range(images_per_table):
                buf, truth = S.build_image(det_rng, [t['norm']], size=8192, synthetic_share=0., dtypes=L.SCANNED_DTYPES)
                found = scan_calibration_candidates(BinaryImage(buf), use_definitions=False)
                totals['shipped'].update(score_found(found, truth))
                totals['shipped+reading_search'].update(score_found(searcher.refine(buf, found), truth))
        stats.update(searcher.stats)
        print(f'[{time.strftime("%H:%M:%S")}] fold {fold} done {dict(searcher.stats)}', flush=True)
    return {'format': 'ecu-studio-reading-search/1', 'seed': seed, 'margin': MARGIN, 'min_score': MIN_SCORE,
            'model': 'mapnet_bin_gbm per leave-one-family-out fold (open + synthetic data only)',
            'binarynet': bn['selected'], 'detection': L.detection_summary({k: dict(v) for k, v in totals.items()}),
            'search': dict(stats), 'wall_seconds': round(time.perf_counter() - t0, 1)}


def main(argv=None):
    warnings.filterwarnings('ignore', message='.*converge.*')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--corpus', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    rep = run(a.corpus, a.seed)
    (a.out / 'reading_search.json').write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
