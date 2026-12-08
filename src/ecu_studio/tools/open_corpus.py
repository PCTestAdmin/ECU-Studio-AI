"""Build the open training corpus from lawfully usable open-source engine-control projects.

    python -m ecu_studio.tools.open_corpus CHECKOUT[=REPO@COMMIT] [...] --out corpus.json

Each CHECKOUT is a local, unmodified checkout of a source listed in ``SOURCES`` (licence checked by hand,
recorded here). Read are C/C++ array initialisers under ``firmware/config/engines`` and TunerStudio tunes
(``*.msq``). Every table, curve and axis becomes a record with its origin (repository, commit, path, Git blob),
licence, engine group and the values. Nothing is executed; files are parsed as text.

Independence: different encodings, units, sizes or copies of the same table are **one base table**. Values are
normalised (min-max); exact equality or a mean difference below ``NEAR`` (same shape, or shape-free fingerprint
across sizes) joins two records into the same ``base_id``. The output stores one representative per base table and
lists every occurrence; counts of independent tables use base ids, never occurrences. ``family`` is the unit for
grouped splits (``shared-defaults`` when a table occurs in several engine families).

No OEM or user firmware and no private definition is read here.
"""
from __future__ import annotations
import argparse
import collections
import datetime
import hashlib
import json
import re
import subprocess
from pathlib import Path

# Licence review (by hand, 29.11.2026): both are GPL-3.0 with rusEFI's additional terms (off-road use, not
# emission compliant, not for manned aircraft). ECU Studio AI is GPL-3.0: training on these tables and shipping
# derived weights is allowed with attribution and the licence text (recognition/data/training/RUSEFI_LICENSE.txt).
SOURCES = {
    'rusefi/rusefi': {'license': 'GPL-3.0 + rusEFI additional terms', 'license_file': 'license.txt',
                      'training_allowed': True, 'model_distribution_allowed': True,
                      'url': 'https://github.com/rusefi/rusefi'},
    'FOME-Tech/fome-fw': {'license': 'GPL-3.0 + rusEFI additional terms', 'license_file': 'LICENSE',
                          'training_allowed': True, 'model_distribution_allowed': True,
                          'url': 'https://github.com/FOME-Tech/fome-fw'},
}
NEAR = 0.015          # mean absolute difference of min-max normalised values: same base table
MIN_CELLS_2D = 9      # 3 x 3 and larger
MIN_POINTS_1D = 4
FORMAT = 'ecu-studio-open-corpus/3'

GROUPS = (  # engine group from a file/tune name (first match); used for grouped splits
    ('mazda', r'mazda|miata|mx5|na8|nb2|nc\b'), ('honda', r'honda|k20|k24|obd1|civic'), ('hyundai', r'hyundai|kia|theta|tau|pb_'),
    ('bmw', r'bmw|m73|n73|m52|m54|s54|e46'), ('ford', r'ford|aspire|festiva|ecoboost|coyote'), ('gm', r'\bgm|_gm|ls_?\d|sbc|camaro|chevrolet'),
    ('toyota', r'toyota|jz|1nz|2jz|jzs'), ('vw', r'\bvw|_vw|vag|b6|audi'), ('nissan', r'nissan|vq|sr20|rb2'),
    ('subaru', r'subaru|ej2|fa20'), ('mercedes', r'mercedes|m111|m112|m113'), ('mitsubishi', r'mitsubishi|3a92|4g63'),
    ('dodge', r'dodge|neon|ram|chrysler'), ('harley', r'harley'), ('canam', r'canam|can-am|rotax'), ('sachs', r'sachs'),
    ('polaris', r'slingshot|polaris'), ('gy6', r'gy6|139qmb'), ('test', r'test_engine|test-|unit_test|test_data|testdata'),
)
_CPP_DECL = re.compile(r'(?:static\s+)?(?:const\s+)?(?:constexpr\s+)?(u?int(?:8|16|32)_t|float|double|int|short|char|scaled_channel<[^>]+>)'
                       r'\s+(\w+)\s*((?:\[\s*(?:\w+\s*)?\])+)\s*=\s*\{')   # one way to match spaces in [ ] (no ReDoS)
_NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?f?')
_MSQ_CONST = re.compile(r'<constant([^>]*)>([^<]*)</constant>', re.S)
_ATTR = re.compile(r'(\w+)="([^"]*)"')


def engine_group(name: str) -> str:
    low = name.lower()
    for group, pattern in GROUPS:
        if re.search(pattern, low):
            return group
    return 'other:' + re.sub(r'[^a-z0-9]+', '_', Path(name).stem.lower())[:40]


def _strip_comments(text: str) -> str:
    text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    return re.sub(r'//[^\n]*', ' ', text)


def _balanced(text: str, start: int) -> str | None:
    depth = 0
    for i in range(start, len(text)):
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
    return None


def parse_cpp(text: str) -> list[dict]:
    """Numeric array initialisers: ``T name[R][C] = {{..}}`` (2D) and ``T name[N] = {..}`` (1D)."""
    clean = _strip_comments(text)
    out = []
    for m in _CPP_DECL.finditer(clean):
        body = _balanced(clean, m.end() - 1)
        if body is None or re.search(r'[A-Za-z_]\w*\s*\(', body):     # calls/expressions: not a literal table
            continue
        if re.search(r'\b[A-Za-z_]\w*\b', re.sub(r'[-+]?\d[\w.]*', '', body).replace('f', '')):
            continue                                                    # identifiers (enums, macros)
        values = [float(v.rstrip('f')) for v in _NUM.findall(body)]
        dims = [d.strip() for d in re.findall(r'\[\s*(\w*)\s*\]', m.group(3))]
        if len(dims) == 2 and all(d.isdigit() for d in dims):
            rows, cols = int(dims[0]), int(dims[1])
            if rows * cols != len(values):
                continue
        elif len(dims) == 1:
            if dims[0].isdigit() and int(dims[0]) != len(values):
                continue
            rows, cols = len(values), 1
        else:
            continue
        out.append({'name': m.group(2), 'rows': rows, 'cols': cols, 'values': values, 'ctype': m.group(1)})
    return out


def parse_msq(text: str) -> list[dict]:
    """TunerStudio tune: ``<constant rows=".." cols=".." name="..">numbers</constant>``."""
    out = []
    for m in _MSQ_CONST.finditer(text):
        attrs = dict(_ATTR.findall(m.group(1)))
        if 'rows' not in attrs or '"' in m.group(2):
            continue
        try:
            values = [float(v) for v in m.group(2).split()]
            rows, cols = int(attrs['rows']), int(attrs.get('cols', 1))
        except ValueError:
            continue
        if rows * cols != len(values):
            continue
        out.append({'name': attrs.get('name', '?'), 'rows': rows, 'cols': cols, 'values': values,
                    'units': attrs.get('units', '')})
    return out


def kind(rec: dict) -> str:
    if rec['rows'] > 1 and rec['cols'] > 1:
        return 'map'
    return 'axis' if re.search(r'bins?$|Bins|Axis|axis', rec['name']) else 'curve'


def usable(rec: dict) -> bool:
    v = rec['values']
    if len(set(v)) < 3:                      # constant, empty, on/off: no structure to learn
        return False
    if rec['rows'] > 1 and rec['cols'] > 1:
        return rec['rows'] * rec['cols'] >= MIN_CELLS_2D
    return len(v) >= MIN_POINTS_1D


def normalised(values: list[float]) -> list[float]:
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1.0
    return [round((v - lo) / span, 4) for v in values]


def value_hash(rec: dict) -> str:
    return hashlib.sha256(json.dumps([rec['rows'], rec['cols'], rec['values']]).encode()).hexdigest()


def _shape_free(rec: dict) -> list[float]:
    """Shape-independent fingerprint: 8 x 8 for maps, 16 points for curves and axes (min-max normalised)."""
    import numpy as np
    a = np.asarray(rec['values'], dtype=float).reshape(rec['rows'], rec['cols'])
    span = float(np.ptp(a)) or 1.0
    a = (a - a.min()) / span
    if rec['kind'] == 'map':
        from ecu_studio.recognition.ml import _resize
        return _resize(a, 8).ravel().tolist()
    flat = a.ravel()
    return np.interp(np.linspace(0, 1, 16), np.linspace(0, 1, flat.size), flat).tolist()


def assign_base_ids(records: list[dict]) -> None:
    """Union of (1) exact or near duplicates of the same shape and kind and (2) the same table stored at another
    size (resampled copies, added columns): mean difference of the shape-free fingerprint below ``NEAR``."""
    parent = list(range(len(records)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(idx, vectors):
        for a_pos, a in enumerate(idx):
            for b in idx[a_pos + 1:]:
                if find(a) == find(b):
                    continue
                na, nb = vectors[a], vectors[b]
                if sum(abs(x - y) for x, y in zip(na, nb)) / len(na) < NEAR:
                    parent[find(b)] = find(a)

    by_shape, by_kind = collections.defaultdict(list), collections.defaultdict(list)
    norms = [normalised(r['values']) for r in records]
    free = [_shape_free(r) for r in records]
    for i, r in enumerate(records):
        by_shape[(r['kind'], r['rows'], r['cols'])].append(i)
        by_kind[r['kind']].append(i)
    for idx in by_shape.values():
        join(idx, norms)
    for idx in by_kind.values():
        join(idx, free)
    roots = {}
    for i, r in enumerate(records):
        root = find(i)
        roots.setdefault(root, hashlib.sha256(json.dumps(norms[root]).encode()).hexdigest()[:16])
        r['base_id'] = roots[root]


OEM_GROUPS = {g for g, _ in GROUPS if g != 'test'}


def family_of(groups) -> str:
    """Leakage unit for grouped splits. A base table used by several engine families (rusEFI defaults copied into
    many tunes) belongs to none of them: ``shared-defaults``. Generic tunes and test fixtures: ``rusefi-generic``."""
    fams = {g if g in OEM_GROUPS else 'rusefi-generic' for g in groups}
    return fams.pop() if len(fams) == 1 else 'shared-defaults'


def _git(checkout: Path, *args) -> str:
    return subprocess.run(['git', '-C', str(checkout), *args], capture_output=True, text=True, check=True).stdout.strip()


def collect(checkout: Path, repo: str) -> tuple[list[dict], dict]:
    if repo not in SOURCES:
        raise SystemExit(f'{repo}: not in the reviewed source list')
    commit = _git(checkout, 'rev-parse', 'HEAD')
    if _git(checkout, 'status', '--porcelain', '--untracked-files=no'):
        raise SystemExit(f'{checkout}: checkout is modified')
    blobs = dict(line.split('\t', 1)[::-1] for line in
                 (x.split(' ', 2)[2] for x in _git(checkout, 'ls-tree', '-r', 'HEAD').splitlines()))
    files = sorted(p for p in checkout.rglob('*') if p.is_file() and (
        p.suffix == '.msq' or ('config/engines' in p.as_posix() and p.suffix in ('.cpp', '.h'))))
    out = []
    for p in files:
        rel = p.relative_to(checkout).as_posix()
        text = p.read_text(encoding='utf-8', errors='replace')
        parsed = parse_msq(text) if p.suffix == '.msq' else parse_cpp(text)
        group = engine_group(rel.rsplit('/', 1)[-1])
        for rec in parsed:
            rec['kind'] = kind(rec)
            if not usable(rec):
                continue
            rec.update(repo=repo, commit=commit, path=rel, git_blob=blobs.get(rel, ''), engine_group=group,
                       source_format='msq' if p.suffix == '.msq' else 'cpp')
            rec['id'] = f"{repo}:{rel}:{rec['name']}"
            rec['value_sha256'] = value_hash(rec)
            out.append(rec)
    license_text = (checkout / SOURCES[repo]['license_file']).read_text(encoding='utf-8', errors='replace')
    source = {'repo': repo, 'commit': commit, **SOURCES[repo],
              'license_sha256': hashlib.sha256(license_text.encode()).hexdigest(), 'files_read': len(files)}
    return out, source


def build(checkouts: list[tuple[Path, str]]) -> dict:
    records, sources = [], []
    for path, repo in checkouts:
        recs, src = collect(path, repo)
        records += recs
        sources.append(src)
    seen = set()   # identical ids (same file name in two repos is fine: ids carry the repo)
    records = [r for r in records if not (r['id'] in seen or seen.add(r['id']))]
    return compact(records, sources)


def compact(records: list[dict], sources: list[dict]) -> dict:
    """One entry per independent base table (values of one representative) with all its occurrences."""
    assign_base_ids(records)
    members = collections.defaultdict(list)
    for r in sorted(records, key=lambda r: (r['source_format'] != 'cpp', r['id'])):   # source code before tunes
        members[r['base_id']].append(r)
    tables = []
    for base_id, rs in sorted(members.items()):
        rep = max(rs, key=lambda r: len(set(r['values'])))      # most informative encoding as representative
        groups = {r['engine_group'] for r in rs}
        tables.append({
            'base_id': base_id, 'kind': rep['kind'], 'rows': rep['rows'], 'cols': rep['cols'], 'name': rep['name'],
            'values': rep['values'], 'family': family_of(groups), 'engine_groups': sorted(groups),
            'occurrences': [{'repo': r['repo'], 'path': r['path'], 'name': r['name'], 'git_blob': r['git_blob'],
                             'rows': r['rows'], 'cols': r['cols'], 'value_sha256': r['value_sha256'],
                             'source_format': r['source_format']} for r in rs]})
    by = lambda kind: dict(sorted(collections.Counter(t['family'] for t in tables if t['kind'] == kind).items()))
    return {'format': FORMAT, 'built': datetime.date.today().isoformat(),
            'domain': 'open-source engine-control calibration presets and tunes - NOT OEM firmware, not verified vehicle maps',
            'near_duplicate_threshold': NEAR, 'sources': sources,
            'summary': {'occurrences': len(records),
                        'base_tables': dict(sorted(collections.Counter(t['kind'] for t in tables).items())),
                        'maps_by_family': by('map'), 'curves_by_family': by('curve'), 'axes_by_family': by('axis')},
            'tables': tables}


def load(path) -> dict:
    """Checked corpus: known format, intact tables, every table with at least one attributed occurrence."""
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('format') != FORMAT:
        raise ValueError(f'{path}: unknown corpus format {data.get("format")!r}')
    repos = {s['repo'] for s in data['sources']}
    for t in data['tables']:
        if len(t['values']) != t['rows'] * t['cols'] or not t['occurrences']:
            raise ValueError(f'{path}: damaged table {t.get("base_id")}')
        if any(o['repo'] not in repos for o in t['occurrences']):
            raise ValueError(f'{path}: table {t["base_id"]} from an unlisted source')
    return data


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('checkouts', nargs='+', help='PATH=owner/repo')
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args(argv)
    pairs = [(Path(x.split('=', 1)[0]), x.split('=', 1)[1]) for x in a.checkouts]
    data = build(pairs)
    a.out.write_bytes(json.dumps(data, ensure_ascii=False, indent=0).encode('utf-8'))   # LF on every platform: pinned by SHA-256
    print(json.dumps(data['summary'], ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
