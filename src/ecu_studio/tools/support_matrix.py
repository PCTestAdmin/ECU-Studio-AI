"""ECU/TCU support matrix: one versioned source, derived statuses, generated app data and documentation.

    python -m ecu_studio.tools.support_matrix build [--check]
    python -m ecu_studio.tools.support_matrix validate
    python -m ecu_studio.tools.support_matrix import-lines RESULT.json --label rc2 --version 1.21.0-rc2 --date 2026-11-26
                                                           [--role development=development --role test=holdout]
    python -m ecu_studio.tools.support_matrix import-suite RESULT.json --label rc2 --date 2026-11-29
                                                           [--version 1.21.0 --commit abc1234]  (validate_pair)

Source (hand-curated, reviewed): ``recognition/data/support/catalog.json`` - families with manufacturer,
processor (with source), vehicle assignments (each with source and evidence grade), curated capabilities
(identification, checksums, editing ...), limits and what is needed.
Source (imported, counts only): ``recognition/data/support/measurements.json`` - aggregated benchmark results
with program version, commit, date, data role and image kind. Never firmware bytes, names, addresses or
software numbers of private data.

Generated: ``recognition/data/ecu_support.json`` (the app) and ``docs/ECU_SUPPORT_MATRIX.md``.
``build --check`` (and a test) fails when they differ from what the sources give.

Derivation rules (applied here, never chosen per family by hand):
- Detection capabilities (2D, 1D, axes) and firmware/definition import come only from measurements:
  current + independent data -> independent; current with reference -> development; current without
  reference -> experimental; only historical -> historical; none -> untested (never 0 %).
- The overall status is the 2D detection status; without any measurement it is "identification" when the
  family can be named from markers in the file, else the curated status (partial/unsupported) or untested.
- Precision is only shown where the reference is complete; 2D counts state their minimum size (2x2 or 4x4),
  the two methods are never added up.
"""
from __future__ import annotations
import argparse
import collections
import datetime
import json
import re
import sys
from pathlib import Path
from ecu_studio.core.support import CAPABILITIES, DATA, KINDS, STATUSES, norm, status_label

SUPPORT_DIR = DATA.parent / 'support'
CATALOG = SUPPORT_DIR / 'catalog.json'
MEASUREMENTS = SUPPORT_DIR / 'measurements.json'
REPO = Path(__file__).resolve().parents[3]
MARKDOWN = REPO / 'docs' / 'ECU_SUPPORT_MATRIX.md'

MEASURED_CAPS = ('firmware_import', 'definition_import', 'detection_1d', 'detection_2d', 'axis_detection')
DATA_ROLES = {'development': 'Entwicklungsdaten', 'holdout': 'Holdout (nur Regression)',
              'regression': 'Regression', 'training': 'Training (historisch)', 'test': 'Test (nie eingestellt)',
              'independent': 'unabhängige Validierung'}
IMAGE_KINDS = {'full': 'Vollflash', 'calibration': 'Kalibrierbereich', 'mixed': 'gemischt', '': '–'}
EVIDENCE = {'measured-data': 'eigene Messdaten', 'manufacturer': 'Herstellerunterlage',
            'third-party': 'Drittquelle (nicht vom Hersteller)'}
METHODS = {'a2l-benchmark/1': '2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung',
           'benchmark_suite/1': '2D ab 4 × 4, Start/Größe/Zellbreite gleich'}
ENTRY_KEYS = {'id', 'kind', 'family', 'manufacturer', 'manufacturer_source', 'platform', 'match', 'aliases', 'processor',
              'processor_source', 'mcu', 'limits', 'needed', 'limits_en', 'needed_en', 'vehicles', 'sources',
              'capabilities', 'status_override', 'transmission'}
VERSION = re.compile(r'^\d+\.\d+\.\d+(-[a-z0-9.]+)?$')


# ------------------------------------------------------------------ io

def read_sources(catalog: Path = CATALOG, measurements: Path = MEASUREMENTS) -> tuple[dict, dict]:
    return (json.loads(Path(catalog).read_text(encoding='utf-8')),
            json.loads(Path(measurements).read_text(encoding='utf-8')))


def dump(data) -> str:
    return json.dumps(data, indent=1, ensure_ascii=False) + '\n'


# ------------------------------------------------------------------ validation

def _base(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in version.split('-', 1)[0].split('.'))


def validate(catalog: dict, measurements: dict) -> list[str]:
    """All problems found (empty list = valid)."""
    errors = []
    if catalog.get('format') != 2:
        errors.append('catalog: format must be 2')
    if not VERSION.match(catalog.get('reviewed_for', '')):
        errors.append('catalog: reviewed_for must be a program version')
    ids, families, tokens = set(), set(), {}
    for e in catalog.get('entries', []):
        where = f"entry {e.get('id')!r}"
        for key in ('id', 'family', 'kind', 'manufacturer'):
            if not e.get(key):
                errors.append(f'{where}: {key} missing')
        if e.get('id') in ids:
            errors.append(f'{where}: duplicate id')
        ids.add(e.get('id'))
        if e.get('family') in families:
            errors.append(f'{where}: duplicate family name {e.get("family")!r}')
        families.add(e.get('family'))
        if e.get('kind') not in KINDS:
            errors.append(f'{where}: unknown kind {e.get("kind")!r}')
        for t in (*e.get('match', []), *e.get('aliases', [])):
            k = norm(t)
            other = tokens.get(k)
            if other and other != e['id']:
                errors.append(f'{where}: name {t!r} also assigned to {other!r} (conflicting family)')
            tokens[k] = e['id']
        for key, cap in e.get('capabilities', {}).items():
            if key not in CAPABILITIES:
                errors.append(f'{where}: unknown capability {key!r}')
            elif key in MEASURED_CAPS and 'status' in cap:
                errors.append(f'{where}: {key} is derived from measurements; only a note may be given')
            elif 'status' in cap and cap['status'] not in STATUSES:
                errors.append(f'{where}: {key} has unknown status {cap["status"]!r}')
        if e.get('status_override') not in (None, 'partial', 'unsupported', 'experimental'):
            errors.append(f'{where}: status_override may only be partial, unsupported or experimental')
        if e.get('kind') == 'TCU' and not e.get('transmission'):
            errors.append(f'{where}: TCU without transmission series')
        if e.get('kind') == 'ECU' and e.get('transmission'):
            errors.append(f'{where}: transmission series on an ECU entry')
        unknown = set(e) - ENTRY_KEYS
        if unknown:
            errors.append(f'{where}: unknown keys {sorted(unknown)}')
        if e.get('mcu') and not e.get('processor_source'):
            errors.append(f'{where}: MCU listed without processor_source')
        for v in e.get('vehicles', []):
            if not v.get('make') or not v.get('source') or v.get('evidence') not in EVIDENCE:
                errors.append(f'{where}: vehicle {v!r} needs make, source and evidence')
        for s in e.get('sources', []):
            if not s.get('title'):
                errors.append(f'{where}: source without title')
    mids = set()
    for m in measurements.get('measurements', []):
        where = f"measurement {m.get('id')!r}"
        if m.get('id') in mids:
            errors.append(f'{where}: duplicate id')
        mids.add(m.get('id'))
        if m.get('family_id') not in ids:
            errors.append(f'{where}: unknown family_id {m.get("family_id")!r}')
        if m.get('data_role') not in DATA_ROLES:
            errors.append(f'{where}: unknown data_role {m.get("data_role")!r}')
        if m.get('image_kind') not in IMAGE_KINDS:
            errors.append(f'{where}: unknown image_kind {m.get("image_kind")!r}')
        if m.get('method') not in METHODS:
            errors.append(f'{where}: unknown method {m.get("method")!r}')
        if not m.get('historical') and not (VERSION.match(m.get('program_version', '')) and m.get('commit') and m.get('date')):
            errors.append(f'{where}: a current measurement needs program_version, commit and date')
        elif not m.get('historical') and VERSION.match(catalog.get('reviewed_for', '')):
            # Old values must not pass as current: a measurement is current only for the release line it was
            # taken with (1.21.0-rc2 counts for 1.21.0, not for 1.22.0) and never newer than the review.
            mv, rv = _base(m['program_version']), _base(catalog['reviewed_for'])
            if mv[:2] != rv[:2] or mv > rv:
                errors.append(f"{where}: measured with {m['program_version']}, matrix is for {catalog['reviewed_for']} "
                              f'- repeat it or mark it historical')
        if m.get('date'):
            try:
                datetime.date.fromisoformat(m['date'])
            except ValueError:
                errors.append(f'{where}: date is not ISO')
        mt = m.get('metrics', {})
        for k, v in mt.items():
            if v is not None and not isinstance(v, (int, float)):
                errors.append(f'{where}: metric {k} is not a number')
            elif isinstance(v, (int, float)) and v < 0:
                errors.append(f'{where}: metric {k} is negative')
        for exact, ref in (('exact_2d', 'reference_2d'), ('exact_2d_4x4', 'reference_2d_4x4'),
                           ('exact_curves', 'reference_curves'), ('exact_axes', 'reference_axes')):
            if mt.get(exact) is not None and mt.get(ref) is not None and mt[exact] > mt[ref]:
                errors.append(f'{where}: {exact} > {ref}')
        if mt.get('precision_2d') is not None and not m.get('reference_complete'):
            errors.append(f'{where}: precision without a complete reference')
        text = json.dumps(m)
        if re.search(r'[A-Za-z]:\\\\|/Users/|\\\\Users\\\\', text):
            errors.append(f'{where}: contains a local path')
    return errors


# ------------------------------------------------------------------ derivation

def _measured_status(ms: list[dict], has) -> str:
    current = [m for m in ms if not m.get('historical') and has(m)]
    if any(m.get('independent') for m in current):
        return 'independent'
    if any((m['metrics'].get('reference_2d') or 0) > 0 for m in current):
        return 'development'
    if current:
        return 'experimental'
    return 'historical' if any(has(m) for m in ms) else 'untested'


def derive_entry(e: dict, ms: list[dict]) -> dict:
    caps = {}
    curated = e.get('capabilities', {})
    has = {
        'firmware_import': lambda m: True,
        'definition_import': lambda m: (m['metrics'].get('reference_2d') or 0) > 0,
        'detection_2d': lambda m: m['metrics'].get('reference_2d') is not None or m['metrics'].get('found_2d') is not None,
        'detection_1d': lambda m: any(m['metrics'].get(k) is not None for k in ('exact_curves', 'exact_1d')),
        'axis_detection': lambda m: (m['metrics'].get('axes_2d_with') or 0) > 0 or (m['metrics'].get('exact_axes') or 0) > 0,
    }
    for key in CAPABILITIES:
        note = curated.get(key, {})
        if key in MEASURED_CAPS:
            caps[key] = {'status': _measured_status(ms, has[key]), 'note': note.get('note', ''),
                         'note_en': note.get('note_en', '')}
        else:
            caps[key] = {'status': note.get('status', 'untested'), 'note': note.get('note', ''),
                         'note_en': note.get('note_en', '')}
    status = caps['detection_2d']['status']
    if status == 'untested':
        if e.get('status_override'):
            status = e['status_override']
        elif caps['ecu_identification']['status'] in ('independent', 'development', 'experimental', 'partial'):
            status = 'identification'
    out = {k: v for k, v in e.items() if k not in ('capabilities', 'status_override')}
    out.update(status=status, capabilities=caps,
               measurements=sorted(ms, key=lambda m: (m.get('historical', False), m['data_role'], m['label'])))
    out.setdefault('processor', '')
    return out


def build(catalog: dict, measurements: dict) -> dict:
    by_family = collections.defaultdict(list)
    for m in measurements.get('measurements', []):
        by_family[m['family_id']].append(m)
    entries = [derive_entry(e, by_family.get(e['id'], [])) for e in catalog['entries']]
    entries.sort(key=lambda e: (e['kind'], e['manufacturer'], e['family']))
    return {'format': 2, 'schema': 'ecu-studio-support/2', 'reviewed_for': catalog['reviewed_for'],
            'reviewed_on': catalog['reviewed_on'], 'note': catalog.get('note', ''), 'entries': entries}


# ------------------------------------------------------------------ markdown

MARK = {'independent': '✅', 'development': '🔵', 'partial': '🟡', 'experimental': '🧪', 'historical': '🕓',
        'identification': '🏷️', 'untested': '⚪', 'unsupported': '⛔'}


def _cap(e, key):
    s = e['capabilities'][key]['status']
    return MARK[s]


def _int(v):
    return '–' if v is None else f'{v:,}'.replace(',', ' ')


def _ratio(a, b):
    return '–' if a is None or not b else f'{a / b:.1%}'.replace('.', ',')


def markdown(data: dict) -> str:
    entries = data['entries']
    count = collections.Counter((e['kind'], e['status']) for e in entries)
    out = [f"# ECU-/TCU-Unterstützung – Matrix (erzeugt)", '',
           f"Erzeugt mit `python -m ecu_studio.tools.support_matrix build` aus `recognition/data/support/` – "
           f"**nicht von Hand bearbeiten**. Geprüft für Version **{data['reviewed_for']}** am {data['reviewed_on']}.",
           '', data.get('note', ''), '',
           'Eine aufgeführte Familie heißt **nicht**, dass ihre Kennfelder zuverlässig erkannt werden. Eine gemessene '
           'Kennfelderkennung ist keine vollständige Steuergeräte-Unterstützung und **keine Flashfreigabe**. '
           'Fehlende Messwerte stehen als „–“, nie als 0 %.', '',
           '## Status', '', '| Zeichen | Status | Bedeutung |', '|---|---|---|']
    for k, (de, _en, meaning) in STATUSES.items():
        out.append(f'| {MARK[k]} | {de} | {meaning} |')
    out += ['', '## Übersicht', '', '| Art | ' + ' | '.join(status_label(k) for k in STATUSES) + ' | gesamt |',
            '|---|' + '---:|' * (len(STATUSES) + 1)]
    for kind in KINDS:
        row = [str(count[(kind, k)]) for k in STATUSES]
        out.append(f'| {kind} | ' + ' | '.join(row) + f' | {sum(count[(kind, k)] for k in STATUSES)} |')
    cols = ('detection_2d', 'detection_1d', 'axis_detection', 'code_detection', 'function_identification',
            'ecu_identification', 'definition_import', 'checksum_check', 'checksum_correction')
    short = ('2D', '1D', 'Achsen', 'Code', 'Funktion', 'Ident.', 'Definition', 'CS prüfen', 'CS korr.')
    for kind, (title, _) in KINDS.items():
        rows = [e for e in entries if e['kind'] == kind]
        if not rows:
            continue
        out += ['', f'## {title}e ({kind})', '',
                '| Steuergerät | Hersteller | Architektur | Status | ' + ' | '.join(short) + ' | Messung |',
                '|---|---|---|---|' + '---|' * len(short) + '---|']
        for e in rows:
            current = [m for m in e['measurements'] if not m.get('historical')]
            when = (f"{max(m['date'] for m in current)}, {current[0]['program_version']}" if current
                    else 'nur historisch' if e['measurements'] else '–')
            out.append(f"| {e['family']} | {e['manufacturer']} | {e.get('processor') or '–'} | "
                       f"{MARK[e['status']]} {status_label(e['status'])} | " +
                       ' | '.join(_cap(e, c) for c in cols) + f' | {when} |')
    out += ['', '## Messungen (aktuell)', '',
            '| Steuergerät | Messung | Version / Commit | Datum | Datenrolle | Abbild | Abbilder | Softwarestände | '
            'Referenz | Verfahren | 2D exakt | 2D exakt ab 4 × 4 | Kennlinien exakt | Achsen (1D) exakt | Achsen an 2D richtig | '
            'Datentyp richtig | Präzision 2D | Laufzeit s |', '|' + '---|' * 18]
    for e in entries:
        for m in e['measurements']:
            if m.get('historical'):
                continue
            mt = m['metrics']
            prec = _ratio(mt.get('precision_2d'), 1) if mt.get('precision_2d') is not None else \
                ('– (Referenz unvollständig)' if not m.get('reference_complete') else '–')
            secs = (f"{mt['seconds_min']}–{mt['seconds_max']}" if mt.get('seconds_min') is not None and mt.get('seconds_max') != mt.get('seconds_min')
                    else _int(mt.get('seconds_min')) if mt.get('seconds_min') is not None else '–')
            out.append(
                f"| {e['family']} | {m['label']} | {m['program_version']} / `{m['commit'][:9]}` | {m['date']} | "
                f"{DATA_ROLES[m['data_role']]} | {IMAGE_KINDS[m['image_kind']]} | {_int(m.get('images'))} | "
                f"{_int(m.get('software_versions'))} | {m['reference']} | {METHODS[m['method']]} | "
                f"{_int(mt.get('exact_2d'))} / {_int(mt.get('reference_2d'))} ({_ratio(mt.get('exact_2d'), mt.get('reference_2d'))}) | "
                f"{_int(mt.get('exact_2d_4x4'))} / {_int(mt.get('reference_2d_4x4'))} | "
                f"{_int(mt.get('exact_curves'))} / {_int(mt.get('reference_curves'))} | "
                f"{_int(mt.get('exact_axes'))} / {_int(mt.get('reference_axes'))} | "
                f"{_int(mt.get('axes_2d_correct'))} / {_int(mt.get('axes_2d_with'))} | "
                f"{_ratio(mt.get('dtype_correct'), mt.get('exact_2d'))} | {prec} | {secs} |")
    out += ['', '## Messungen (historisch, nicht mit der aktuellen Version wiederholt)', '',
            '| Steuergerät | Messung | Version | Datum | Datenrolle | Referenz | 2D exakt (ab 4 × 4) | Präzision 2D | exakt 1D |',
            '|---|---|---|---|---|---|---|---|---|']
    for e in entries:
        for m in e['measurements']:
            if not m.get('historical'):
                continue
            mt = m['metrics']
            prec = _ratio(mt.get('precision_2d'), 1) if mt.get('precision_2d') is not None else '–'
            out.append(f"| {e['family']} | {m['label']} | {m['program_version'] or '–'} | {m['date'] or '–'} | "
                       f"{DATA_ROLES[m['data_role']]} | {m['reference'] or '–'} | "
                       f"{_int(mt.get('exact_2d'))} / {_int(mt.get('reference_2d'))} | {prec} | {_int(mt.get('exact_1d'))} |")
    out += ['', '## Grenzen, benötigte Daten, Fahrzeuge und Quellen', '']
    for e in entries:
        lines = []
        if e.get('limits'):
            lines.append(f"- Grenzen: {e['limits']}")
        if e.get('needed'):
            lines.append(f"- Benötigt: {e['needed']}")
        if e.get('mcu'):
            lines.append(f"- Mikrocontroller: {', '.join(e['mcu'])} ({e['processor_source']})")
        for v in e.get('vehicles', []):
            lines.append(f"- Fahrzeug: {v['make']}{' – ' + v['detail'] if v.get('detail') else ''} "
                         f"({EVIDENCE[v['evidence']]}: {v['source']})")
        for k, c in e['capabilities'].items():
            if c.get('note'):
                lines.append(f"- {CAPABILITIES[k][0]}: {c['note']}")
        for s in e.get('sources', []):
            lines.append(f"- Quelle: {s['title']}" + (f" <{s['url']}>" if s.get('url') else ''))
        if lines:
            out += [f"**{e['family']}**", '', *lines, '']
    return '\n'.join(out).rstrip() + '\n'


# ------------------------------------------------------------------ import

def _family_id(catalog: dict, name: str) -> str | None:
    for e in catalog['entries']:
        if e['family'] == name:
            return e['id']
    key = norm(name.split(' ', 1)[-1])
    for e in catalog['entries']:
        if any(norm(t) == key for t in (*e.get('match', []), *e.get('aliases', []))):
            return e['id']
    return None


def import_lines(catalog: dict, result: dict, *, label: str, version: str, date: str, roles: dict,
                 reference: str) -> list[dict]:
    """Aggregate A2L-benchmark rows (one per image) into one measurement per line and image kind."""
    groups = collections.defaultdict(list)
    for r in result['rows']:
        groups[(r['family'], r['lineage'], r['image'], r['role'])].append(r)
    commit = result.get('provenance', {}).get('git_commit', '')
    out = []
    for (family, lineage, image, role), rows in sorted(groups.items()):
        fid = _family_id(catalog, family)
        if fid is None:
            raise SystemExit(f'no catalog entry for {family!r}')
        s = lambda k: sum(r.get(k) or 0 for r in rows)
        e4 = round(sum(r['recall_exact_4x4'] * r['verified_maps_4x4'] for r in rows))
        out.append({
            'id': f'{label}-{role}-{lineage}-{image}', 'family_id': fid, 'label': f'{lineage} ({IMAGE_KINDS[image]})',
            'program_version': version, 'commit': commit, 'date': date, 'data_role': roles.get(role, role),
            'image_kind': image, 'method': 'a2l-benchmark/1', 'images': len(rows),
            'software_versions': len({r['a2l_sha256'] for r in rows}), 'reference': reference,
            'reference_complete': False, 'historical': False, 'independent': False,
            'metrics': {
                'reference_2d': s('verified_maps_2d'), 'exact_2d': s('exact'), 'found_2d': s('found_2d'),
                'reference_2d_4x4': s('verified_maps_4x4'), 'exact_2d_4x4': e4, 'confusions_2d': s('confusion'),
                'dtype_correct': s('type_ok'), 'axes_2d_correct': s('axes_ok'), 'axes_2d_with': s('with_axes'),
                'reference_curves': sum(r['ref_1d'].get('CURVE', 0) for r in rows),
                'exact_curves': sum(r['exact_1d'].get('CURVE', 0) for r in rows),
                'reference_axes': sum(r['ref_1d'].get('AXIS', 0) for r in rows),
                'exact_axes': sum(r['exact_1d'].get('AXIS', 0) for r in rows),
                'precision_2d': None,
                'seconds_min': round(min(r['seconds'] for r in rows), 1),
                'seconds_max': round(max(r['seconds'] for r in rows), 1)},
            'limits': ''})
    return out


def import_suite(catalog: dict, result: dict, *, label: str, date: str, roles: dict, version: str = '',
                 commit: str = '', image_kind: str = '') -> list[dict]:
    """benchmark_suite / validate_pair rows (one per pair) as measurements; counts only.

    A row without a reference (validate_pair without definition) records found candidates only: it can never
    be more than 'experimental', and nothing is counted as exact or missed. The image kind (full flash or
    calibration area) comes from the row or is given; it is never guessed from the file size (a 512 KB MS43
    image is a full flash)."""
    out = []
    for r in result['rows']:
        fid = _family_id(catalog, r['family'])
        if fid is None:
            raise SystemExit(f'no catalog entry for {r["family"]!r}')
        complete = bool(r.get('complete_reference'))
        scan = bool(r.get('no_reference'))
        out.append({
            'id': f"{label}-{r['family']}-{r['group']}", 'family_id': fid, 'label': r['name'],
            'program_version': result.get('version') or version,
            'commit': (result.get('commit') or commit)[:10], 'date': date,
            'data_role': roles.get(r['role'], r['role']), 'image_kind': r.get('image_kind') or image_kind,
            'method': 'benchmark_suite/1', 'images': 1, 'software_versions': 1,
            'reference': 'keine' if scan else 'vollständige Definition' if complete else 'Teil-Definition',
            'reference_complete': complete and not scan,
            'historical': False, 'independent': r['role'] == 'test' and not scan,
            'metrics': {'reference_2d': r.get('reference_2d'), 'exact_2d': r.get('exact_2d'), 'found_2d': r.get('found_2d'),
                        'reference_2d_4x4': r.get('reference_2d'), 'exact_2d_4x4': r.get('exact_2d'),
                        'dtype_correct': r.get('type_exact_2d'), 'axes_2d_correct': r.get('axes_correct'),
                        'axes_2d_with': r.get('with_axes'), 'exact_1d': r.get('exact_1d'),
                        'reference_1d': r.get('reference_1d'),
                        'precision_2d': r.get('precision_2d') if complete and not scan else None,
                        'seconds_min': r.get('seconds'), 'seconds_max': r.get('seconds')},
            'limits': ''})
    return out


def merge_measurements(measurements: dict, new: list[dict]) -> dict:
    keep = [m for m in measurements.get('measurements', []) if m['id'] not in {n['id'] for n in new}]
    return {**measurements, 'measurements': sorted(keep + new, key=lambda m: m['id'])}


# ------------------------------------------------------------------ cli

def pack(data: dict) -> str:
    """App file: every capability note stored once in ``notes`` (entries refer to it by index), one entry per
    line. Keeps the file small with hundreds of entries (the firmware guard rejects files above 1 MiB)."""
    notes: dict[str, int] = {}

    def ref(text):
        return notes.setdefault(text, len(notes))

    entries = []
    for e in data['entries']:
        caps = {}
        for k, c in e['capabilities'].items():
            caps[k] = {'status': c['status']}
            if c.get('note'):
                caps[k]['n'] = ref(c['note'])
            if c.get('note_en'):
                caps[k]['ne'] = ref(c['note_en'])
        entries.append({**e, 'capabilities': caps})
    head = {k: v for k, v in data.items() if k != 'entries'}
    head['notes'] = list(notes)
    line = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
    body = ',\n'.join(line(e) for e in entries)
    return line(head)[:-1] + ',"entries":[\n' + body + '\n]}\n'


def outputs(catalog: dict, measurements: dict) -> tuple[str, str]:
    data = build(catalog, measurements)
    return pack(data), markdown(data)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build')
    b.add_argument('--check', action='store_true', help='nur prüfen, ob die erzeugten Dateien aktuell sind')
    sub.add_parser('validate')
    for name in ('import-lines', 'import-suite'):
        i = sub.add_parser(name)
        i.add_argument('result', type=Path)
        i.add_argument('--label', required=True)
        i.add_argument('--date', required=True)
        i.add_argument('--version', default='')
        i.add_argument('--commit', default='', help='Commit, falls das Ergebnis keinen enthält')
        i.add_argument('--image-kind', default='', choices=('full', 'calibration', 'mixed', ''),
                       help='Abbildart, falls die Zeilen keine angeben (nie aus der Dateigröße geraten)')
        i.add_argument('--reference', default='Hersteller-A2L (privat, lokal; nur Zählwerte)')
        i.add_argument('--role', action='append', default=[], help='Rolle im Ergebnis=Datenrolle der Matrix')
    a = p.parse_args(argv)
    catalog, measurements = read_sources()
    errors = validate(catalog, measurements)
    if a.cmd in ('import-lines', 'import-suite'):
        result = json.loads(a.result.read_text(encoding='utf-8'))
        roles = dict(x.split('=', 1) for x in a.role)
        new = (import_lines(catalog, result, label=a.label, version=a.version, date=a.date, roles=roles,
                            reference=a.reference) if a.cmd == 'import-lines'
               else import_suite(catalog, result, label=a.label, date=a.date, roles=roles, version=a.version,
                                 commit=a.commit, image_kind=a.image_kind))
        measurements = merge_measurements(measurements, new)
        errors = validate(catalog, measurements)
        if errors:
            print('\n'.join(errors), file=sys.stderr)
            return 1
        MEASUREMENTS.write_text(dump(measurements), encoding='utf-8')
        print(f'{len(new)} Messungen übernommen')
        return 0
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    if a.cmd == 'validate':
        print(f"gültig: {len(catalog['entries'])} Einträge, {len(measurements['measurements'])} Messungen")
        return 0
    data_text, md_text = outputs(catalog, measurements)
    if a.check:
        stale = [str(f) for f, text in ((DATA, data_text), (MARKDOWN, md_text))
                 if not f.exists() or f.read_text(encoding='utf-8') != text]
        if stale:
            print('veraltet: ' + ', '.join(stale), file=sys.stderr)
            return 1
        print('aktuell')
        return 0
    DATA.write_text(data_text, encoding='utf-8')
    MARKDOWN.write_text(md_text, encoding='utf-8')
    print(f'{DATA.name} und {MARKDOWN.name} geschrieben')
    return 0


if __name__ == '__main__':
    sys.exit(main())
