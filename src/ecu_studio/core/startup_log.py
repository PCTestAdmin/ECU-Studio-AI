"""Start without crashing on damaged or inaccessible local data (issue #42).

The main window opens three local stores: the definition database, the
fingerprint library and the project index. Each of them is optional for editing
a firmware image. If one cannot be opened (invalid JSON, a file that is not
SQLite, a schema from a newer version, a locked database, no write access), the
program starts anyway with an empty, temporary replacement for that store:

* the damaged or newer file is never deleted, repaired or overwritten - the
  replacement lives in its own temporary folder, so even saving into it cannot
  touch the original;
* the user is told which store is affected, where its file is and that entries
  made in this session are not kept;
* the error is written to a local start log (no firmware contents).
"""
from __future__ import annotations
import os
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

LOG_NAME = 'startup.log'
MAX_LOG_BYTES = 256 * 1024


@dataclass(frozen=True)
class StorageProblem:
    component: str          # user-facing name (German, translated by the UI)
    path: str               # file that could not be opened (kept unchanged)
    error: str              # exception type and message


def log_dir() -> Path:
    root = os.environ.get('LOCALAPPDATA') or str(Path.home())
    return Path(root) / 'ECUStudioAI' / 'logs'


def write_startup_log(title: str, details: str) -> Path | None:
    """Append one entry to the start log; falls back to the temp folder. Never raises."""
    entry = f'[{time.strftime("%Y-%m-%d %H:%M:%S")}] {title}\n{details.rstrip()}\n\n'
    for folder in (log_dir(), Path(tempfile.gettempdir()) / 'ECUStudioAI-logs'):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            path = folder / LOG_NAME
            if path.exists() and path.stat().st_size > MAX_LOG_BYTES:
                path.replace(path.with_suffix('.log.old'))
            with path.open('a', encoding='utf-8') as stream:
                stream.write(entry)
            return path
        except OSError:
            continue
    return None


class DegradedStorage:
    """Collects the stores that had to be replaced and owns their temporary folder."""

    def __init__(self):
        self.problems: list[StorageProblem] = []
        self._folder: Path | None = None

    def folder(self) -> Path:
        if self._folder is None:
            self._folder = Path(tempfile.mkdtemp(prefix='ecu-studio-temporary-store-'))
        return self._folder

    def open(self, component: str, path, factory, replacement):
        """factory() or, if it fails, replacement(temporary folder) - recording why."""
        try:
            return factory()
        except Exception as exc:              # noqa: BLE001 - any failure of an optional store
            self.problems.append(StorageProblem(component, str(path), f'{type(exc).__name__}: {exc}'))
            write_startup_log(f'{component} nicht geöffnet – vorübergehender Ersatz verwendet',
                              f'Datei: {path}\nFehler: {type(exc).__name__}: {exc}\nDie Datei wurde nicht verändert.')
            return replacement(self.folder())
