"""Gera o símbolo e as 3 variações de logo em SVG (texto em curvas) e exporta PNG.

Uso:  python3 scripts/build_logos.py
"""
import math
from pathlib import Path

import cairosvg

from textpath import measure, text_path

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "svg"
PNG_DIR = ROOT / "png"

# Paleta
RED = "#7A1F2B"      # Paixão
CREAM = "#F5EFE6"    # fundo
GOLD = "#C8A24A"     # detalhes
INK = "#1E1A1A"      # textos
RAY_RED = "#D98C92"  # raio vermelho claro (abstrato)
RAY_BLUE = "#BCD2DE" # raio azul muito pálido (abstrato)

# Nome do canal: "Altar de Casa" (@altardecasa). O "de" vai em itálico vermelho.
NAME = [("Altar ", "cormorant-600", INK), ("de", "cormorant-600i", RED), (" Casa", "cormorant-600", INK)]
TAGLINE = "oração e formação na fé católica"


def heart(x, y, w, fill):
    """Coração em caixa de largura w, canto superior esquerdo em (x, y)."""
    pts = [
        "M0.5,0.25", "C0.5,0.1 0.36,0 0.23,0", "C0.09,0 0,0.12 0,0.27",
        "C0,0.5 0.3,0.66 0.5,0.9", "C0.7,0.66 1,0.5 1,0.27",
        "C1,0.12 0.91,0 0.77,0", "C0.64,0 0.5,0.1 0.5,0.25", "Z",
    ]
    return (f'<path transform="translate({x} {y}) scale({w})" '
            f'd="{" ".join(pts)}" fill="{fill}"/>')


def symbol(uid, tx=0, ty=0, s=1.0, ring=True):
    """Símbolo desenhado numa caixa 200x200: cruz, coração, dois raios e luz."""
    ox, oy = 100, 72  # cruzamento da cruz: origem dos raios
    R = 86

    def wedge(a0, a1, length=160):
        p = [(ox, oy)]
        for a in (a0, a1):
            r = math.radians(a)
            p.append((ox + length * math.cos(r), oy + length * math.sin(r)))
        return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in p) + " Z"

    light = []
    for a in range(-160, -15, 12):
        r = math.radians(a)
        light.append(f'<line x1="{ox}" y1="{oy}" x2="{ox + 150 * math.cos(r):.2f}" '
                     f'y2="{oy + 150 * math.sin(r):.2f}"/>')

    cross = "M89,26 H111 V61 H146 V83 H111 V176 H89 V83 H54 V61 H89 Z"
    out = f'''<g transform="translate({tx} {ty}) scale({s})">
  <defs>
    <clipPath id="{uid}-clip"><circle cx="100" cy="100" r="{R}"/></clipPath>
    <linearGradient id="{uid}-fade" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0.35"/>
    </linearGradient>
    <mask id="{uid}-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">
      <rect x="0" y="72" width="200" height="128" fill="url(#{uid}-fade)"/>
    </mask>
  </defs>
  <g clip-path="url(#{uid}-clip)">
    <g stroke="{GOLD}" stroke-width="1.3" stroke-linecap="round" opacity="0.55">{"".join(light)}</g>
    <g mask="url(#{uid}-mask)">
      <path d="{wedge(94, 128)}" fill="{RAY_BLUE}"/>
      <path d="{wedge(52, 86)}" fill="{RAY_RED}"/>
    </g>
  </g>
  {f'<circle cx="100" cy="100" r="91" fill="none" stroke="{GOLD}" stroke-width="3.5"/>' if ring else ''}
  <path d="{cross}" fill="{RED}"/>
  {heart(92.5, 65.6, 15, GOLD)}
</g>'''
    return out


def svg_doc(w, h, body, bg=CREAM):
    bg_rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{bg_rect}{body}</svg>')


def name_width(size):
    return sum(measure(t, f, size) for t, f, _ in NAME)


def name_path(size, x, y, anchor="start"):
    if anchor == "middle":
        x -= name_width(size) / 2
    out = []
    for t, f, c in NAME:
        out.append(text_path(t, f, size, x, y, fill=c))
        x += measure(t, f, size)
    return "".join(out)


def divider(cx, y, half, color=GOLD):
    return (f'<g fill="{color}"><rect x="{cx - half}" y="{y - 0.75}" width="{half - 9}" height="1.5"/>'
            f'<rect x="{cx + 9}" y="{y - 0.75}" width="{half - 9}" height="1.5"/>'
            f'<path d="M{cx},{y - 4.5} L{cx + 4.5},{y} L{cx},{y + 4.5} L{cx - 4.5},{y} Z"/></g>')


# ---------- variação A: símbolo sozinho ----------
def logo_symbol(bg=CREAM):
    return svg_doc(600, 600, symbol("a", 30, 30, 2.7), bg)


# ---------- variação B: símbolo + nome ao lado ----------
def logo_horizontal(bg=CREAM):
    h = 300
    sym_size = 240
    body = [symbol("b", 30, 30, sym_size / 200)]
    x = 30 + sym_size + 44
    main_size = 112
    main_w = name_width(main_size)
    body.append(name_path(main_size, x, 170))
    body.append(f'<rect x="{x + 4}" y="214" width="56" height="1.6" fill="{GOLD}"/>')
    body.append(text_path(TAGLINE, "cormorant-500i", 32, x + 74, 224, fill=INK,
                          extra='opacity="0.78"'))
    w = int(x + main_w + 50)
    return svg_doc(w, h, "".join(body), bg)


# ---------- variação C: símbolo + nome embaixo ----------
def logo_stacked(bg=CREAM):
    w, h = 720, 680
    cx = w / 2
    sym_size = 330
    body = [symbol("c", cx - sym_size / 2, 40, sym_size / 200)]
    body.append(name_path(120, cx, 510, anchor="middle"))
    body.append(divider(cx, 565, 120))
    body.append(text_path(TAGLINE, "cormorant-500i", 34, cx, 625, anchor="middle", fill=INK,
                          extra='opacity="0.78"'))
    return svg_doc(w, h, "".join(body), bg)


def export(name, svg, scale=2):
    (SVG_DIR / f"{name}.svg").write_text(svg, encoding="utf-8")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(PNG_DIR / f"{name}.png"), scale=scale)


def main():
    SVG_DIR.mkdir(exist_ok=True)
    PNG_DIR.mkdir(exist_ok=True)
    export("logo-a-simbolo", logo_symbol())
    export("logo-b-horizontal", logo_horizontal())
    export("logo-c-vertical", logo_stacked())
    # versões com fundo transparente
    export("logo-a-simbolo-transparente", logo_symbol(bg=None))
    export("logo-b-horizontal-transparente", logo_horizontal(bg=None))
    export("logo-c-vertical-transparente", logo_stacked(bg=None))
    # teste de legibilidade pequena (recorte circular, como o YouTube mostra)
    for px in (48, 32):
        svg = svg_doc(200, 200, symbol("t", 0, 0, 1.0))
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(PNG_DIR / f"teste-simbolo-{px}px.png"),
                         output_width=px, output_height=px)
    print("ok:", sorted(p.name for p in SVG_DIR.iterdir()))


if __name__ == "__main__":
    main()
