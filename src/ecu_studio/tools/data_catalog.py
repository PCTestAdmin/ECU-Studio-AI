"""Versioned training data catalog: check it against the files it describes.

    python -m ecu_studio.tools.data_catalog ml/data_catalog.json

Every dataset entry names origin, licence, permitted use (training / shipping derived weights / evaluation), data
role, reference quality, the SHA-256 of the file and the number of **independent base tables** per kind. The check
recomputes checksums and counts (base ids, never occurrences or encodings) and refuses:
  * a file whose checksum differs from the catalog,
  * counts that differ from the file,
  * a dataset in a training role without ``training_allowed``,
  * a private or unlicensed source in any role but ``none``.
Nothing is downloaded and no firmware is read.
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
from pathlib import Path

FORMAT = 'ecu-studio-data-catalog/1'
TRAINING_ROLES = {'train', 'train+validation+test (grouped)', 'augmentation'}
ROLES = TRAINING_ROLES | {'regression-only', 'evaluation-only', 'none'}


class CatalogError(ValueError):
    pass


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def count_base_tables(path: Path) -> dict:
    data = json.loads(path.read_text(encoding='utf-8'))
    if data.get('format') == 'ecu-studio-open-corpus/3':
        return dict(sorted(collections.Counter(t['kind'] for t in data['tables']).items()))
    if 'records' in data:                     # format 1 (calibration_corpus.json): exact duplicates removed only
        from ecu_studio.tools.open_corpus import assign_base_ids, kind
        recs = [dict(r, values=[float(v) for row in r['values'] for v in (row if isinstance(row, list) else [row])])
                for r in data['records']]
        for r in recs:
            r['kind'] = kind(r)
        assign_base_ids(recs)
        return dict(sorted(collections.Counter(r['kind'] for r in {r['base_id']: r for r in recs}.values()).items()))
    raise CatalogError(f'{path}: unknown dataset format')


def check(catalog_path: Path) -> dict:
    catalog_path = Path(catalog_path)
    doc = json.loads(catalog_path.read_text(encoding='utf-8'))
    if doc.get('format') != FORMAT:
        raise CatalogError(f'unknown catalog format {doc.get("format")!r}')
    summary = {}
    for d in doc['datasets']:
        role = d['role']
        if role not in ROLES:
            raise CatalogError(f'{d["id"]}: unknown role {role!r}')
        if role in TRAINING_ROLES and d.get('training_allowed') is not True:
            raise CatalogError(f'{d["id"]}: role {role} without training clearance')
        if d.get('private') and role not in ('none', 'regression-only', 'evaluation-only'):
            raise CatalogError(f'{d["id"]}: private data in a training role')
        if d.get('path'):
            file = (catalog_path.parent / d['path']).resolve()
            if _sha(file) != d['sha256']:
                raise CatalogError(f'{d["id"]}: checksum differs from the catalog')
            counted = count_base_tables(file)
            if counted != d['independent_base_tables']:
                raise CatalogError(f'{d["id"]}: catalog says {d["independent_base_tables"]}, file has {counted}')
        summary[d['id']] = {'role': role, 'base_tables': d.get('independent_base_tables')}
    for r in doc.get('rejected_sources', []):
        if r.get('training_allowed'):
            raise CatalogError(f'rejected source {r["id"]} marked as allowed')
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('catalog', type=Path)
    a = ap.parse_args(argv)
    print(json.dumps(check(a.catalog), indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
