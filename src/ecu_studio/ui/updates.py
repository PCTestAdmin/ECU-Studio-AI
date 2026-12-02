"""Update check, dialog and hand-over to the separate updater (Qt side of core.updates)."""
from __future__ import annotations
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from PySide6.QtCore import QThread, Signal, QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextBrowser,
                               QProgressDialog, QMessageBox)
from .. import __version__
from ..core import updates

KEY_AUTO, KEY_LAST, KEY_SKIP = 'updates/auto_check', 'updates/last_check', 'updates/skipped_version'
KEY_CHANNEL = 'updates/channel'          # 'stable' (default) or 'prerelease' (test channel, confirmed by the user)
CHANNEL_WARNING = ('Testkanal einschalten?\n\n'
                   'Im Testkanal bietet ECU Studio AI auch Vorabversionen (Release Candidates) an. Sie sind zum Testen '
                   'gedacht, nicht für den produktiven Einsatz: Erkennung und Oberfläche können sich bis zur stabilen '
                   'Version noch ändern, und automatisch erkannte Kennfelder bleiben ungeprüfte Vorschläge.\n\n'
                   'Jedes Update fragt weiterhin vorher nach, wird per SHA-256 geprüft und lässt die bisherige Version '
                   'als Sicherung zurück. Der Testkanal lässt sich jederzeit wieder ausschalten; eine installierte '
                   'Vorabversion bleibt dann installiert, bis die zugehörige stabile Version erscheint.')


def data_dir() -> Path:
    return Path(os.environ.get('LOCALAPPDATA') or Path.home()) / 'ECUStudioAI'


class CheckWorker(QThread):
    finished_check = Signal(object, str)          # Release | None, error text ('' = ok)

    def __init__(self, channel: str = updates.STABLE):
        super().__init__()
        self.channel = channel

    def run(self):
        # Exactly one answer, whatever happens: the controller waits for it (issue #48).
        try:
            release, error = updates.fetch_latest(channel=self.channel), ''
        except updates.UpdateError as exc:
            release, error = None, str(exc)
        except Exception as exc:                  # noqa: BLE001 - reported to the user, never lost
            release, error = None, f'Update-Prüfung nicht möglich: unerwarteter Fehler ({type(exc).__name__}: {exc})'
        self.finished_check.emit(release, error)


class DownloadWorker(QThread):
    progress = Signal(int)
    done = Signal(object, str, str)               # path | None, sha256, error

    def __init__(self, release, installer: bool = False):
        super().__init__()
        self.release, self.installer, self.stop = release, installer, False

    def run(self):
        try:
            path, digest = updates.download(self.release, data_dir() / 'updates' / self.release.version,
                                            progress=self.progress.emit, cancelled=lambda: self.stop,
                                            installer=self.installer)
            result = (path, digest, '')
        except updates.UpdateError as exc:
            result = (None, '', str(exc))
        except Exception as exc:                  # noqa: BLE001 - reported to the user, never lost
            result = (None, '', f'Download fehlgeschlagen: unerwarteter Fehler ({type(exc).__name__}: {exc})')
        self.done.emit(*result)


class UpdateDialog(QDialog):
    """'Version X ist verfügbar' with notes and the three choices; result in self.choice."""
    NOW, LATER, SKIP = 'now', 'later', 'skip'

    def __init__(self, release, installable: bool, parent=None):
        super().__init__(parent)
        self.choice = self.LATER
        self.setWindowTitle('ECU Studio AI – Update verfügbar')
        self.resize(620, 460)
        layout = QVBoxLayout(self)
        title = QLabel(f'<b>ECU Studio AI Version {release.version} ist verfügbar. Möchtest du jetzt aktualisieren?</b>')
        title.setWordWrap(True)
        layout.addWidget(title)
        layout.addWidget(QLabel(f'Installiert: {__version__}  ·  Neu: {release.version}'))
        if getattr(release, 'prerelease', False):
            warning = QLabel('Vorabversion (Release Candidate) aus dem Testkanal – zum Testen, nicht für den '
                             'produktiven Einsatz.')
            warning.setObjectName('prereleaseWarning')
            warning.setWordWrap(True)
            warning.setStyleSheet('color:#b45309;font-weight:bold')
            layout.addWidget(warning)
        notes = QTextBrowser()
        notes.setOpenExternalLinks(True)
        notes.setMarkdown(release.notes or '_Keine Änderungshinweise veröffentlicht._')
        layout.addWidget(notes, 1)
        hint = QLabel('Projekte und Einstellungen bleiben erhalten. Das Paket wird per SHA-256 geprüft, die vorherige '
                      'Version bleibt als Sicherung erhalten und wird bei einem Fehler automatisch wiederhergestellt.'
                      if installable else
                      'Diese Installation läuft aus dem Quellcode – „Jetzt aktualisieren“ öffnet die Release-Seite.')
        hint.setWordWrap(True)
        layout.addWidget(hint)
        row = QHBoxLayout()
        now = QPushButton('Jetzt aktualisieren'); later = QPushButton('Später erinnern')
        skip = QPushButton('Diese Version überspringen')
        for button, value in ((now, self.NOW), (later, self.LATER), (skip, self.SKIP)):
            button.clicked.connect(lambda _=False, v=value: self._pick(v))
            row.addWidget(button)
        layout.addLayout(row)
        now.setDefault(True)

    def _pick(self, value):
        self.choice = value
        self.accept()


class UpdateController:
    """Owns the schedule (start + at most daily), the dialogs and the hand-over to updater.ps1."""

    def __init__(self, window):
        self.window, self.settings = window, window.settings
        self.worker = self.download_worker = None
        self.pending = None                       # ('update', path, sha256, route, version) or ('restore',)
        self.closing = False                      # set by shutdown(): no dialogs, no new work any more
        self._retired = []                        # finished threads kept until their QThread has fully ended
        self.timer = QTimer(window)
        self.timer.setInterval(3600 * 1000)       # re-evaluate hourly; check_due enforces once a day
        self.timer.timeout.connect(lambda: self.check(manual=False))

    # -- settings -------------------------------------------------------------------------
    def auto_enabled(self) -> bool:
        # Offline first: off unless the user switched it on. A stored choice (on or off) is kept as it is.
        return str(self.settings.value(KEY_AUTO, 'false')).lower() in ('true', '1')

    def set_auto(self, enabled: bool):
        self.settings.setValue(KEY_AUTO, 'true' if enabled else 'false')

    def channel(self) -> str:
        """'prerelease' only after the user switched the test channel on and confirmed it; otherwise 'stable'."""
        value = str(self.settings.value(KEY_CHANNEL, updates.STABLE) or updates.STABLE).lower()
        return updates.PRERELEASE if value == updates.PRERELEASE else updates.STABLE

    def set_test_channel(self, enabled: bool, confirm=None) -> bool:
        """Switch the test channel; switching it ON needs the user's confirmation (confirm() -> bool, default: a
        dialog). Returns the resulting state. Switching it off never asks."""
        if enabled and self.channel() != updates.PRERELEASE:
            if confirm is None:
                def confirm():
                    answer = QMessageBox.question(
                        self.window, 'Testkanal (Vorabversionen)', CHANNEL_WARNING,
                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
                    return answer == QMessageBox.StandardButton.Yes
            if not confirm():
                return False
        self.settings.setValue(KEY_CHANNEL, updates.PRERELEASE if enabled else updates.STABLE)
        # A version skipped in one channel is not a decision for the other one.
        self.settings.remove(KEY_SKIP)
        return enabled

    def start(self):
        self.sync_installed_version()
        # No network from tests, CI, smoke and self-checks (headless) or when switched off.
        if os.environ.get('ECU_STUDIO_NO_UPDATE_CHECK') or os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
            return
        # Every start checks once: a check shortly before a release is published
        # must not hide that release for a whole day (seen with 1.16.0).
        QTimer.singleShot(4000, lambda: self.check(manual=False, startup=True))
        self.timer.start()

    # -- check ----------------------------------------------------------------------------
    def check(self, manual: bool, startup: bool = False):
        if self.closing or (self.worker and self.worker.isRunning()):
            return
        if not manual:
            last = self.settings.value(KEY_LAST)
            if not self.auto_enabled() or not (startup or updates.check_due(float(last) if last else None)):
                return
        self._retire(self.worker)
        self.worker = CheckWorker(self.channel())
        self.worker.finished_check.connect(lambda release, error: self._checked(release, error, manual))
        self.worker.start()

    def _checked(self, release, error, manual):
        if self.closing:                          # answer arrived while the window closes: show nothing
            return
        if error:
            # Offline or rate-limited: silent for automatic checks, short note when asked.
            if manual:
                QMessageBox.information(self.window, 'Updates', 'Keine Verbindung zu GitHub – bitte später erneut versuchen.\n\n' + error)
            return
        self.settings.setValue(KEY_LAST, time.time())
        skipped = None if manual else self.settings.value(KEY_SKIP)
        if not updates.update_available(__version__, release, skipped):
            if manual:
                QMessageBox.information(self.window, 'Updates', f'ECU Studio AI {__version__} ist aktuell.')
            return
        installable = updates.install_root(sys.executable) is not None
        dialog = UpdateDialog(release, installable, self.window)
        dialog.exec()
        if dialog.choice == UpdateDialog.SKIP:
            self.settings.setValue(KEY_SKIP, release.version)
        elif dialog.choice == UpdateDialog.NOW:
            if installable:
                self._download(release)
            else:
                QDesktopServices.openUrl(QUrl(release.page_url))

    def sync_installed_version(self):
        """Installed with the installer: "Apps & Features" shows the running version. In-app updates up to
        1.20.0 replaced the files without updating that entry. Local registry only, never network."""
        root = updates.install_root(sys.executable)
        if root is None or os.environ.get('ECU_STUDIO_TEST_PROFILE'):
            return
        try:
            updates.sync_uninstall_entry(root, __version__)
        except OSError:
            pass

    # -- download and hand-over -----------------------------------------------------------
    def _download(self, release):
        if self.closing:
            return
        if self.download_worker is not None and self.download_worker.isRunning():
            QMessageBox.information(self.window, 'Update', 'Ein Update wird bereits geladen.')
            return
        self._retire(self.download_worker)
        route = updates.update_route(updates.install_root(sys.executable), release)
        progress = QProgressDialog(f'Lade ECU Studio AI {release.version} …', 'Abbrechen', 0, 100, self.window)
        progress.setWindowTitle('Update')
        progress.setMinimumDuration(0)
        self.download_worker = DownloadWorker(release, installer=route == 'installer')
        self.download_worker.progress.connect(progress.setValue)
        progress.canceled.connect(lambda: setattr(self.download_worker, 'stop', True))
        self.download_worker.done.connect(
            lambda path, digest, error: self._downloaded(progress, release, path, digest, error, route))
        self.download_worker.start()

    def _downloaded(self, progress, release, path, digest, error, route='archive'):
        progress.close()
        if self.closing:                          # finished during shutdown: never hand over unasked
            return
        if error:
            QMessageBox.warning(self.window, 'Update nicht installiert', error)
            return
        if route == 'installer':
            text = (f'ECU Studio AI {release.version} ist geprüft (SHA-256 {digest[:16]}…).\n\n'
                    'Das Programm wird jetzt geschlossen, mit dem geprüften Installer aktualisiert und neu gestartet. '
                    'Fortfahren?')
        else:
            text = (f'ECU Studio AI {release.version} ist geprüft (SHA-256 {digest[:16]}…).\n\n'
                    'Das Programm wird jetzt geschlossen, aktualisiert und neu gestartet. Fortfahren?')
        answer = QMessageBox.question(
            self.window, 'Update bereit', text,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.Yes)
        if answer != QMessageBox.StandardButton.Yes:
            return
        self._hand_over(('update', path, digest, route, release.version))

    # -- restore the previous version ---------------------------------------------------------
    def backup_version(self, root: Path | None = None) -> str | None:
        """Version kept by the last update in <install>.backup, or None."""
        root = root or updates.install_root(sys.executable)
        if root is None:
            return None
        backup = root.parent / (root.name + '.backup')
        if not (backup / 'ECU-Studio-AI.exe').is_file():
            return None
        try:
            return (backup / 'VERSION.txt').read_text(encoding='ascii').strip() or '?'
        except OSError:
            return '?'

    def request_restore(self):
        version = self.backup_version()
        if version is None:
            QMessageBox.information(self.window, 'Vorherige Version',
                                    'Es gibt keine gesicherte vorherige Version (erst nach einem Update vorhanden).')
            return
        answer = QMessageBox.question(
            self.window, 'Vorherige Version wiederherstellen',
            f'ECU Studio AI {version} wiederherstellen? Die aktuelle Version {__version__} bleibt als Sicherung '
            'erhalten und kann genauso zurückgeholt werden.\n\nDas Programm wird dafür geschlossen und neu gestartet.',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        if answer == QMessageBox.StandardButton.Yes:
            self._hand_over(('restore',))

    def _hand_over(self, pending):
        """Close the window and let closeEvent start the updater. If closing is refused (running analysis,
        declined unsaved-work question), the request is dropped (issue #43): a later, unrelated close must
        never start an update or rollback the user is no longer asking for."""
        self.pending = pending
        if not self.window.close():
            self.pending = None
            QMessageBox.information(self.window, 'Nicht ausgeführt',
                                    'Das Fenster wurde nicht geschlossen, daher wurde nichts gestartet. '
                                    'Bei Bedarf bitte erneut auswählen.')

    def cancel_pending(self):
        """Called by closeEvent whenever closing is refused."""
        self.pending = None

    # -- lifecycle ------------------------------------------------------------------------------
    @staticmethod
    def _retire_one(worker) -> bool:
        if worker is None:
            return True
        if worker.isRunning():
            return False
        worker.wait()                     # finished: returns at once, lets QThread's own exit complete
        return True

    def _retire(self, worker):
        """Keep a replaced worker referenced until its thread has ended completely (no destruction while running)."""
        self._retired = [w for w in self._retired + [worker] if w is not None and not self._retire_one(w)]

    def shutdown(self, timeout_ms: int = (updates.TIMEOUT + 4) * 1000) -> bool:
        """Stop the timer, ask a download to stop and wait for update threads (issue #44).

        Network calls are bounded by updates.TIMEOUT, so the wait is bounded too; a thread that still runs
        afterwards is kept referenced (never terminated, never destroyed while running). True if all ended."""
        self.closing = True
        self.timer.stop()
        if self.download_worker is not None:
            self.download_worker.stop = True
        deadline = time.monotonic() + timeout_ms / 1000
        threads = [w for w in [self.worker, self.download_worker] + self._retired if w is not None]
        for worker in threads:
            worker.wait(max(0, int((deadline - time.monotonic()) * 1000)))
        alive = [w for w in threads if w.isRunning()]
        _LINGERING.extend(alive)          # outlives the window; see below
        return not alive

    def launch_pending(self) -> bool:
        """Start the copied updater detached; called from closeEvent once closing is accepted."""
        if not self.pending:
            return False
        kind, *args = self.pending
        self.pending = None
        root = updates.install_root(sys.executable)
        if root is None:
            return False
        work = data_dir() / 'updates'
        work.mkdir(parents=True, exist_ok=True)
        script = work / 'updater.ps1'
        shutil.copy2(root / '_internal' / 'updater.ps1', script)   # run outside the folder it replaces
        command = ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden',
                   '-File', str(script), '-InstallDir', str(root),
                   '-WaitPid', str(os.getpid()), '-LogFile', str(work / 'update.log'), '-Relaunch']
        if kind == 'restore':
            command.append('-Restore')
        else:
            path, digest, *rest = args
            route, version = (rest + ['archive', ''])[:2]
            if route == 'installer':
                command += ['-Installer', str(path), '-Sha256', digest, '-ExpectedVersion', version]
            else:
                command += ['-Archive', str(path), '-Sha256', digest]
        # Windows PowerShell must not inherit a PowerShell 7 module path (see updater.ps1).
        env = {k: v for k, v in os.environ.items() if k.upper() != 'PSMODULEPATH'}
        # Keep PowerShell's current directory outside the installation. On Windows a
        # process whose cwd is the install folder can keep that directory open and make
        # the updater's Rename-Item fail even after the application PID has exited.
        spawn_hidden(command, env, cwd=str(work))
        return True


# Update threads still blocked in a network read when the window closed (bounded by updates.TIMEOUT). Keeping a
# reference here prevents PySide from destroying a running QThread together with the window.
_LINGERING: list = []


def drain_lingering(timeout_ms: int = (updates.TIMEOUT + 2) * 1000) -> bool:
    """Before the interpreter exits: give update threads left over from closing a last bounded wait."""
    deadline = time.monotonic() + timeout_ms / 1000
    for worker in list(_LINGERING):
        worker.wait(max(0, int((deadline - time.monotonic()) * 1000)))
    _LINGERING[:] = [w for w in _LINGERING if w.isRunning()]
    return not _LINGERING


# CREATE_NO_WINDOW, not DETACHED_PROCESS: without a console Windows PowerShell 5.1
# exits with code 0 WITHOUT running the script. That silently broke every in-app
# update up to 1.16.0. The child still outlives the app (no job object).
SPAWN_FLAGS = getattr(subprocess, 'CREATE_NO_WINDOW', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)


def spawn_hidden(command: list[str], env: dict, cwd: str | os.PathLike | None = None) -> subprocess.Popen:
    """Start a console program (PowerShell) invisibly so that it survives the application."""
    return subprocess.Popen(command, creationflags=SPAWN_FLAGS, close_fds=True, env=env,
                            cwd=cwd,
                            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
