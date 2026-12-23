"""Génère assets/img/logo.svg, logo-dark.svg et favicon.svg.
Le texte est converti en tracés : le logo s'affiche pareil partout, sans police installée.
Usage : python3 tools/build-logo.py
"""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = "/usr/share/fonts/truetype/google-fonts/"
BOLD = FONT_DIR + "Poppins-Bold.ttf"
SEMI = FONT_DIR + "Poppins-Medium.ttf"

def text_path(font_path, text, size, x, y, spacing=0.0):
    f = TTFont(font_path)
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    k = size / upm
    d, cx = [], x
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        d.append(pen.getCommands())
        cx += gs[name].width * k + spacing
    return " ".join(d), cx

SHIELD = "M32 2 L58 11 V34 C58 50 46 62 32 70 C18 62 6 50 6 34 V11 Z"
def mark(red="#D4450C"):
    return f'''<path d="{SHIELD}" fill="{red}"/>
  <circle cx="32" cy="20" r="4.6" fill="#fff"/>
  <rect x="27.8" y="29" width="8.4" height="25" rx="2.2" fill="#fff"/>
  <path d="M27.8 46 H20 M36.2 37 H44" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/>
  <circle cx="17" cy="46" r="3.2" fill="#fff"/>
  <circle cx="47" cy="37" r="3.2" fill="#fff"/>'''

def logo(ink, red, t_red="#D4450C", title="iTech Solutions"):
    # « i » et « ech » dans la couleur du texte, « T » dans la couleur de marque, le tout épaissi par un contour
    d_i, x = text_path(BOLD, "i", 34, 74, 40, spacing=1.6)
    d_t, x = text_path(BOLD, "T", 34, x, 40, spacing=2.4)
    d_ech, _ = text_path(BOLD, "ech", 34, x, 40, spacing=1.6)
    d2, _ = text_path(SEMI, "SOLUTIONS", 15.4, 75, 62, spacing=3.1)
    w = 1.2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 252 72" role="img" aria-label="{title}">
  <title>{title}</title>
  {mark()}
  <path d="{d_i} {d_ech}" fill="{ink}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>
  <path d="{d_t}" fill="{t_red}" stroke="{t_red}" stroke-width="{w*2.6}" stroke-linejoin="round"/>
  <path d="{d2}" fill="{red}"/>
</svg>
'''

open("assets/img/logo.svg", "w").write(logo("#16181D", "#D4450C"))
open("assets/img/logo-dark.svg", "w").write(logo("#FFFFFF", "#FF9A5C", "#FF6A1A"))
open("assets/img/favicon.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 72">
  {mark()}
</svg>
''')
print("ok")
