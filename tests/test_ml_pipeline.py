"""Reproducible ML pipeline: manifest checks, leakage protection, negatives (synthetic data only)."""
import hashlib
import json
import numpy as np
import pytest
from ecu_studio.tools import ml_pipeline as mp


def _corpus(tmp_path, groups):
    rng = np.random.default_rng(0)
    records = []
    for g, n in groups.items():
        for k in range(n):
            x, y = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 8))
            a = np.rint((x ** (1 + k + 3 * len(records)) + y * (k + 1) + rng.random() * 3) * 1000)
            records.append({'id': f'{g}:{k}', 'engine_group': g, 'rows': 8, 'cols': 8, 'values': a.tolist()})
    path = tmp_path / 'corpus.json'
    path.write_text(json.dumps({'records': records}), encoding='utf-8')
    return path


def _manifest(tmp_path, corpus, groups, allowed=True):
    doc = {'format': mp.MANIFEST_FORMAT, 'frozen': '2026-11-29', 'groups': groups,
           'sources': [{'id': 's', 'kind': 'open-calibration-corpus', 'path': corpus.name,
                        'sha256': hashlib.sha256(corpus.read_bytes()).hexdigest(), 'training_allowed': allowed}]}
    path = tmp_path / 'manifest.json'
    path.write_text(json.dumps(doc), encoding='utf-8')
    return path


def test_manifest_refuses_sources_without_training_clearance(tmp_path):
    corpus = _corpus(tmp_path, {'a': 2, 'b': 2})
    path = _manifest(tmp_path, corpus, {'a': 'train', 'b': 'test'}, allowed=False)
    with pytest.raises(mp.ManifestError, match='training not allowed'):
        mp.load_manifest(path)


def test_manifest_refuses_changed_source_and_unassigned_group(tmp_path):
    corpus = _corpus(tmp_path, {'a': 2, 'b': 2})
    path = _manifest(tmp_path, corpus, {'a': 'train'})
    with pytest.raises(mp.ManifestError, match='has no role'):
        mp.load_manifest(path)
    path = _manifest(tmp_path, corpus, {'a': 'train', 'b': 'test'})
    corpus.write_text(corpus.read_text(encoding='utf-8') + ' ', encoding='utf-8')
    with pytest.raises(mp.ManifestError, match='SHA-256'):
        mp.load_manifest(path)


def test_near_duplicates_of_test_tables_leave_training():
    base = np.add.outer(np.arange(6.), np.arange(6.)) * 100
    t = lambda i, role, a: {'id': i, 'group': role, 'role': role, 'values': a, 'fp': mp.fingerprint(a)}
    tables = [t('train-copy', 'train', base * 2 + 7), t('test', 'test', base),
              t('val', 'validation', np.outer(np.arange(6.), np.arange(6.)) ** 2)]
    kept, dropped = mp.purge_leakage(tables)
    assert [k['id'] for k in kept] == ['test', 'val']
    assert dropped['vs_test'] == 1


def test_hard_negatives_are_wrong_readings_of_the_same_bytes():
    a = np.add.outer(np.arange(8.), np.arange(8.)) * 300 + 1000
    kinds = dict(mp.hard_negatives(a, np.random.default_rng(1)))
    assert set(kinds) == {'stride+1', 'endian', 'byte-shift'}
    assert kinds['stride+1'].shape == (7, 9)
    assert kinds['endian'].shape == a.shape and not np.array_equal(kinds['endian'], a)
    # 8-bit tables have no byte order: only the stride error applies.
    assert set(dict(mp.hard_negatives(np.add.outer(np.arange(8.), np.arange(8.)), np.random.default_rng(1)))) == {'stride+1'}


def test_examples_keep_their_base_table_for_group_bootstrap():
    a = np.add.outer(np.arange(8.), np.arange(8.)) * 50
    rows = mp.examples([{'id': 'x', 'values': a}], seed=3, repeats=2)
    assert {r['table'] for r in rows} == {'x'}
    assert sum(r['y'] for r in rows) == 2
    assert {r.get('neg') for r in rows if r['y'] == 0} == {'easy', 'hard'}


def test_threshold_and_metrics():
    y = np.array([1, 1, 0, 0])
    s = np.array([.9, .8, .7, .1])
    t = mp.pick_threshold(s, y)
    assert t == pytest.approx(.8)
    m = mp.confusion(s, y, t)
    assert (m['tp'], m['fp'], m['f1']) == (2, 0, 1.)
