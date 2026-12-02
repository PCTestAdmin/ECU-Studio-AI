"""ECU/TCU support matrix: what is measured for which control-unit family, per capability.

Single source: ``recognition/data/support/catalog.json`` (curated entries with sources) and
``recognition/data/support/measurements.json`` (aggregated counts imported from benchmark results).
``tools/support_matrix.py`` derives every status from them and writes ``recognition/data/ecu_support.json``
(read here, shown in the app) and ``docs/ECU_SUPPORT_MATRIX.md``. Nothing in the generated files is typed in
by hand; a test fails when they are out of date.

Format 2 (1.21.0): statuses per capability, measurements with program version, commit, date, data role and
image kind. Format 1 files (up to 1.21.0-rc2) are still read; their four statuses are mapped.
A listed family is never a claim that its maps are recognised; a measured detection is never full ECU
support or a flash release.
"""
from __future__ import annotations
import json
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'recognition' / 'data' / 'ecu_support.json'

# key: (German label, English label, meaning)
STATUSES = {
    'independent': ('Unabhängig validiert', 'Independently validated',
                    'An Daten gemessen, an denen nichts entwickelt, trainiert oder eingestellt wurde.'),
    'development': ('Auf Entwicklungsdaten gemessen', 'Measured on development data',
                    'Mit echter Firmware und Referenz gemessen; die Regeln wurden an diesen oder verwandten Daten '
                    'entwickelt (Holdout nur als Regression).'),
    'partial': ('Teilweise unterstützt', 'Partially supported',
                'Einzelne Teile funktionieren nachweislich, andere nicht oder nur mit Definition.'),
    'experimental': ('Experimentell', 'Experimental', 'Läuft, aber nicht ausreichend gegen Referenzen geprüft.'),
    'historical': ('Historisch gemessen', 'Historically measured',
                   'Messung mit einer älteren Programmversion; mit der aktuellen nicht wiederholt.'),
    'identification': ('Identifikation vorhanden', 'Identification only',
                       'Die Familie kann aus Kennungen in der Datei benannt werden; keine Messung der Erkennung.'),
    'untested': ('Nicht getestet', 'Not tested', 'Keine Firmware/Referenz-Paare vorhanden; Qualität unbekannt.'),
    'unsupported': ('Nicht unterstützt', 'Not supported', 'Die Funktion gibt es für diese Familie nicht.'),
}
STATUS_ORDER = tuple(STATUSES)
# Format 1 (until 1.21.0-rc2) -> format 2
LEGACY_STATUS = {'validiert': 'historical', 'teilweise': 'historical', 'experimentell': 'experimental',
                 'nicht validiert': 'untested'}

CAPABILITIES = {
    'ecu_identification': ('Steuergeräteidentifikation', 'ECU identification'),
    'vehicle_identification': ('Fahrzeugidentifikation', 'Vehicle identification'),
    'firmware_import': ('Firmwareimport', 'Firmware import'),
    'definition_import': ('Import passender Definitionen', 'Definition import'),
    'detection_1d': ('Automatische 1D-Erkennung', 'Automatic 1D detection'),
    'detection_2d': ('Automatische 2D-Erkennung', 'Automatic 2D detection'),
    'code_detection': ('Codegestützte Erkennung', 'Code-based detection'),
    'axis_detection': ('Achsenerkennung', 'Axis detection'),
    'function_identification': ('Funktionsidentifikation', 'Function identification'),
    'scaling_units': ('Skalierung und Einheiten', 'Scaling and units'),
    'editing': ('Kalibrierungsbearbeitung', 'Calibration editing'),
    'checksum_check': ('Checksum-Prüfung', 'Checksum verification'),
    'checksum_correction': ('Checksum-Korrektur', 'Checksum correction'),
}
KINDS = {'ECU': ('Motorsteuergerät', 'Engine control unit'), 'TCU': ('Getriebesteuergerät', 'Transmission control unit')}
IMAGE_KIND = {'full': 'Vollflash', 'calibration': 'Kalibrierbereich', 'mixed': 'gemischt', '': ''}
IMAGE_KIND_EN = {'full': 'full flash', 'calibration': 'calibration area', 'mixed': 'mixed', '': ''}
IMAGE_KIND_ORDER = {'full': 0, 'calibration': 1, 'mixed': 2, '': 3}
# Measurement methods (issue #41): what a method counts and its smallest counted 2D map. A method that is not
# listed has no known minimum geometry; nothing is inferred from its name.
METHODS = {
    'a2l-benchmark/1': ('Hersteller-A2L mit EPK-Prüfung', 'manufacturer A2L with EPK check', '2 × 2'),
    'benchmark_suite/1': ('Benchmark-Suite: Start, Größe und Zellbreite gleich',
                          'benchmark suite: same start, size and cell width', '4 × 4'),
}
DATA_ROLES = {'development': ('Entwicklungsdaten', 'development data'),
              'holdout': ('Holdout (nur Regression)', 'holdout (regression only)'),
              'regression': ('Regression', 'regression'), 'training': ('Training (historisch)', 'training (historical)'),
              'test': ('Test (nie eingestellt)', 'test (never tuned on)'),
              'independent': ('unabhängige Validierung', 'independent validation')}


def method_label(method: str, english: bool = False) -> str:
    info = METHODS.get(method)
    return info[1 if english else 0] if info else method or '–'


def min_geometry(method: str) -> str | None:
    """Smallest 2D map the method counts ('2 × 2', '4 × 4'), None for an unlisted method."""
    info = METHODS.get(method)
    return info[2] if info else None


# Issue #40: what the function filter counts as "shown", level by level (German, English, statuses). Historical
# measurements are never current evidence; 'identification' (named from identifiers in the file, not measured)
# counts only for ECU identification itself.
EVIDENCE_LEVELS = {
    'current': ('Aktuell nachgewiesen', 'Currently shown', ('independent', 'development', 'partial')),
    'experimental': ('Aktuell oder experimentell', 'Current or experimental',
                     ('independent', 'development', 'partial', 'experimental')),
    'any': ('Jeder Nachweis, auch historisch', 'Any evidence, including historical',
            ('independent', 'development', 'partial', 'experimental', 'historical')),
}
IDENTIFICATION_CAPABILITIES = ('ecu_identification',)


def capability_shown(entry, key: str, level: str = 'current') -> bool:
    status = entry.capability(key).status
    if status == 'identification':
        return key in IDENTIFICATION_CAPABILITIES
    return status in EVIDENCE_LEVELS[level][2]


def role_label(role: str, english: bool = False) -> str:
    info = DATA_ROLES.get(role)
    return info[1 if english else 0] if info else role or '–'


def _count(value) -> int | None:
    """A recorded count (non-negative integer) or None when it is missing or not a count."""
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


@dataclass
class Capability:
    status: str
    note: str = ''
    note_en: str = ''


@dataclass
class Measurement:
    id: str
    family_id: str
    label: str
    program_version: str
    commit: str
    date: str
    data_role: str
    image_kind: str
    method: str
    images: int | None = None
    software_versions: int | None = None
    reference: str = ''
    reference_complete: bool = False
    historical: bool = False
    independent: bool = False
    metrics: dict = field(default_factory=dict)
    limits: str = ''


@dataclass
class SupportEntry:
    family: str
    status: str
    processor: str = ''
    match: list[str] = field(default_factory=list)
    limits: str = ''
    needed: str = ''
    id: str = ''
    kind: str = 'ECU'
    manufacturer: str = ''
    platform: str = ''
    aliases: list[str] = field(default_factory=list)
    mcu: list[str] = field(default_factory=list)
    processor_source: str = ''
    vehicles: list[dict] = field(default_factory=list)
    capabilities: dict[str, Capability] = field(default_factory=dict)
    measurements: list[Measurement] = field(default_factory=list)
    sources: list[dict] = field(default_factory=list)
    limits_en: str = ''
    needed_en: str = ''
    transmission: str = ''          # TCU: transmission series (not the control unit, hardware or software)
    manufacturer_source: str = ''   # set when the manufacturer is not certain (where it comes from)

    @property
    def software(self) -> list[Measurement]:
        """Format-1 name kept for callers: the measurements of this family."""
        return self.measurements

    def current_measurements(self) -> list[Measurement]:
        return [m for m in self.measurements if not m.historical]

    def capability(self, key: str) -> Capability:
        return self.capabilities.get(key) or Capability('untested')

    def quality(self, english: bool = False) -> str:
        """Short measured-detection summary. One method only (2x2 and 4x4 counts are never added up), full flashes
        and calibration areas apart (the same software versions would otherwise be counted twice); current
        measurements before historical ones; nothing measured is said as such, never as 0 %."""
        current = self.current_measurements()
        pool = current or self.measurements
        if not pool:
            return 'not measured' if english else 'nicht gemessen'
        by_method: dict[str, list[Measurement]] = {}
        incomplete = 0
        for m in pool:
            if not _count(m.metrics.get('reference_2d')):
                continue
            # Issue #39: only complete pairs are added up; a missing exact count is unknown, never 0.
            if _count(m.metrics.get('exact_2d')) is None:
                incomplete += 1
                continue
            by_method.setdefault(m.method, []).append(m)
        if not by_method:
            if incomplete:
                return ('measured, exact count not recorded' if english
                        else 'gemessen, exakte Anzahl nicht erfasst')
            return 'measured without a reference' if english else 'ohne Referenz gemessen'
        method, ms = max(by_method.items(), key=lambda kv: sum(m.images or 1 for m in kv[1]))
        kinds: dict[str, list[int]] = {}
        for m in ms:
            k = kinds.setdefault(m.image_kind, [0, 0])
            k[0] += m.metrics['exact_2d']
            k[1] += m.metrics['reference_2d']
        names = IMAGE_KIND_EN if english else IMAGE_KIND
        parts = ', '.join(f'{names[k] + " " if names.get(k) else ""}{ex}/{ref}'
                          for k, (ex, ref) in sorted(kinds.items(), key=lambda kv: IMAGE_KIND_ORDER.get(kv[0], 9)))
        size = min_geometry(method)             # issue #41: from the method table, never guessed from the name
        images = sum(m.images or 1 for m in ms)
        if english:
            when = f'{ms[0].program_version}, {max(m.date for m in ms)}' if current else 'historical'
            left = f'; {incomplete} incomplete measurement(s) not counted' if incomplete else ''
            if size:
                return f'2D maps exact: {parts} (from {size}, {images} images, {when}{left})'
            return f'2D maps exact: {parts} ({images} images, {when}{left})'
        when = f'{ms[0].program_version}, {max(m.date for m in ms)}' if current else 'historisch'
        left = f'; {incomplete} unvollständige Messung(en) nicht gezählt' if incomplete else ''
        if size:
            return f'2D-Kennfelder exakt: {parts} (ab {size}, {images} Abbilder, {when}{left})'
        return f'2D-Kennfelder exakt: {parts} ({images} Abbilder, {when}{left})'

    def search_text(self) -> str:
        """Everything a user may type to find this entry (lower case)."""
        parts = [self.family, self.manufacturer, self.platform, self.processor, self.kind, self.transmission, *self.match,
                 *self.aliases, *self.mcu, *(v.get('make', '') + ' ' + v.get('detail', '') for v in self.vehicles)]
        return ' '.join(p for p in parts if p).lower()


def status_label(key: str, english: bool = False) -> str:
    entry = STATUSES.get(key)
    return entry[1 if english else 0] if entry else key


def capability_label(key: str, english: bool = False) -> str:
    entry = CAPABILITIES.get(key)
    return entry[1 if english else 0] if entry else key


def _from_v1(e: dict) -> SupportEntry:
    """Format-1 entry (benchmark rows per software version) as a historical format-2 entry."""
    status = LEGACY_STATUS.get(e['status'], 'untested')
    if e['status'] in ('validiert', 'teilweise') and not e.get('software'):
        status = 'untested'
    ms = [Measurement(id=f"v1-{s['name']}", family_id=e['family'], label=s['name'], program_version='',
                      commit='', date='', data_role=s.get('role', ''), image_kind='', method='benchmark_suite/1',
                      reference_complete=bool(s.get('complete_reference')), historical=True,
                      metrics={k: v for k, v in s.items() if isinstance(v, (int, float)) and not isinstance(v, bool)})
          for s in e.get('software', [])]
    return SupportEntry(family=e['family'], status=status, processor=e.get('processor', ''),
                        match=list(e.get('match', [])), limits=e.get('limits', ''), needed=e.get('needed', ''),
                        id=e['family'], measurements=ms)


def _from_v2(e: dict, notes: list[str] = ()) -> SupportEntry:
    def cap(v: dict) -> Capability:
        # packed app file: notes by index into the document's ``notes`` table
        if 'n' in v or 'ne' in v:
            return Capability(v['status'], notes[v['n']] if 'n' in v else '', notes[v['ne']] if 'ne' in v else '')
        return Capability(**v)
    caps = {k: cap(v) for k, v in e.get('capabilities', {}).items()}
    ms = [Measurement(**m) for m in e.get('measurements', [])]
    keep = {k: v for k, v in e.items() if k not in ('capabilities', 'measurements')}
    return SupportEntry(capabilities=caps, measurements=ms, **keep)


def parse(raw: dict) -> tuple[SupportEntry, ...]:
    if raw.get('format', 1) == 1:
        return tuple(_from_v1(e) for e in raw['entries'])
    notes = raw.get('notes', [])
    return tuple(_from_v2(e, notes) for e in raw['entries'])


@lru_cache(maxsize=1)
def document() -> dict:
    return json.loads(DATA.read_text(encoding='utf-8'))


@lru_cache(maxsize=1)
def load() -> tuple[SupportEntry, ...]:
    return parse(document())


# English for German catalogue texts (issue #53), from one reviewed data file: "entries" for free text (exact
# German key) and "templates" for the phrases the catalogue generator writes. A template group named t_* is
# translated in turn; an "inline" template may stand inside a longer text, whose other parts are translated on
# their own. Explicit *_en fields of an entry take precedence (localized()).
TRANSLATIONS = DATA.with_name('ecu_support_en.json')


@lru_cache(maxsize=1)
def _translations() -> tuple[dict[str, str], tuple]:
    try:
        raw = json.loads(TRANSLATIONS.read_text(encoding='utf-8'))
        templates = tuple((re.compile(t['pattern']), t['english'], bool(t.get('inline')))
                          for t in raw.get('templates', []))
        return dict(raw['entries']), templates
    except (OSError, ValueError, KeyError, TypeError, re.error):
        return {}, ()


def _fill(m: re.Match, english: str) -> str:
    return english.format(**{k: text_en(v) if k.startswith('t_') else v for k, v in m.groupdict().items()})


@lru_cache(maxsize=4096)
def text_en(text: str) -> str:
    """English for a German catalogue text; unchanged when neither the table nor a template covers it."""
    if not text:
        return text
    table, templates = _translations()
    if text in table:
        return table[text]
    for pattern, english, _ in templates:
        m = pattern.fullmatch(text)
        if m:
            return _fill(m, english)
    for pattern, english, inline in templates:
        m = pattern.search(text) if inline else None
        if m:
            before, after = text[:m.start()].strip(), text[m.end():].strip()
            return ' '.join(p for p in (text_en(before), _fill(m, english), text_en(after)) if p)
    return text


def localized(text: str, english: bool, explicit: str = '') -> str:
    """A catalogue text in the interface language: German as stored, English from *_en or text_en()."""
    if not english or not text:
        return text
    return explicit or text_en(text)


def norm(text: str) -> str:
    return text.upper().replace('.', '').replace('_', '').replace(' ', '').replace('-', '')


def lookup(family: str | None) -> SupportEntry | None:
    """Entry whose match names equal the identified family (case-insensitive, no dots/underscores/blanks).

    The exact variant first, then its parent family (SIMOS18.1 -> SIMOS18, MED17.1.62 -> MED17.1)."""
    found = candidates(family)
    return found[0] if found else None


def candidates(family: str | None) -> list[SupportEntry]:
    """All entries for a family name, most specific first (exact variant, then parents)."""
    if not family:
        return []
    out, name = [], family
    while True:
        key = norm(name)
        for e in load():
            if e not in out and any(key == norm(m) for m in (*e.match, *e.aliases)):
                out.append(e)
        if out or '.' not in name:
            return out
        name = name.rsplit('.', 1)[0]
