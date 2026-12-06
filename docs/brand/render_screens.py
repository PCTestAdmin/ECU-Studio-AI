"""Render the README product screenshots from the real program (documentation tooling, not part of the app).

Usage: python docs/brand/render_screens.py OUT_DIR [--lang en|de] [--scale 1.25]

Runs the actual main window offscreen on the synthetic showcase image (core/showcase.py, no manufacturer data,
nothing from private reference sets). Every per-user location (settings, projects, recovery copies, models) is
redirected to a temporary folder, so the user's layout, preferences, projects and the registry stay untouched.
Each language runs in its own process, because the translation patches Qt for the rest of the process.

Output per theme (light, dark): {lang}-{theme}-workspace.png, -3d.png, -support.png, framed with
rounded corners and a soft shadow on a transparent background so they sit well on light and dark GitHub pages.
"""
from __future__ import annotations
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

WIDTH, HEIGHT = 1440, 880


def frame(image, radius=18, margin=36):
    """Rounded corners, hairline border and a soft drop shadow on transparency."""
    from PySide6.QtCore import QRectF, Qt
    from PySide6.QtGui import QColor, QImage, QPainter, QPainterPath, QPen
    scale = image.devicePixelRatio() or 1.0
    w, h = image.width(), image.height()
    m, r = int(margin * scale), radius * scale
    out = QImage(w + 2 * m, h + 2 * m, QImage.Format.Format_ARGB32_Premultiplied)
    out.fill(Qt.GlobalColor.transparent)
    p = QPainter(out)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setPen(Qt.PenStyle.NoPen)
    # Soft shadow: many faint, growing rounded rectangles add up to a smooth falloff (about 22 % opacity at the edge).
    steps = int(m * 0.8)
    p.setBrush(QColor(0, 0, 0, 2))
    for i in range(steps, 0, -1):
        p.drawRoundedRect(QRectF(m - i, m - i + 0.3 * steps, w + 2 * i, h + 2 * i - 0.3 * steps), r + i, r + i)
    clip = QPainterPath()
    clip.addRoundedRect(QRectF(m, m, w, h), r, r)
    p.setClipPath(clip)
    source = QImage(image)
    source.setDevicePixelRatio(1.0)
    p.drawImage(m, m, source)
    p.setClipping(False)
    p.setPen(QPen(QColor(127, 127, 127, 90), max(1.0, scale)))
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.drawRoundedRect(QRectF(m + .5, m + .5, w - 1, h - 1), r, r)
    p.end()
    return out


def render(out: Path, lang: str) -> None:
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    if sys.platform == 'win32':
        os.environ.setdefault('QT_QPA_FONTDIR', os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts'))
    work = Path(tempfile.mkdtemp(prefix='ecu-readme-'))
    home = work / 'home'
    home.mkdir()
    for name in ('USERPROFILE', 'HOME', 'LOCALAPPDATA', 'APPDATA'):
        os.environ[name] = str(home)
    os.environ['ECU_STUDIO_SETTINGS_DIR'] = str(work / 'settings')
    from PySide6.QtCore import QCoreApplication, QSettings
    from PySide6.QtWidgets import QApplication, QDialog
    QSettings.setDefaultFormat(QSettings.Format.IniFormat)
    QSettings.setPath(QSettings.Format.IniFormat, QSettings.Scope.UserScope, str(work / 'settings'))
    app = QApplication.instance() or QApplication(sys.argv[:1])
    QCoreApplication.setOrganizationName('ECU Studio README')
    if lang == 'en':
        from ecu_studio.ui import i18n_qt
        i18n_qt.install(app, 'en')
    from ecu_studio.core.model import BinaryImage
    from ecu_studio.core.scoped_scan import scan_calibration_candidates
    from ecu_studio.core.showcase import generate_showcase
    from ecu_studio.ui.main_window import Window
    source = generate_showcase(str(work))
    image = BinaryImage.from_file(str(source))
    maps = scan_calibration_candidates(image, use_definitions=True)
    out.mkdir(parents=True, exist_ok=True)

    def save(widget, name):
        app.processEvents()
        framed = frame(widget.grab().toImage())
        framed.save(str(out / f'{lang}-{theme}-{name}.png'), 'PNG', 0)

    def select(win, predicate):
        for row in range(win.catalog_model.rowCount()):
            index = win.catalog_model.index(row, 0)
            if predicate(win.maps[index.data(0x0100)]):
                win.map_list.setCurrentIndex(index)
                win.on_map_selection()
                return

    for theme in ('light', 'dark'):
        win = Window()
        win.resize(WIDTH, HEIGHT)
        win.set_theme(theme)
        win.load_state(image, list(maps), [], '', None)
        win.show()
        # The right-hand properties panel is hidden (View menu): the catalogue already names each find's evidence,
        # and the panel's long analysis text is not fully translated yet.
        from PySide6.QtCore import Qt
        from PySide6.QtWidgets import QDockWidget
        for dock in win.findChildren(QDockWidget):
            if win.dockWidgetArea(dock) == Qt.DockWidgetArea.RightDockWidgetArea:
                dock.hide()
        select(win, lambda m: m.rows == 16 and m.cols == 16)
        win.tabs.setCurrentWidget(win.view2d)
        save(win, 'workspace')
        win.tabs.setCurrentWidget(win.view3d)
        win.view3d.yaw, win.view3d.pitch = win.view3d.yaw + 28, win.view3d.pitch + 4
        win.view3d.update()
        save(win, '3d')

        original_exec = QDialog.exec

        def capture(dialog):
            dialog.resize(1180, 680)
            dialog.show()
            save(dialog, 'support')
            dialog.close()
            return 0
        QDialog.exec = lambda self: capture(self)
        try:
            win.show_support_matrix()
        finally:
            QDialog.exec = original_exec
        win.saved_fingerprint = win.project_state()
        win.close()

    print(f'{lang}: screens in {out}')


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--lang', choices=('en', 'de'))
    parser.add_argument('--scale', default='1.25', help='device pixel ratio of the renders (sharpness on HiDPI)')
    args = parser.parse_args(argv)
    if args.lang is None:
        env = dict(os.environ, QT_SCALE_FACTOR=args.scale)
        return max(subprocess.call([sys.executable, __file__, str(args.out), '--lang', lang], env=env)
                   for lang in ('en', 'de'))
    render(args.out, args.lang)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
