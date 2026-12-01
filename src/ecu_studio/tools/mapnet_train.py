"""Train and evaluate the experimental MapNet (1.22 lab). Open corpus + synthetic images only; no private data.

    python -m ecu_studio.tools.mapnet_train --corpus ml/data/open_corpus_v1.json --out DIR [--seed 1] [--quick]

Training material per generated image (``synth_maps.build_image``, layout A):
  * the true reading of every table (real open tables and synthetic ones) as positive;
  * the classic wrong readings of the same bytes (``synth_maps.alternatives``);
  * **search negatives**: the readings the cheap stage of ``mapnet.search`` proposes around a disturbed reading
    (start shifted, rows cut, columns +-1) - exactly what the model has to separate at run time.

Evaluation (all numbers are synthetic-domain or open-table numbers):
  * leave-one-family-out over the open tables (models never see the test family's tables, not even in images);
  * generator dependence: train on layout A, test on layout B (``build_image_b``, other placement rules);
  * search recovery: disturbed readings of held-out tables -> does ``search`` return the exact reading?
  * full detection: real scan + search on held-out images (A and B), exact hits won and lost, runtime.
The final model (all open tables) is written as ``mapnet.json`` (format ``ecu-studio-mapnet/1``).
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
import time
from pathlib import Path
import numpy as np

from ecu_studio.recognition import mapnet as M
from ecu_studio.tools import synth_maps as S

SCANNED = ('u8', 'u16', 'u16', 's16')
PARAMS = dict(max_iter=250, learning_rate=.08, max_leaf_nodes=15, min_samples_leaf=20, l2_regularization=1.,
              early_stopping=False)


def disturbed(u: dict, rng) -> list[dict]:
    """Readings a scan typically produces for table ``u`` (see the candidate diagnosis): start off by cells or rows,
    rows cut, columns +-1."""
    size = S.DTYPES[u['dtype']][1]
    it = S.interpretation(u)
    out = []
    for _ in range(3):
        d = dict(it)
        kind = rng.integers(0, 4)
        if kind == 0:
            d['offset'] += int(rng.integers(-2, 3)) * u['cols'] * size or u['cols'] * size
        elif kind == 1:
            d['rows'] = max(3, u['rows'] - int(rng.integers(1, 4)))
        elif kind == 2:
            d['offset'] += int(rng.choice([-1, 1])) * int(rng.integers(1, u['cols'] + 1)) * size
        else:
            d['cols'] = u['cols'] + int(rng.choice([-1, 1]))
        if d['cols'] >= 3 and d != it:
            out.append(d)
    return out


def _fits(buf, it) -> bool:
    return it['offset'] >= 0 and it['rows'] >= 3 and it['cols'] >= 3 and \
        it['offset'] + it['rows'] * it['cols'] * M.CELL[it['dtype']][1] <= len(buf)


def examples(tables, rng, images: int, builder=S.build_image, synthetic_positives: int = 3) -> list[dict]:
    """Feature rows from generated images around ``tables`` (one table per image, its surroundings generated)."""
    out = []
    for t in tables:
        for v in range(images):
            buf, truth = builder(rng, [t['norm']], size=4096, synthetic_share=0., dtypes=SCANNED)
            maps = [u for u in truth if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3]
            real = [u for u in maps if u.get('source') == 'real']
            syn = [u for u in maps if u.get('source') != 'real'][:synthetic_positives]
            for u in real + syn:
                is_real = u.get('source') == 'real'
                group = f'{t["id"]}:{v}' if is_real else f'syn:{t["id"]}:{v}:{u["offset"]}'
                fold = t['fold'] if is_real else 'synthetic'
                true = S.interpretation(u)
                cand = [('true', true, 1)] + [(k, a, 0) for k, a in S.alternatives(buf, u, truth, rng)]
                for d in disturbed(u, rng):
                    if not _fits(buf, d):
                        continue
                    try:
                        cheap, _ = M.cheap_readings(buf, d)
                    except ValueError:
                        continue
                    cand += [('search', rd, int(rd == true)) for _, rd in cheap[:4]]
                    cand.append(('disturbed', d, 0))
                seen = set()
                for kind, it, y in cand:
                    key = tuple(sorted(it.items()))
                    if key in seen or not _fits(buf, it):
                        continue
                    seen.add(key)
                    y = int(it == true)
                    try:
                        x = M.features(buf, it)
                    except ValueError:
                        continue
                    out.append({'x': x, 'y': y, 'kind': 'true' if y else kind, 'group': group, 'fold': fold,
                                'table': t['id'] if is_real else 'synthetic'})
    return out


def fit(rows, seed):
    from sklearn.ensemble import HistGradientBoostingClassifier
    x = np.vstack([r['x'] for r in rows])
    y = np.asarray([r['y'] for r in rows])
    w = np.where(y == 1, (y == 0).sum() / max((y == 1).sum(), 1), 1.)      # balanced, fixed rule
    model = HistGradientBoostingClassifier(random_state=seed, **PARAMS).fit(x, y, sample_weight=w)
    return M.MapNet.from_sklearn(model, {'trained_on': 'open-corpus-v1 + synthetic', 'seed': seed})


def top1(model, rows) -> dict:
    """Per group: is the true reading the best-scored one? Plus false alarms by kind at score >= MIN_SCORE."""
    if not rows:
        return {}
    p = model.predict(np.vstack([r['x'] for r in rows]))
    groups = collections.defaultdict(list)
    for r, s in zip(rows, p):
        groups[r['group']].append((s, r['y'], r['kind']))
    hit = sum(max(g)[1] == 1 for g in groups.values() if any(y for _, y, _ in g))
    n = sum(any(y for _, y, _ in g) for g in groups.values())
    alarms = collections.Counter(k for g in groups.values() for s, y, k in g if not y and s >= M.MIN_SCORE)
    negs = collections.Counter(k for g in groups.values() for s, y, k in g if not y)
    return {'groups': n, 'top1': round(hit / max(n, 1), 3),
            'positives_kept': round(float(np.mean([s >= M.MIN_SCORE for g in groups.values() for s, y, _ in g if y])), 3),
            'false_alarm_rate_by_kind': {k: round(alarms[k] / negs[k], 3) for k in sorted(negs)}}


def recovery(model, tables, rng, images, builder) -> dict:
    """Disturbed readings of held-out tables: how often does ``search`` return exactly the true reading?"""
    from ecu_studio.core.model import MapDefinition
    c = collections.Counter()
    for t in tables:
        for _ in range(images):
            buf, truth = builder(rng, [t['norm']], size=4096, synthetic_share=0., dtypes=SCANNED)
            for u in (u for u in truth if u.get('source') == 'real' and u['kind'] == 'map'):
                true = S.interpretation(u)
                for d in disturbed(u, rng) + [true]:
                    if not _fits(buf, d):
                        continue
                    m = MapDefinition(name='c', offset=d['offset'], rows=d['rows'], cols=d['cols'], dtype=d['dtype'],
                                      endian=d['endian'], record_layout='', source='heuristic')
                    st = {}
                    got = M.search(buf, [m], model, st)[0]
                    res = {'offset': got.offset, 'rows': got.rows, 'cols': got.cols, 'dtype': got.dtype,
                           'endian': got.endian}
                    tag = 'already_true' if d == true else 'disturbed'
                    c[f'{tag}:n'] += 1
                    c[f'{tag}:exact_after'] += res == true
                    c[f'{tag}:changed'] += res != d
                    c[f'{tag}:certain'] += st.get('certain', 0)
    out = {}
    for tag in ('disturbed', 'already_true'):
        n = c[f'{tag}:n']
        out[tag] = {'n': n, 'exact_after': c[f'{tag}:exact_after'], 'changed': c[f'{tag}:changed'],
                    'left_alone_by_cheap_stage': c[f'{tag}:certain']}
    return out


def detection(model, tables, rng, images, builder) -> dict:
    """Real scan, then the reading search; exact hits of all tables (real and synthetic) won and lost."""
    from ecu_studio.core.model import BinaryImage
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    tot = collections.Counter()
    for t in tables:
        for _ in range(images):
            buf, truth = builder(rng, [t['norm']], size=8192, synthetic_share=0., dtypes=SCANNED)
            t0 = time.perf_counter()
            found = scan_calibration_candidates(BinaryImage(buf), use_definitions=False)
            t1 = time.perf_counter()
            st = {}
            after = M.search(buf, found, model, st)
            t2 = time.perf_counter()
            st2 = {}
            deep = M.propose(buf, after, model, st2)
            t3 = time.perf_counter()
            tot['scan_s'] += t1 - t0
            tot['search_s'] += t2 - t1
            tot['propose_s'] += t3 - t2
            for k, v in st.items():
                tot['search_' + k] += v
            for k, v in st2.items():
                tot['propose_' + k] += v
            ref = [u for u in truth if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3]

            def hit(m, u):
                return m.offset == u['offset'] and {m.rows, m.cols} == {u['rows'], u['cols']}                     and m.width == S.DTYPES[u['dtype']][1]

            def exact(ms, u):
                return any(hit(m, u) for m in ms)
            for m in deep[len(after):]:
                tot['propose_exact'] += any(hit(m, u) for u in ref)
                tot['propose_on_non_map'] += not any(m.offset < u['offset'] + u['rows'] * u['cols'] * S.DTYPES[u['dtype']][1]
                                                     and u['offset'] < m.offset + m.length for u in ref)
            for u in ref:
                b, a, d = exact(found, u), exact(after, u), exact(deep, u)
                src = 'real' if u.get('source') == 'real' else 'synthetic'
                tot[f'{src}:tables'] += 1
                tot[f'{src}:exact_before'] += b
                tot[f'{src}:exact_after'] += a
                tot[f'{src}:exact_deep'] += d
                tot[f'{src}:won'] += a and not b
                tot[f'{src}:lost'] += b and not a
    out = {k: (round(v, 2) if isinstance(v, float) else v) for k, v in sorted(tot.items())}
    out['search_share_of_scan_time'] = round(tot['search_s'] / max(tot['scan_s'], 1e-9), 3)
    return out


def run(corpus_path: Path, seed: int, quick: bool) -> tuple[dict, M.MapNet]:
    from ecu_studio.tools.hybrid_lab import real_maps
    from ecu_studio.tools.open_corpus import load
    t_start = time.perf_counter()
    tables = real_maps(load(corpus_path))
    n_img = 2 if quick else 4
    folds = sorted({t['fold'] for t in tables})
    report = {'format': 'ecu-studio-mapnet-lab/1', 'seed': seed, 'quick': quick, 'tables': len(tables),
              'feature_names': ['struct:%d' % i for i in range(len(M.features(*_probe())) - len(M.CONTEXT_NAMES))]
              + list(M.CONTEXT_NAMES), 'params': PARAMS, 'folds': {}}
    rng = np.random.default_rng(seed)
    cache = {t['id']: examples([t], rng, n_img) for t in tables}
    print('examples built', round(time.perf_counter() - t_start, 1), 's', flush=True)
    for fold in folds:
        test_t = [t for t in tables if t['fold'] == fold]
        train_rows = [r for t in tables if t['fold'] != fold for r in cache[t['id']]]
        model = fit(train_rows, seed)
        frng = np.random.default_rng(seed + 1000 + folds.index(fold))
        test_a = [r for t in test_t for r in cache[t['id']] if r['fold'] != 'synthetic']
        test_b = [r for r in examples(test_t, frng, n_img, S.build_image_b) if r['fold'] != 'synthetic']
        report['folds'][fold] = {
            'tables': len(test_t), 'train_rows': len(train_rows),
            'layout_A': top1(model, test_a), 'layout_B': top1(model, test_b),
            'recovery_A': recovery(model, test_t, frng, 1, S.build_image),
            'recovery_B': recovery(model, test_t, frng, 1, S.build_image_b)}
        if not quick:
            report['folds'][fold]['detection_A'] = detection(model, test_t, frng, 1, S.build_image)
            report['folds'][fold]['detection_B'] = detection(model, test_t, frng, 1, S.build_image_b)
        print(fold, json.dumps(report['folds'][fold]['layout_A']), json.dumps(report['folds'][fold]['layout_B']),
              round(time.perf_counter() - t_start, 1), 's', flush=True)
    final = fit([r for rows in cache.values() for r in rows], seed)
    t0 = time.perf_counter()
    xs = np.vstack([r['x'] for r in list(cache.values())[0]] * 20)
    final.predict(xs)
    report['inference_us_per_reading'] = round((time.perf_counter() - t0) / len(xs) * 1e6, 1)
    report['trees'] = len(final.trees)
    report['minutes'] = round((time.perf_counter() - t_start) / 60, 1)
    return report, final


def _probe():
    rng = np.random.default_rng(0)
    buf, truth = S.build_image(rng, None, size=2048, synthetic_share=1., dtypes=SCANNED)
    u = next(u for u in truth if u['kind'] == 'map' and min(u['rows'], u['cols']) >= 3)
    return buf, S.interpretation(u)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--corpus', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--quick', action='store_true')
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    report, model = run(a.corpus, a.seed, a.quick)
    model.save(a.out / 'mapnet.json')
    report['model_sha256'] = hashlib.sha256((a.out / 'mapnet.json').read_bytes()).hexdigest()
    report['model_bytes'] = (a.out / 'mapnet.json').stat().st_size
    (a.out / 'mapnet_lab.json').write_text(json.dumps(report, indent=1), encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'folds'}, indent=1))


if __name__ == '__main__':
    main()
