"""Reproducible training and comparison pipeline for the structure ranking (1.22 development).

    python -m ecu_studio.tools.ml_pipeline MANIFEST.json --out DIR [--seeds 1 2 3]

Steps, in this order:
  1. Manifest: every source with SHA-256, licence, provenance and ``training_allowed``; every source group is
     assigned one role (train / validation / test) BEFORE any example is generated or any model is scored.
  2. Leakage protection: groups never span roles; tables that are near-duplicates of a test table are purged from
     train/validation (and validation duplicates from train); encodings and negatives are generated per role
     after the split; identical feature rows across roles are counted and must be zero.
  3. Candidates: the no-AI baseline (``precision.surface_evidence``), the two shipped models (frozen) and freshly
     fitted architectures (logistic regression, ExtraTrees, gradient boosting, small MLP, hybrid with a surface
     fingerprint, nearest-neighbour similarity).
  4. Thresholds are chosen on validation only; test is scored once. Group bootstrap (whole base tables) gives
     confidence intervals. Train-vs-validation gaps flag overfitting.

Nothing is written into ``recognition/data``: the pipeline never ships or replaces a model. Sources without
``training_allowed: true`` are refused for train/validation. Firmware bytes are not read; the open-calibration
corpus holds table values from attributed GPL sources only.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import pickle
import platform
import subprocess
import sys
import time
from pathlib import Path
import numpy as np

MANIFEST_FORMAT = 'ecu-studio-ml-manifest/1'
REPORT_FORMAT = 'ecu-studio-ml-report/1'
ROLES = ('train', 'validation', 'test')
DUP_DISTANCE = .015          # mean |difference| of 8x8 normalised fingerprints, as in train_calibration_ranker
REPO = Path(__file__).resolve().parents[3]


class ManifestError(ValueError):
    pass


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fingerprint(values) -> np.ndarray:
    from ecu_studio.recognition.ml import _resize
    a = np.asarray(values, dtype=float)
    span = float(np.ptp(a))
    return np.zeros(64) if span == 0 else _resize((a - a.min()) / span).ravel()


# ---------------------------------------------------------------- manifest and split

def load_manifest(path: Path) -> tuple[dict, list[dict]]:
    """Checked manifest and the base tables with their role. Raises ManifestError on any violation."""
    path = Path(path)
    doc = json.loads(path.read_text(encoding='utf-8'))
    if doc.get('format') != MANIFEST_FORMAT:
        raise ManifestError(f'unknown manifest format {doc.get("format")!r}')
    groups = doc.get('groups') or {}
    bad = {g: r for g, r in groups.items() if r not in ROLES}
    if bad:
        raise ManifestError(f'unknown roles {bad}')
    tables = []
    for source in doc.get('sources', []):
        file = (path.parent / source['path']).resolve() if not Path(source['path']).is_absolute() else Path(source['path'])
        if sha256_file(file) != source['sha256']:
            raise ManifestError(f'source {source["id"]}: SHA-256 differs from the manifest')
        if source.get('kind') != 'open-calibration-corpus':
            raise ManifestError(f'source {source["id"]}: unsupported kind {source.get("kind")!r}')
        corpus = json.loads(file.read_text(encoding='utf-8'))
        for row in corpus['records']:
            group = row['engine_group']
            if group not in groups:
                raise ManifestError(f'group {group!r} of source {source["id"]} has no role in the manifest')
            role = groups[group]
            allowed = source.get('training_allowed') is True
            if role in ('train', 'validation') and not allowed:
                raise ManifestError(f'source {source["id"]}: training not allowed, group {group!r} is {role}')
            if role == 'test' and not (source.get('evaluation_allowed', allowed) is True):
                raise ManifestError(f'source {source["id"]}: evaluation not allowed')
            a = np.asarray(row['values'], dtype=float)
            if a.shape != (row['rows'], row['cols']) or min(a.shape) < 3 or not np.isfinite(a).all():
                continue
            if np.ptp(a) == 0 or len(np.unique(a)) < 8:       # uninformative (constant or near-constant)
                continue
            tables.append({'id': row['id'], 'group': group, 'role': role, 'source': source['id'],
                           'values': a, 'fp': fingerprint(a)})
    return doc, tables


def purge_leakage(tables: list[dict]) -> tuple[list[dict], dict]:
    """Drop exact and near duplicates: within a role keep the first, across roles the more protected role wins
    (test over validation over train). Returns kept tables and counts per role."""
    order = {'test': 0, 'validation': 1, 'train': 2}
    kept, dropped = [], {'within_role': 0, 'train_vs_validation': 0, 'vs_test': 0}
    for t in sorted(tables, key=lambda t: order[t['role']]):
        clash = next((k for k in kept if float(np.mean(np.abs(k['fp'] - t['fp']))) <= DUP_DISTANCE), None)
        if clash is None:
            kept.append(t)
        elif clash['role'] == t['role']:
            dropped['within_role'] += 1
        elif clash['role'] == 'test':
            dropped['vs_test'] += 1
        else:
            dropped['train_vs_validation'] += 1
    return kept, dropped


# ---------------------------------------------------------------- examples

def _encode(normal: np.ndarray, rng) -> np.ndarray:
    scale = int(rng.choice([255, 4095, 32767, 60000]))
    values = np.rint(normal * scale + rng.integers(0, 500))
    return values.T.copy() if rng.random() < .5 else values


def hard_negatives(values: np.ndarray, rng) -> list[tuple[str, np.ndarray]]:
    """Wrong readings of a real table, the failure modes of a scan (not random noise)."""
    out = []
    r, c = values.shape
    flat = values.ravel()
    # Wrong column count: the same bytes read with one column more (rows drift against each other).
    if (c + 1) * (r - 1) <= flat.size and r - 1 >= 3:
        out.append(('stride+1', flat[:(c + 1) * (r - 1)].reshape(r - 1, c + 1)))
    if values.max() > 255:
        raw = values.astype('>u2').tobytes()
        # Swapped byte order of 16-bit cells.
        out.append(('endian', np.frombuffer(raw, dtype='<u2').astype(float).reshape(r, c)))
        # Reading starts one byte late (cell boundaries cut through values).
        shifted = np.frombuffer(raw[1:] + raw[:1], dtype='>u2').astype(float).reshape(r, c)
        out.append(('byte-shift', shifted))
    return out


def easy_negatives(values: np.ndarray, rng) -> list[tuple[str, np.ndarray]]:
    """The generated corruptions used by train_calibration_ranker (kept for comparability)."""
    out = [('shuffle', rng.permutation(values.ravel()).reshape(values.shape))]
    block = values.copy()
    for k in range(len(block)):
        block[k] = np.roll(block[k], int(rng.integers(0, block.shape[1])))
    out.append(('row-roll', block))
    out.append(('noise', rng.integers(0, 65536, values.shape).astype(float)))
    if values.shape[1] % 2 == 0 and values.shape[1] // 2 >= 3:
        wrong = np.frombuffer(values.astype('>u2').tobytes(), dtype='>u4').reshape(values.shape[0], -1)
        out.append(('u16-as-u32', wrong.astype(float)))
    return out


def examples(tables: list[dict], seed: int, repeats: int = 8) -> list[dict]:
    """Encoded positives and negatives; each example remembers its base table (bootstrap unit)."""
    rng = np.random.default_rng(seed)
    out = []
    for t in tables:
        normal = (t['values'] - t['values'].min()) / np.ptp(t['values'])
        for _ in range(repeats):
            values = _encode(normal, rng)
            out.append({'table': t['id'], 'kind': 'map', 'y': 1, 'values': values})
            for kind, bad in easy_negatives(values, rng):
                out.append({'table': t['id'], 'kind': kind, 'y': 0, 'neg': 'easy', 'values': bad})
            for kind, bad in hard_negatives(values, rng):
                out.append({'table': t['id'], 'kind': kind, 'y': 0, 'neg': 'hard', 'values': bad})
    return out


def featurize(rows: list[dict]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    from ecu_studio.recognition.structure_rejector import structural_features
    keep, feats, fps = [], [], []
    for r in rows:
        try:
            f = structural_features(r['values'])
        except ValueError:
            continue
        keep.append(r)
        feats.append(f)
        fps.append(fingerprint(r['values']))
    rows[:] = keep
    return np.asarray(feats), np.asarray(fps), np.asarray([r['y'] for r in keep])


# ---------------------------------------------------------------- candidates

def _shipped(name):
    if name == 'shipped_ranker_v113':
        from ecu_studio.recognition.calibration_ranker import installed_ranker
        return installed_ranker()
    from ecu_studio.recognition.structure_rejector import installed_rejector
    return installed_rejector()


def fixed_candidates() -> dict:
    """Candidates that are not fitted here: {name: (scorer(rows)->scores, fixed threshold or None)}."""
    from ecu_studio.core.precision import surface_evidence

    def no_ai(rows):
        out = []
        for r in rows:
            ev = surface_evidence(r['values'])
            out.append(ev['score'] if ev['valid'] else 0.)
        return np.asarray(out)

    out = {'no_ai_surface_evidence': (no_ai, 1e-9)}
    for name in ('shipped_ranker_v113', 'shipped_synthetic_v110'):
        model = _shipped(name)
        if model is not None:
            out[name] = ((lambda m: lambda rows: np.asarray([m.assess(r['values'])['score'] for r in rows]))(model),
                         model.threshold)
    return out


def fitted_candidates(seed: int) -> dict:
    """{name: (estimator factory, uses fingerprint)}; scikit-learn is a development dependency only."""
    from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return {
        'logreg': (lambda: make_pipeline(StandardScaler(), LogisticRegression(class_weight='balanced', max_iter=2000)), 'features'),
        'extratrees_32x6': (lambda: ExtraTreesClassifier(n_estimators=32, max_depth=6, min_samples_leaf=3,
                                                         class_weight='balanced', n_jobs=1, random_state=seed), 'features'),
        'gbm': (lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=150, learning_rate=.1,
                                                       class_weight='balanced', random_state=seed), 'features'),
        'mlp_16': (lambda: make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16,), alpha=1e-3,
                                                                         max_iter=3000, random_state=seed)), 'features'),
        'hybrid_gbm': (lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=150, learning_rate=.1,
                                                              class_weight='balanced', random_state=seed), 'both'),
        'similarity_knn5': (lambda: KNeighborsClassifier(n_neighbors=5), 'fingerprint'),
    }


def _x(kind, feats, fps):
    return feats if kind == 'features' else fps if kind == 'fingerprint' else np.hstack([feats, fps])


# ---------------------------------------------------------------- metrics

def confusion(scores, y, threshold) -> dict:
    p = np.asarray(scores) >= threshold
    y = np.asarray(y) == 1
    tp, fp = int(np.sum(p & y)), int(np.sum(p & ~y))
    fn, tn = int(np.sum(~p & y)), int(np.sum(~p & ~y))
    precision = tp / max(tp + fp, 1)
    recall = tp / max(tp + fn, 1)
    f1 = 2 * precision * recall / max(precision + recall, 1e-12)
    return {'tp': tp, 'fp': fp, 'fn': fn, 'tn': tn, 'precision': round(precision, 4), 'recall': round(recall, 4),
            'f1': round(f1, 4), 'balanced_accuracy': round((recall + tn / max(tn + fp, 1)) / 2, 4),
            'false_positive_rate': round(fp / max(fp + tn, 1), 4)}


def ranking(scores, y) -> dict:
    from sklearn.metrics import average_precision_score, roc_auc_score
    y = np.asarray(y)
    if len(set(y.tolist())) < 2:
        return {'pr_auc': None, 'roc_auc': None}
    return {'pr_auc': round(float(average_precision_score(y, scores)), 4),
            'roc_auc': round(float(roc_auc_score(y, scores)), 4)}


def pick_threshold(scores, y) -> float:
    """Maximum F1 on validation; ties go to the higher (more precise) threshold."""
    grid = np.unique(np.round(np.asarray(scores, dtype=float), 6))
    best, best_t = -1., .5
    for t in grid:
        f1 = confusion(scores, y, t)['f1']
        if f1 >= best:
            best, best_t = f1, float(t)
    return best_t


def group_bootstrap(rows, scores, threshold, draws=1000, seed=0) -> dict:
    """95 % intervals for F1 and PR-AUC, resampling whole base tables (examples of one table move together)."""
    rng = np.random.default_rng(seed)
    tables = sorted({r['table'] for r in rows})
    idx = {t: [i for i, r in enumerate(rows) if r['table'] == t] for t in tables}
    y = np.asarray([r['y'] for r in rows])
    s = np.asarray(scores)
    f1s, aps = [], []
    for _ in range(draws):
        pick = np.concatenate([idx[t] for t in rng.choice(tables, len(tables))])
        f1s.append(confusion(s[pick], y[pick], threshold)['f1'])
        ap = ranking(s[pick], y[pick])['pr_auc']
        if ap is not None:
            aps.append(ap)
    q = lambda v: [round(float(np.percentile(v, 2.5)), 4), round(float(np.percentile(v, 97.5)), 4)] if v else None
    return {'tables': len(tables), 'draws': draws, 'f1_95': q(f1s), 'pr_auc_95': q(aps)}


def by_negative_set(rows, scores, threshold) -> dict:
    """Metrics against easy (generated corruption) and hard (wrong reading of a real table) negatives."""
    y = np.asarray([r['y'] for r in rows])
    s = np.asarray(scores)
    out = {}
    for neg in ('easy', 'hard'):
        mask = np.asarray([r['y'] == 1 or r.get('neg') == neg for r in rows])
        out[neg] = {**confusion(s[mask], y[mask], threshold), **ranking(s[mask], y[mask])}
    kinds = sorted({r['kind'] for r in rows if r['y'] == 0})
    out['false_positive_rate_by_kind'] = {
        k: round(float(np.mean(s[[i for i, r in enumerate(rows) if r['kind'] == k]] >= threshold)), 4) for k in kinds}
    return out


# ---------------------------------------------------------------- run

def _git_commit() -> str | None:
    try:
        return subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True,
                              timeout=10).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def run(manifest_path: Path, seed: int, draws: int = 1000) -> dict:
    import sklearn
    doc, tables = load_manifest(manifest_path)
    tables, purged = purge_leakage(tables)
    split = {role: [t for t in tables if t['role'] == role] for role in ROLES}
    for role in ROLES:
        if len(split[role]) < 2:
            raise ManifestError(f'role {role}: fewer than two base tables after the duplicate purge')
    groups = {role: sorted({t['group'] for t in split[role]}) for role in ROLES}
    if any(set(groups[a]) & set(groups[b]) for a in ROLES for b in ROLES if a < b):
        raise ManifestError('a group appears in two roles')
    rows = {role: examples(split[role], seed + k) for k, role in enumerate(ROLES)}
    data = {role: featurize(rows[role]) for role in ROLES}
    keys = {role: {hashlib.sha1(f.tobytes()).hexdigest() for f in data[role][0]} for role in ROLES}
    identical = {f'{a}-{b}': len(keys[a] & keys[b]) for a in ROLES for b in ROLES if a < b}
    if any(identical.values()):
        raise ManifestError(f'identical feature rows across roles: {identical}')

    results = {}
    for name, (scorer, fixed_t) in fixed_candidates().items():
        t0 = time.perf_counter()
        sv, st = scorer(rows['validation']), scorer(rows['test'])
        per = (time.perf_counter() - t0) / max(len(rows['validation']) + len(rows['test']), 1)
        threshold = fixed_t if fixed_t is not None else pick_threshold(sv, data['validation'][2])
        results[name] = _result(rows, data, sv, st, threshold, None, per, None, draws, seed, fitted=False)

    for name, (factory, kind) in fitted_candidates(seed).items():
        xtr, ytr = _x(kind, *data['train'][:2]), data['train'][2]
        t0 = time.perf_counter()
        model = factory().fit(xtr, ytr)
        fit_s = time.perf_counter() - t0
        str_ = model.predict_proba(xtr)[:, 1]
        sv = model.predict_proba(_x(kind, *data['validation'][:2]))[:, 1]
        t0 = time.perf_counter()
        st = model.predict_proba(_x(kind, *data['test'][:2]))[:, 1]
        per = (time.perf_counter() - t0) / max(len(st), 1)
        threshold = pick_threshold(sv, data['validation'][2])
        r = _result(rows, data, sv, st, threshold, str_, per, fit_s, draws, seed, fitted=True)
        r['model_bytes'] = len(pickle.dumps(model))     # size measurement only, never stored
        r['candidate_id'] = hashlib.sha256(f'{doc_hash(manifest_path)}|{name}|{seed}'.encode()).hexdigest()[:16]
        results[name] = r

    return {
        'format': REPORT_FORMAT, 'seed': seed, 'manifest': str(manifest_path), 'manifest_sha256': doc_hash(manifest_path),
        'frozen': doc.get('frozen'), 'code_commit': _git_commit(),
        'environment': {'python': sys.version.split()[0], 'numpy': np.__version__, 'sklearn': sklearn.__version__,
                        'platform': platform.platform()},
        'split': {role: {'groups': groups[role], 'base_tables': len(split[role]), 'examples': len(rows[role]),
                         'positives': int(data[role][2].sum())} for role in ROLES},
        'leakage': {'purged_tables': purged, 'identical_feature_rows': identical,
                    'augmentation': 'after split, separate seed per role'},
        'results': results,
        'promotion': 'none: the pipeline never writes into recognition/data',
    }


def doc_hash(path: Path) -> str:
    return sha256_file(Path(path))


def _result(rows, data, sv, st, threshold, s_train, per, fit_s, draws, seed, fitted) -> dict:
    yv, yt = data['validation'][2], data['test'][2]
    out = {'fitted_here': fitted, 'threshold': round(float(threshold), 6),
           'validation': {**confusion(sv, yv, threshold), **ranking(sv, yv)},
           'test': {**confusion(st, yt, threshold), **ranking(st, yt)},
           'test_by_negatives': by_negative_set(rows['test'], st, threshold),
           'test_bootstrap': group_bootstrap(rows['test'], st, threshold, draws, seed),
           'inference_ms_per_example': round(per * 1000, 4)}
    if s_train is not None:
        tr = ranking(s_train, data['train'][2])
        out['train'] = {**confusion(s_train, data['train'][2], threshold), **tr}
        gap = (tr['pr_auc'] or 0) - (out['validation']['pr_auc'] or 0)
        out['overfit_gap_pr_auc'] = round(gap, 4)
        out['overfit_flag'] = gap > .1
    if fit_s is not None:
        out['fit_seconds'] = round(fit_s, 3)
    return out


def markdown(reports: list[dict]) -> str:
    first = reports[0]
    lines = [f'# Strukturranking – Vergleich (Seeds {", ".join(str(r["seed"]) for r in reports)})', '',
             f'Manifest `{first["manifest_sha256"][:12]}…`, Code `{(first["code_commit"] or "?")[:9]}`, '
             f'NumPy {first["environment"]["numpy"]}, scikit-learn {first["environment"]["sklearn"]}.', '',
             '| Rolle | Gruppen | Basistabellen | Beispiele | Positive |', '|---|---|---:|---:|---:|']
    for role, s in first['split'].items():
        lines.append(f'| {role} | {", ".join(s["groups"])} | {s["base_tables"]} | {s["examples"]} | {s["positives"]} |')
    lines += ['', f'Leckage: {json.dumps(first["leakage"], ensure_ascii=False)}', '',
              '| Kandidat | F1 Test (Mittel über Seeds) | Präzision | Trefferquote | PR-AUC | F1 leichte Neg. | F1 schwere Neg. | '
              'F1 95 % (Seed 1) | Overfit-Lücke | ms/Beispiel |', '|---|---:|---:|---:|---:|---:|---:|---|---:|---:|']
    for name in first['results']:
        rs = [r['results'][name] for r in reports]
        m = lambda f: round(float(np.mean([f(r) for r in rs])), 3)
        lines.append(f'| {name} | {m(lambda r: r["test"]["f1"])} | {m(lambda r: r["test"]["precision"])} | '
                     f'{m(lambda r: r["test"]["recall"])} | {m(lambda r: r["test"]["pr_auc"] or 0)} | '
                     f'{m(lambda r: r["test_by_negatives"]["easy"]["f1"])} | {m(lambda r: r["test_by_negatives"]["hard"]["f1"])} | '
                     f'{rs[0]["test_bootstrap"]["f1_95"]} | {rs[0].get("overfit_gap_pr_auc", "–")} | '
                     f'{m(lambda r: r["inference_ms_per_example"])} |')
    return '\n'.join(lines) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('manifest', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--seeds', type=int, nargs='+', default=[1, 2, 3])
    ap.add_argument('--draws', type=int, default=1000)
    args = ap.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    reports = [run(args.manifest, s, args.draws) for s in args.seeds]
    (args.out / 'report.json').write_text(json.dumps(reports, indent=1, ensure_ascii=False), encoding='utf-8')
    (args.out / 'report.md').write_text(markdown(reports), encoding='utf-8')
    print(markdown(reports))


if __name__ == '__main__':
    main()
