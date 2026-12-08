"""Gera os arquivos do YouTube: foto de perfil (800x800) e banner (2560x1440).

Uso:  python3 scripts/build_youtube.py
"""
import math

import cairosvg

from build_logos import (CREAM, GOLD, INK, RED, SVG_DIR, PNG_DIR, TAGLINE,
                         divider, name_path, name_width, svg_doc, symbol)
from textpath import measure, text_path

HANDLE = "@altardecasa"


# ---------- Foto de perfil ----------
def profile():
    """800x800. O YouTube recorta um círculo inscrito (raio 400): o anel do
    símbolo fica em raio ~375, com folga, e a cruz ocupa o centro."""
    s = 4.1
    off = 400 - 100 * s
    body = (f'<defs><radialGradient id="pbg" cx="50%" cy="45%" r="60%">'
            f'<stop offset="0" stop-color="#FBF7F1"/><stop offset="1" stop-color="{CREAM}"/>'
            f'</radialGradient></defs><rect width="800" height="800" fill="url(#pbg)"/>'
            + symbol("p", off, off, s))
    return svg_doc(800, 800, body, bg=None)


# ---------- Banner ----------
W, H = 2560, 1440
SAFE = (507, 508, 1546, 423)  # área que aparece em todos os aparelhos


def beads(x0, x1, y, big_every=11):
    """Fio de terço: linha dourada com contas; uma conta maior a cada dezena."""
    out = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GOLD}" stroke-width="1.6" opacity="0.7"/>']
    n = int(abs(x1 - x0) // 26)
    step = (x1 - x0) / n
    for i in range(n + 1):
        cx = x0 + i * step
        big = i % big_every == 0
        r = 7.5 if big else 4.6
        fill = RED if big else GOLD
        out.append(f'<circle cx="{cx:.1f}" cy="{y}" r="{r}" fill="{fill}"/>')
    return "".join(out)


def banner():
    cx, cy = W / 2, H / 2
    parts = [f'''<defs>
  <radialGradient id="bbg" cx="50%" cy="50%" r="70%">
    <stop offset="0" stop-color="#FBF7F1"/><stop offset="0.55" stop-color="{CREAM}"/>
    <stop offset="1" stop-color="#E9DECD"/>
  </radialGradient>
  <radialGradient id="rayfade" cx="50%" cy="50%" r="50%">
    <stop offset="0.15" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.35" stop-color="#fff" stop-opacity="1"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <mask id="raymask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
    <rect x="{cx - 1400}" y="{cy - 1400}" width="2800" height="2800" fill="url(#rayfade)"/>
  </mask>
</defs>
<rect width="{W}" height="{H}" fill="url(#bbg)"/>''']

    # Raios de luz bem suaves vindos do centro (visíveis sobretudo na TV)
    rays = []
    for i in range(72):
        a = math.radians(i * 5)
        rays.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 1500 * math.cos(a):.1f}" '
                    f'y2="{cy + 1500 * math.sin(a):.1f}"/>')
    parts.append(f'<g mask="url(#raymask)" stroke="{GOLD}" stroke-width="2" opacity="0.22">{"".join(rays)}</g>')

    # Faixas vermelhas finas no alto e embaixo da área de desktop (y 508–931)
    for y in (SAFE[1] - 40, SAFE[1] + SAFE[3] + 40):
        parts.append(f'<rect x="0" y="{y - 1}" width="{W}" height="2" fill="{GOLD}" opacity="0.45"/>')

    # Bloco central: símbolo + nome + frase + temas, centralizado na área segura
    sym = 300
    gap = 64
    name_size = 150
    topics = "TERÇO  ·  MISERICÓRDIA ÀS 15H  ·  NOVENAS  ·  ORAÇÃO DA NOITE"
    text_w = max(name_width(name_size), measure(topics, "inter-600", 24, 0.12) + 6)
    group_w = sym + gap + text_w
    gx = cx - group_w / 2
    parts.append(symbol("bn", gx, cy - sym / 2, sym / 200))
    tx = gx + sym + gap
    parts.append(name_path(name_size, tx, cy + 8))
    parts.append(f'<rect x="{tx + 6}" y="{cy + 62}" width="70" height="2" fill="{GOLD}"/>')
    parts.append(text_path(TAGLINE, "cormorant-500i", 44, tx + 96, cy + 76, fill=INK,
                           extra='opacity="0.8"'))
    parts.append(text_path(topics, "inter-600", 24, tx + 6, cy + 140, tracking=0.12, fill=RED))

    # Fios de terço dos dois lados do bloco (na faixa do desktop)
    d = max(cx - gx, tx + name_width(name_size) - cx) + 90
    left_end, right_start = cx - d, cx + d
    parts.append(beads(80, left_end, cy))
    parts.append(beads(right_start, W - 80, cy))
    return svg_doc(W, H, "".join(parts), bg=None)


def banner_guides(svg):
    """Mesma arte com as áreas de recorte desenhadas, só para conferência."""
    g = (f'<g fill="none" stroke-width="4" font-family="sans-serif" font-size="30">'
         f'<rect x="0" y="508" width="{W}" height="423" stroke="#2a7" stroke-dasharray="20 12"/>'
         f'<rect x="{SAFE[0]}" y="{SAFE[1]}" width="{SAFE[2]}" height="{SAFE[3]}" stroke="#d22"/>'
         f'<text x="20" y="495" fill="#2a7" stroke="none">desktop (2560×423)</text>'
         f'<text x="{SAFE[0] + 10}" y="{SAFE[1] + SAFE[3] + 40}" fill="#d22" stroke="none">'
         f'área segura: celular e todos os aparelhos (1546×423)</text>'
         f'<text x="20" y="40" fill="#555" stroke="none">TV: imagem inteira (2560×1440)</text></g>')
    return svg.replace("</svg>", g + "</svg>")


def main():
    SVG_DIR.mkdir(exist_ok=True)
    PNG_DIR.mkdir(exist_ok=True)

    p = profile()
    (SVG_DIR / "perfil-800.svg").write_text(p, encoding="utf-8")
    cairosvg.svg2png(bytestring=p.encode(), write_to=str(PNG_DIR / "perfil-800.png"),
                     output_width=800, output_height=800)
    for px in (88, 48):
        cairosvg.svg2png(bytestring=p.encode(), write_to=str(PNG_DIR / f"teste-perfil-{px}px.png"),
                         output_width=px, output_height=px)

    b = banner()
    (SVG_DIR / "banner-2560x1440.svg").write_text(b, encoding="utf-8")
    cairosvg.svg2png(bytestring=b.encode(), write_to=str(PNG_DIR / "banner-2560x1440.png"),
                     output_width=W, output_height=H)
    cairosvg.svg2png(bytestring=banner_guides(b).encode(),
                     write_to=str(PNG_DIR / "banner-guias-conferencia.png"),
                     output_width=W, output_height=H)
    print("ok")


if __name__ == "__main__":
    main()
