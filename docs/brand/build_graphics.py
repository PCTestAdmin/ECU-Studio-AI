"""Build the README graphics (documentation tooling, not part of the app).

Usage: python docs/brand/build_graphics.py [OUT_DIR]     (default: docs/brand)

Writes social-preview.png (1280 x 640, dark, English) to docs/images/ - the image GitHub shows when the repository
is shared and that the profile page embeds - and, each for light and dark mode:
  hero-{en,de}-{theme}.png          product banner with the program icon and the slogan (PNG, 2400 x 960)
  architecture-{en,de}-{theme}.svg  how a file moves through ECU Studio AI
  recall-{en,de}-{theme}.svg        exact 2D maps found per ECU line, 1.21.0 (docs/STABLE_1.21.0.md, 4.1)

Diagrams are plain SVG with system fonts, so GitHub renders them as images. The recall values are copied from the
published aggregate tables of docs/STABLE_1.21.0.md section 4.1; nothing here reads private reference data.
"""
from __future__ import annotations
import base64
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FONT = "'Segoe UI Variable Display','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"

THEMES = {
    'light': dict(bg0='#fbfbfd', bg1='#eef1f6', card='#ffffff', ring='rgba(11,11,11,0.10)', ink='#1d1d1f',
                  ink2='#515154', ink3='#6e6e73', accent='#0a66d8', accent2='#2f81f7', glow='#2f81f7',
                  glow_op='0.16', grid='#e7e7e7', base='#c2c2c2', s1='#257de0', s2='#f47230',
                  band='#f2f5fa'),
    'dark': dict(bg0='#0a0c10', bg1='#121722', card='#151a23', ring='rgba(255,255,255,0.10)', ink='#f5f5f7',
                 ink2='#c7c7cc', ink3='#9c9ca3', accent='#4c9bff', accent2='#7cc4ff', glow='#2f81f7',
                 glow_op='0.38', grid='#2a303a', base='#474747', s1='#338ced', s2='#e76624',
                 band='#10151e'),
}

TEXT = {
    'en': dict(
        sub='Open-source calibration workbench for engine and transmission control units',
        sub2='Finds maps without a definition · names the evidence behind every find · never alters the original',
        arch_title='How a file moves through ECU Studio AI',
        stages=[('Load', ['BIN · HEX · S19', 'XDF · A2L / DAMOS', 'RomRaider · CSV', 'Map packs']),
                ('Identify', ['ECU family & processor', 'EPK software check', 'Calibration window']),
                ('Collect evidence', ['Code references', 'C16x · TriCore · 68k', 'SH-2 · HC11 · 8051',
                                      'Record headers · axes', 'Data patterns']),
                ('Review', ['Evidence tier per find', 'Table · heatmap · 3D', 'ORI/MOD · versions',
                            'Smart transfer']),
                ('Protect & export', ['Central write guard', 'Preflight · twin maps', 'Proven checksums only',
                                      'Project · copy · XDF'])],
        band='Runs entirely on your PC  ·  firmware is never uploaded  ·  the original is never changed  ·  '
             'suggestions never grant write approval',
        chart_title='Exact 2D maps found – ECU Studio AI 1.21.0',
        chart_sub=['Share of verifiable reference maps found with correct position and shape (recall).',
                   "One data provider's private A2L reference data · development data and holdout (regression "
                   'only) · not independently validated.'],
        series=('Calibration area', 'Full flash'), dev='development', hold='holdout',
        only_cal='calibration area only', pct=lambda v: f'{round(100 * v)}%'),
    'de': dict(
        sub='Open-Source-Kalibrier-Workbench für Motor- und Getriebesteuergeräte',
        sub2='Findet Kennfelder ohne Definition · nennt zu jedem Fund den Beleg · verändert nie das Original',
        arch_title='Wie eine Datei durch ECU Studio AI läuft',
        stages=[('Laden', ['BIN · HEX · S19', 'XDF · A2L / DAMOS', 'RomRaider · CSV', 'Kennfeldpakete']),
                ('Identifizieren', ['Familie & Prozessor', 'EPK-Prüfung', 'Kalibrierfenster']),
                ('Belege sammeln', ['Code-Verweise', 'C16x · TriCore · 68k', 'SH-2 · HC11 · 8051',
                                    'Datensätze · Achsen', 'Datenmuster']),
                ('Prüfen', ['Belegstufe je Fund', 'Tabelle · Heatmap · 3D', 'ORI/MOD · Versionen',
                            'Smart Transfer']),
                ('Absichern', ['Schreibprüfung', 'Preflight · Zwillinge', 'Belegte Checksummen',
                               'Projekt · Kopie · XDF'])],
        band='Läuft komplett lokal  ·  Firmware wird nie hochgeladen  ·  das Original bleibt unverändert  ·  '
             'Vorschläge geben keine Schreibfreigabe',
        chart_title='Exakt gefundene 2D-Kennfelder – ECU Studio AI 1.21.0',
        chart_sub=['Anteil der verifizierbaren Referenzkennfelder, die mit richtiger Lage und Form gefunden '
                   'werden (Recall).',
                   'Private A2L-Referenzdaten eines Datengebers · Entwicklungsdaten und Holdout (nur Regression) · '
                   'nicht unabhängig validiert.'],
        series=('Kalibrierbereich', 'Vollflash'), dev='Entwicklung', hold='Holdout',
        only_cal='nur Kalibrierbereich', pct=lambda v: f'{round(100 * v)} %'),
}

# docs/STABLE_1.21.0.md, section 4.1 (exact / verifiable), identical to 1.21.0-rc2.
RECALL = [('MEVD17.2 · N55', 'dev', 4837 / 9894, 8545 / 9894),
          ('MSD80 · N53/N54', 'dev', 7091 / 17107, 14803 / 15613),
          ('MEVD17.2.3 · B38', 'hold', 6005 / 11780, 8783 / 11780),
          ('MEVD17.2.3 · B38 I12', 'hold', 1518 / 3099, 2233 / 3099),
          ('MEVD17.2.3 · B48', 'hold', 4351 / 8632, 6340 / 8632),
          ('MSD80 · N43', 'hold', 4401 / 10253, 8761 / 9009),
          ('MSV90 · N52', 'hold', 4156 / 13340, 9727 / 10722),
          ('ME9 · N40', 'hold', 413 / 1024, None)]


def logo_data_uri(size=240) -> str:
    from PySide6.QtCore import QBuffer, QByteArray, QIODevice, Qt
    from PySide6.QtGui import QImage
    image = QImage(str(ROOT / 'src/ecu_studio/ui/assets/app_icon.png'))
    image = image.scaled(size, size, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
    data = QByteArray()
    buffer = QBuffer(data)
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    image.save(buffer, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(bytes(data)).decode('ascii')


def svg(width, height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} '
            f'{height}" role="img" aria-label="{escape(label)}" font-family="{FONT}">\n{body}\n</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor='start', spacing=0, extra=''):
    ls = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{ls}{extra}>{escape(s)}</text>')


def hero(lang, theme, logo, w=1600, h=640, radius=32):
    t, x = THEMES[theme], TEXT[lang]
    body = f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg0']}"/><stop offset="1" stop-color="{t['bg1']}"/></linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t['glow']}" stop-opacity="{t['glow_op']}"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="claim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" rx="{radius}" fill="url(#bg)"/>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{radius}" fill="none" stroke="{t['ring'] if radius else 'none'}"/>
<ellipse cx="{w / 2}" cy="150" rx="420" ry="190" fill="url(#glow)"/>
<image x="{w / 2 - 84}" y="52" width="168" height="168" href="{logo}"/>
{text(w / 2, 318, 'ECU Studio AI', 88, t['ink'], 700, 'middle', -2)}
{text(w / 2, 396, 'Intelligent ECU Calibration.', 46, t['ink'], 600, 'middle', -0.8)}
{text(w / 2, 454, 'Engineered for Precision.', 46, 'url(#claim)', 600, 'middle', -0.8)}
{text(w / 2, 532, x['sub'], 27, t['ink2'], 400, 'middle')}
{text(w / 2, 576, x['sub2'], 22, t['ink3'], 400, 'middle')}'''
    return svg(w, h, body, 'ECU Studio AI – Intelligent ECU Calibration. Engineered for Precision.')


def architecture(lang, theme):
    t, x = THEMES[theme], TEXT[lang]
    w, h = 1600, 660
    gap, top, card_h = 24, 104, 380
    left = 40
    card_w = (w - 2 * left - 4 * gap) / 5
    parts = [f'<rect width="{w}" height="{h}" rx="28" fill="{t["bg0"]}"/>',
             f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="28" fill="none" stroke="{t["ring"]}"/>',
             text(w / 2, 64, x['arch_title'], 34, t['ink'], 650, 'middle', -0.4)]
    for i, (title, lines) in enumerate(x['stages']):
        cx = left + i * (card_w + gap)
        parts.append(f'<rect x="{cx}" y="{top}" width="{card_w}" height="{card_h}" rx="20" fill="{t["card"]}" '
                     f'stroke="{t["ring"]}"/>')
        parts.append(text(cx + 24, top + 50, f'0{i + 1}', 19, t['accent'], 700, spacing=1.5))
        parts.append(text(cx + 24, top + 94, title, 28, t['ink'], 650, spacing=-0.3))
        parts.append(f'<rect x="{cx + 24}" y="{top + 114}" width="36" height="3" rx="1.5" fill="{t["accent"]}"/>')
        for k, line in enumerate(lines):
            parts.append(text(cx + 24, top + 160 + k * 40, line, 20.5, t['ink2']))
        if i < 4:
            ax, ay = cx + card_w + gap / 2, top + card_h / 2
            parts.append(f'<path d="M{ax - 6} {ay - 10} L{ax + 4} {ay} L{ax - 6} {ay + 10}" fill="none" '
                         f'stroke="{t["ink3"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    by = top + card_h + 40
    parts.append(f'<rect x="{left}" y="{by}" width="{w - 2 * left}" height="72" rx="36" fill="{t["band"]}" '
                 f'stroke="{t["ring"]}"/>')
    lx, ly = left + 36, by + 36
    parts.append(f'<g fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-linecap="round">'
                 f'<rect x="{lx - 9}" y="{ly - 3}" width="18" height="14" rx="3"/>'
                 f'<path d="M{lx - 5} {ly - 3} v-4 a5 5 0 0 1 10 0 v4"/></g>')
    parts.append(text(lx + 26, ly + 8, x['band'], 21, t['ink2']))
    return svg(w, h, '\n'.join(parts), x['arch_title'])


def recall(lang, theme):
    t, x = THEMES[theme], TEXT[lang]
    w = 1600
    label_w, left, right = 380, 56, 130
    top = 236
    row_h, bar_h, bar_gap = 80, 25, 2
    plot_x, plot_w = left + label_w, w - left - label_w - right
    h = top + row_h * len(RECALL) + 80
    p = [f'<rect width="{w}" height="{h}" rx="28" fill="{t["card"]}"/>',
         f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="28" fill="none" stroke="{t["ring"]}"/>',
         text(left, 74, x['chart_title'], 36, t['ink'], 650, spacing=-0.4),
         text(left, 116, x['chart_sub'][0], 21, t['ink2']),
         text(left, 148, x['chart_sub'][1], 21, t['ink3'])]
    # legend (two series: always present), swatches carry identity, text stays in ink
    lx = left
    for name, color in zip(x['series'], (t['s1'], t['s2'])):
        p.append(f'<rect x="{lx}" y="180" width="20" height="20" rx="4" fill="{color}"/>')
        p.append(text(lx + 30, 197, name, 21, t['ink2']))
        lx += 60 + 12 * len(name)
    for k in range(5):
        gx = plot_x + plot_w * k / 4
        p.append(f'<line x1="{gx}" y1="{top - 8}" x2="{gx}" y2="{top + row_h * len(RECALL)}" '
                 f'stroke="{t["grid"] if k else t["base"]}" stroke-width="1"/>')
        p.append(text(gx, top + row_h * len(RECALL) + 36, x['pct'](k / 4), 19, t['ink3'], anchor='middle'))

    def bar(y, value, color):
        width = max(4.0, plot_w * value)
        r = 4
        return (f'<path d="M{plot_x} {y} H{plot_x + width - r} a{r} {r} 0 0 1 {r} {r} V{y + bar_h - r} '
                f'a{r} {r} 0 0 1 {-r} {r} H{plot_x} Z" fill="{color}"/>'
                + text(plot_x + width + 12, y + bar_h - 5, x['pct'](value), 20, t['ink2'], 600))

    for i, (line, role, cal, full) in enumerate(RECALL):
        y = top + i * row_h + (row_h - 2 * bar_h - bar_gap) / 2
        p.append(text(plot_x - 22, y + bar_h - 2, line, 22, t['ink'], 600, 'end'))
        p.append(text(plot_x - 22, y + 2 * bar_h + bar_gap - 2, x[role], 18, t['ink3'], 400, 'end'))
        p.append(bar(y, cal, t['s1']))
        if full is not None:
            p.append(bar(y + bar_h + bar_gap, full, t['s2']))
        else:
            p.append(text(plot_x + 12, y + 2 * bar_h + bar_gap - 5, x['only_cal'], 18, t['ink3']))
    return svg(w, h, '\n'.join(p), x['chart_title'])


def render_png(source: str, width: int, height: int, scale: float, path: Path) -> None:
    """Render an SVG text to PNG with Qt (transparent outside the rounded banner)."""
    from PySide6.QtCore import QByteArray, QRectF, Qt
    from PySide6.QtGui import QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer
    image = QImage(int(width * scale), int(height * scale), QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    # Qt's SVG renderer does not resolve a CSS font list: give it the Windows UI font directly.
    flat = source.replace(f'font-family="{FONT}"', 'font-family="Segoe UI"')
    QSvgRenderer(QByteArray(flat.encode('utf-8'))).render(painter, QRectF(0, 0, image.width(), image.height()))
    painter.end()
    image.save(str(path), 'PNG')


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    out = Path(args[0]) if args else ROOT / 'docs' / 'brand'
    social_png = None if args else ROOT / 'docs' / 'images' / 'social-preview.png'
    out.mkdir(parents=True, exist_ok=True)
    import os
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    if sys.platform == 'win32':
        # The offscreen platform finds no system fonts on its own.
        os.environ.setdefault('QT_QPA_FONTDIR', os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts'))
    from PySide6.QtGui import QGuiApplication
    app = QGuiApplication.instance() or QGuiApplication(['build_graphics'])
    logo = logo_data_uri()
    for lang in ('en', 'de'):
        for theme in ('light', 'dark'):
            # Banners are PNG: an SVG would have to carry the icon as an embedded base64 block, which the firmware
            # guard rightly refuses in the repository.
            render_png(hero(lang, theme, logo), 1600, 640, 1.5, out / f'hero-{lang}-{theme}.png')
            (out / f'architecture-{lang}-{theme}.svg').write_text(architecture(lang, theme), encoding='utf-8',
                                                                   newline='\n')
            (out / f'recall-{lang}-{theme}.svg').write_text(recall(lang, theme), encoding='utf-8', newline='\n')
    render_png(hero('en', 'dark', logo, w=1280, h=640, radius=0), 1280, 640, 1.0,
               social_png or out / 'social-preview.png')
    del app
    print(f'graphics in {out}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
