"""Render the README product screenshots from the real program (documentation tooling, not part of the app).

Usage: python docs/brand/render_screens.py OUT_DIR [--lang en|de] [--scale 1.25]

Runs the actual main window offscreen on the synthetic showcase image (core/showcase.py, no manufacturer data,
nothing from private reference sets). Every per-user location (settings, projects, recovery copies, models) is
redirected to a temporary folder, so the user's layout, preferences, projects and the registry stay untouched.
Each language runs in its own process, because the translation patches Qt for the rest of the process.

Output per theme (light, dark): {lang}-{theme}-workspace.png, -3d.png, -edit.png (2D editing), -hex.png,
-transfer.png (Smart Map Transfer preview) and -support.png, framed with rounded corners and a soft shadow on a
transparent background so they sit well on light and dark GitHub pages. Nothing in the window is hidden.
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
    maps = scan_calibration_candidates(BinaryImage.from_file(str(source)), use_definitions=True)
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

    from dataclasses import replace
    from ecu_studio.core.edit_guard import silent_approval, update_positions
    from ecu_studio.core.editing import plan_surface_edit
    from ecu_studio.core.smart_transfer import FirmwareIdentity, plan_transfer
    from ecu_studio.core.workflows import apply_batch
    from ecu_studio.ui.next_dialogs import SmartTransferDialog

    for theme in ('light', 'dark'):
        image = BinaryImage.from_file(str(source))            # fresh per theme: the edits below change it
        win = Window()
        win.resize(WIDTH, HEIGHT)
        win.set_theme(theme)
        win.load_state(image, list(maps), [], '', None)
        win.show()
        # Every panel stays as the program shows it (nothing hidden for the pictures).
        select(win, lambda m: m.rows == 16 and m.cols == 16)
        win.tabs.setCurrentWidget(win.view2d)
        save(win, 'workspace')
        win.tabs.setCurrentWidget(win.view3d)
        win.view3d.yaw, win.view3d.pitch = win.view3d.yaw + 28, win.view3d.pitch + 4
        win.view3d.update()
        save(win, '3d')

        # 2D editing: a block of cells raised through the guarded write path, shown in the map's own editor tab.
        selected = win.selected
        cells = [(r, c) for r in range(5, 10) for c in range(6, 12)]
        preview = plan_surface_edit(image, selected, 'add', cells=cells, amount=6)
        apply_batch(image, preview, approval=silent_approval(image, selected, update_positions(preview.updates)))
        win.on_edited()
        win.select_map(selected)
        win.open_map_tab()
        pane = win.map_editors[-1]
        from PySide6.QtCore import QItemSelection, QItemSelectionModel
        block = QItemSelection(pane.model.index(5, 6), pane.model.index(9, 11))
        pane.table.selectionModel().select(block, QItemSelectionModel.SelectionFlag.ClearAndSelect)
        pane.table.scrollTo(pane.model.index(11, 12))
        pane.table.scrollTo(pane.model.index(3, 4))
        save(win, 'edit')
        win.goto_first_edit()                                  # hex editor at the first changed byte
        save(win, 'hex')

        # Smart Map Transfer: the change above (ORI -> MOD) onto a sister version, as a preview before approval.
        target = BinaryImage.from_file(str(source))
        reviewed = replace(selected, verified=True)
        id_source = FirmwareIdentity(image.digest, 'Showcase', 'HW-1', 'SW-A', 'synthetic demo pair', True)
        id_target = replace(id_source, sha256=target.digest, software='SW-B')
        plan = plan_transfer(image, target, [reviewed], [reviewed], source_identity=id_source,
                             target_identity=id_target)
        dialog = SmartTransferDialog(win)
        dialog.source, dialog.source_maps = image, [reviewed]
        dialog.source_name.setText('showcase_synthetisch.bin · ORI → MOD')
        for field, text in ((dialog.family, 'Showcase (synthetic)'), (dialog.hardware_source, 'HW-1'),
                            (dialog.hardware_target, 'HW-1'), (dialog.software_source, 'SW-A'),
                            (dialog.software_target, 'SW-B'), (dialog.evidence, 'synthetic demo pair')):
            field.setText(text)
        dialog.reviewed.setChecked(True)
        dialog.show_plan(plan)
        dialog.maps_view.selectRow(0)
        dialog.resize(1180, 860)
        dialog.show()
        save(dialog, 'transfer')
        dialog.reject()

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
