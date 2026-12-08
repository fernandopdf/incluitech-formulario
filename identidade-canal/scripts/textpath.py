"""Converte texto em curvas SVG usando as fontes @fontsource baixadas pelo npm.

Assim os SVGs finais não dependem de nenhuma fonte instalada na máquina.
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "node_modules" / "@fontsource"

FONT_FILES = {
    "cormorant-500": FONTS / "cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff",
    "cormorant-600": FONTS / "cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff",
    "cormorant-700": FONTS / "cormorant-garamond/files/cormorant-garamond-latin-700-normal.woff",
    "cormorant-600i": FONTS / "cormorant-garamond/files/cormorant-garamond-latin-600-italic.woff",
    "cormorant-500i": FONTS / "cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff",
    "inter-500": FONTS / "inter/files/inter-latin-500-normal.woff",
    "inter-600": FONTS / "inter/files/inter-latin-600-normal.woff",
    "inter-700": FONTS / "inter/files/inter-latin-700-normal.woff",
    "inter-800": FONTS / "inter/files/inter-latin-800-normal.woff",
}

_cache = {}


def _font(name):
    if name not in _cache:
        f = TTFont(str(FONT_FILES[name]))
        _cache[name] = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return _cache[name]


def measure(text, font, size, tracking=0.0):
    """Largura do texto em px. tracking em em (0.1 = 10% do tamanho)."""
    f, gs, cmap, upm = _font(font)
    scale = size / upm
    w = 0.0
    for i, ch in enumerate(text):
        g = cmap.get(ord(ch), ".notdef")
        w += f["hmtx"][g][0] * scale
        if i < len(text) - 1:
            w += tracking * size
    return w


def text_path(text, font, size, x, y, anchor="start", tracking=0.0, fill="#1E1A1A", extra=""):
    """Retorna um <path> com o texto em curvas. y é a linha de base."""
    f, gs, cmap, upm = _font(font)
    scale = size / upm
    width = measure(text, font, size, tracking)
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}")
    cx = x
    for ch in text:
        g = cmap.get(ord(ch), ".notdef")
        tp = TransformPen(pen, (scale, 0, 0, -scale, cx, y))
        gs[g].draw(tp)
        cx += f["hmtx"][g][0] * scale + tracking * size
    return f'<path d="{pen.getCommands()}" fill="{fill}" {extra}/>'
