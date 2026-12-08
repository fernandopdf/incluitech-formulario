"""Diagrama o guia "Terço Meditado em 7 Dias" em HTML (A4) e exporta o PDF com Playwright.

Uso:  python3 guia/build_guia.py
"""
import base64
import html
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))

from build_logos import GOLD, INK, RED, TAGLINE, divider, name_path, name_width, symbol  # noqa: E402
from textpath import text_path  # noqa: E402
import conteudo as C  # noqa: E402

FONTS = ROOT / "node_modules" / "@fontsource"
FONT_FACES = [
    ("Cormorant Garamond", 500, "normal", "cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2"),
    ("Cormorant Garamond", 600, "normal", "cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2"),
    ("Cormorant Garamond", 500, "italic", "cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2"),
    ("Cormorant Garamond", 600, "italic", "cormorant-garamond/files/cormorant-garamond-latin-600-italic.woff2"),
    ("Inter", 400, "normal", "inter/files/inter-latin-400-normal.woff2"),
    ("Inter", 500, "normal", "inter/files/inter-latin-500-normal.woff2"),
    ("Inter", 600, "normal", "inter/files/inter-latin-600-normal.woff2"),
]


def font_css():
    out = []
    for fam, w, st, path in FONT_FACES:
        b64 = base64.b64encode((FONTS / path).read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};"
                   f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "\n".join(out)


def esc(t):
    return html.escape(t, quote=False)


# ---------- peças gráficas ----------
def logo_vertical(uid, width_px):
    """Logo C (símbolo + nome embaixo), texto em curvas."""
    w, h = 720, 650
    cx = w / 2
    sym = 330
    body = [symbol(uid, cx - sym / 2, 20, sym / 200),
            name_path(120, cx, 490, anchor="middle"),
            divider(cx, 545, 120),
            text_path(TAGLINE, "cormorant-500i", 34, cx, 605, anchor="middle", fill=INK,
                      extra='opacity="0.78"')]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{width_px}">'
            + "".join(body) + "</svg>")


def logo_horizontal_small(uid, height_px):
    w, h = 640, 200
    body = [symbol(uid, 0, 0, 1.0), name_path(96, 228, 128)]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" height="{height_px}">'
            + "".join(body) + "</svg>")


def mark(uid, size):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{size}" '
            f'height="{size}">{symbol(uid, 0, 0, 1.0)}</svg>')


def bead_rule(width=420, n=21):
    """Fio de contas decorativo."""
    step = width / (n - 1)
    beads = []
    for i in range(n):
        big = i in (0, n // 2, n - 1)
        beads.append(f'<circle cx="{i * step + 8:.1f}" cy="8" r="{5 if big else 2.8}" '
                     f'fill="{RED if big else GOLD}"/>')
    return (f'<svg class="beadrule" viewBox="0 0 {width + 16} 16" width="{width + 16}" height="16">'
            f'<line x1="8" y1="8" x2="{width + 8}" y2="8" stroke="{GOLD}" stroke-width="1" opacity=".7"/>'
            + "".join(beads) + "</svg>")


def rosary_diagram():
    """Esquema do terço com os passos numerados (1 a 7).
    Laço: medalha, depois 10 pequenas + 1 grande (x4) e a última dezena.
    Pingente (de baixo para cima): cruz, grande, 3 pequenas, grande, medalha."""
    W, H = 320, 470
    cx, cy, R = 165, 170, 118
    seq = []
    for d in range(5):
        seq += ["s"] * 10
        if d < 4:
            seq.append("b")
    slots = len(seq) + 2  # + medalha + um espaço vazio do outro lado dela
    parts = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity=".7"/>']
    pos = {}
    for k in range(slots):
        a = math.radians(90 + k * 360 / slots)  # a partir da medalha, subindo pela esquerda
        pos[k] = (cx + R * math.cos(a), cy + R * math.sin(a))
    for i, kind in enumerate(seq):
        x, y = pos[i + 1]
        big = kind == "b"
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 if big else 4.2}" '
                     f'fill="{RED if big else GOLD}"/>')
    mx, my = pos[0]
    parts.append(f'<circle cx="{mx}" cy="{my}" r="10" fill="#fff" stroke="{RED}" stroke-width="2.4"/>')
    parts.append(f'<circle cx="{mx}" cy="{my}" r="3.2" fill="{GOLD}"/>')
    py = my + 10
    parts.append(f'<line x1="{mx}" y1="{py}" x2="{mx}" y2="{py + 150}" stroke="{GOLD}" stroke-width="1.2" opacity=".7"/>')
    ys = {"big2": py + 22, "s1": py + 44, "s2": py + 60, "s3": py + 76, "big1": py + 100}
    for key, y in ys.items():
        big = key.startswith("big")
        parts.append(f'<circle cx="{mx}" cy="{y}" r="{7 if big else 4.2}" fill="{RED if big else GOLD}"/>')
    cyc = py + 130
    parts.append(f'<path d="M{mx - 4},{cyc - 14} h8 v10 h10 v8 h-10 v24 h-8 v-24 h-10 v-8 h10 Z" fill="{RED}"/>')

    def callout(n, x, y, tx, ty, r=12, fs=13):
        return (f'<line x1="{x}" y1="{y}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width=".8" opacity=".45"/>'
                f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="{RED}"/>'
                f'<text x="{tx}" y="{ty + fs * 0.36:.1f}" text-anchor="middle" font-family="Inter" font-weight="600" '
                f'font-size="{fs}" fill="#fff">{n}</text>')

    parts.append(callout("1 e 2", mx + 12, cyc + 4, mx + 72, cyc + 4, r=19, fs=10.5))
    parts.append(callout("3", mx + 8, ys["s2"], mx + 72, ys["s2"]))
    parts.append(callout("4", mx - 9, ys["big2"], mx - 72, ys["big2"]))
    dx, dy = pos[6]
    parts.append(callout("5", dx - 6, dy, dx - 36, dy))
    tx, ty = pos[len(seq) // 2 + 1]
    parts.append(callout("6", tx, ty - 8, tx, ty - 34))
    parts.append(callout("7", mx + 11, my, mx + 72, my + 2))
    a0, a1 = math.radians(112), math.radians(150)
    r2 = R - 22
    p0 = (cx + r2 * math.cos(a0), cy + r2 * math.sin(a0))
    p1 = (cx + r2 * math.cos(a1), cy + r2 * math.sin(a1))
    parts.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r2},{r2} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" '
                 f'fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#arrow)" opacity=".8"/>')
    defs = (f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            + defs + "".join(parts) + "</svg>")


# ---------- páginas ----------
def footer(n):
    return (f'<footer><span>Altar de Casa · @altardecasa</span>'
            f'<span class="fmark">{mark(f"f{n}", 14)}</span><span>{n}</span></footer>')


def page(inner, n=None, cls=""):
    return f'<section class="page {cls}">{inner}{footer(n) if n else ""}</section>'


def capa():
    return page(f'''
<div class="cover">
  <div class="cover-logo">{logo_vertical("capa", 300)}</div>
  <div class="cover-title">
    <p class="eyebrow">guia gratuito</p>
    <h1>{esc(C.TITULO)}</h1>
    {bead_rule(300, 21)}
    <p class="lead">{esc(C.SUBTITULO)}</p>
  </div>
  <p class="cover-foot">youtube.com/@altardecasa</p>
</div>''', cls="cream")


def como_usar(n):
    passos = "".join(f'<li><span class="num">{i}</span><span>{esc(t)}</span></li>'
                     for i, t in enumerate(C.PASSOS, 1))
    paras = "".join(f"<p>{esc(p)}</p>" for p in C.COMO_USAR)
    return page(f'''
<header class="sec"><p class="eyebrow">antes de começar</p><h2>Como usar este guia</h2></header>
<div class="intro">{paras}</div>
<h3 class="h3rule">Como rezar o terço, passo a passo</h3>
<div class="steps-wrap">
  <div>
    <p class="muted">{esc(C.PASSO_INTRO)}</p>
    <ol class="steps">{passos}</ol>
    <p class="note">{esc(C.PASSO_NOTA)}</p>
  </div>
  <figure class="rosary">{rosary_diagram()}<figcaption>Comece pela cruz e siga as contas no sentido da seta. Os números são os passos ao lado.</figcaption></figure>
</div>''', n)


def oracoes(n):
    items = "".join(f'<div class="prayer"><h4>{esc(t)}</h4><p>{esc(x)}</p></div>' for t, x in C.ORACOES)
    return page(f'''
<header class="sec"><p class="eyebrow">para ter à mão</p><h2>As orações do terço</h2></header>
<div class="prayers">{items}</div>''', n)


def dia(d, n):
    num, semana, tema, misterios, intro, lista, pergunta = d
    ms = []
    for i, (t, ref, med) in enumerate(lista, 1):
        refh = f'<span class="ref">{esc(ref)}</span>' if ref else ""
        ms.append(f'<li><span class="bead">{i}</span><div><h4>{esc(t)}{refh}</h4>'
                  f'<p>{esc(med)}</p></div></li>')
    return page(f'''
<header class="day">
  <div class="daynum"><span>Dia</span><b>{num}</b></div>
  <div class="dayhead">
    <p class="eyebrow">{esc(semana)} · {esc(misterios)}</p>
    <h2>{esc(tema[0].upper() + tema[1:])}</h2>
  </div>
  <div class="daymark">{mark(f"d{num}", 64)}</div>
</header>
<p class="dayintro">{esc(intro)}</p>
<ol class="mysteries">{"".join(ms)}</ol>
<div class="takeaway">
  <p class="label">Para levar no coração</p>
  <p class="question">{esc(pergunta)}</p>
</div>
<div class="intention">
  <p class="label">Minha intenção de hoje</p>
  <div class="lines"><i></i><i></i><i></i><i></i></div>
</div>''', n)


def depois(n):
    paras = "".join(f"<p>{p}</p>" for p in C.DEPOIS)
    return page(f'''
<div class="closing">
  {mark("end", 120)}
  <p class="eyebrow">e agora?</p>
  <h2>Depois dos 7 dias</h2>
  {bead_rule(260, 15)}
  <div class="closing-text">{paras}</div>
  <p class="blessing">{esc(C.BENCAO)}</p>
</div>''', n)


def contracapa():
    return page(f'''
<div class="back">
  {logo_vertical("back", 240)}
  <p class="back-cta">Terço rezado todo domingo no YouTube</p>
  <p class="back-handle">@altardecasa</p>
</div>''', cls="cream")


CSS = """
@page { size: A4; margin: 0; }
:root { --red:#7A1F2B; --cream:#F5EFE6; --gold:#C8A24A; --ink:#1E1A1A; }
* { box-sizing: border-box; }
html, body { margin:0; padding:0; background:#d9d2c6; }
body { font-family: Inter, sans-serif; color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width:210mm; height:297mm; background:#fff; position:relative; overflow:hidden;
        padding: 18mm 20mm 22mm; margin: 0 auto 8mm; page-break-after: always; break-after: page; }
@media print { .page { margin:0; } body { background:#fff; } }
.page.cream { background: var(--cream); }
h1, h2, h3, h4 { font-family: 'Cormorant Garamond', serif; font-weight:600; margin:0; }
.eyebrow { font: 600 8.5pt/1 Inter; letter-spacing:.16em; text-transform:uppercase; color:var(--red); margin:0 0 3mm; }
p { margin:0; }
footer { position:absolute; left:20mm; right:20mm; bottom:10mm; display:flex; align-items:center;
         justify-content:space-between; font-size:8pt; color:#7d736a; border-top:.6pt solid #e6dccb; padding-top:3mm; }
footer .fmark { position:absolute; left:50%; transform:translateX(-50%); top:2mm; }

/* capa */
.cover { height:100%; display:flex; flex-direction:column; align-items:center; text-align:center; padding-top:16mm; }
.cover-logo svg { display:block; }
.cover-title { margin-top:14mm; display:flex; flex-direction:column; align-items:center; }
.cover h1 { font-size:40pt; line-height:1.05; color:var(--ink); margin-bottom:6mm; }
.cover .lead { font: italic 500 15pt/1.45 'Cormorant Garamond'; max-width:130mm; margin-top:6mm; color:#3a3232; }
.cover-foot { margin-top:auto; font: 500 9pt Inter; letter-spacing:.08em; color:var(--red); }

/* seções */
header.sec { border-bottom:.8pt solid var(--gold); padding-bottom:4mm; margin-bottom:6mm; }
header.sec h2 { font-size:28pt; line-height:1.05; }
.intro p { font-size:11pt; line-height:1.6; margin-bottom:2.6mm; }
.h3rule { font-size:18pt; margin:7mm 0 3mm; color:var(--red); }
.muted { font-size:10pt; color:#5c534c; margin-bottom:3mm; font-style:italic; }
.steps-wrap { display:grid; grid-template-columns: 1fr 70mm; gap:6mm; align-items:start; }
.steps { list-style:none; padding:0; margin:0; }
.steps li { display:flex; gap:3mm; font-size:11pt; line-height:1.5; margin-bottom:2.6mm; }
.steps .num { flex:0 0 6.4mm; height:6.4mm; border-radius:50%; background:var(--red); color:#fff;
              font:600 9pt/6.4mm Inter; text-align:center; margin-top:.2mm; }
.note { font-size:9.5pt; line-height:1.5; background:var(--cream); border-left:2.4pt solid var(--gold);
        padding:3mm 4mm; margin-top:3mm; }
.rosary { margin:0; text-align:center; }
.rosary svg { width:70mm; height:auto; }
.rosary figcaption { font-size:8.2pt; color:#6b625a; line-height:1.4; margin-top:1mm; }

/* orações */
.prayers { column-count:2; column-gap:9mm; }
.prayer { break-inside:avoid; margin-bottom:5mm; }
.prayer h4 { font-size:16.5pt; color:var(--red); margin-bottom:1mm; }
.prayer p { font: 500 13.6pt/1.42 'Cormorant Garamond'; }

/* dias */
header.day { display:flex; align-items:center; gap:6mm; padding-bottom:5mm; border-bottom:.8pt solid var(--gold); }
.daynum { width:24mm; height:24mm; border-radius:50%; background:var(--red); color:var(--cream);
          display:flex; flex-direction:column; align-items:center; justify-content:center; flex:0 0 auto; }
.daynum span { font: 600 7.5pt Inter; letter-spacing:.2em; text-transform:uppercase; opacity:.85; }
.daynum b { font: 600 30pt/0.95 'Cormorant Garamond'; }
.dayhead { flex:1; }
.dayhead h2 { font-size:32pt; line-height:1; }
.daymark { opacity:.95; }
.dayintro { font: italic 500 14.5pt/1.45 'Cormorant Garamond'; color:#3a3232; margin:5mm 0 4mm; }
.mysteries { list-style:none; margin:0; padding:0; }
.mysteries li { display:flex; gap:4mm; padding:3.3mm 0; border-bottom:.5pt dashed #e3d8c4; }
.mysteries li:last-child { border-bottom:0; }
.mysteries .bead { flex:0 0 7.5mm; height:7.5mm; border-radius:50%; background:var(--cream);
                   border:1.2pt solid var(--gold); color:var(--red); font:600 10pt/7mm Inter; text-align:center; }
.mysteries h4 { font-size:16.5pt; line-height:1.15; margin-bottom:1mm; }
.mysteries .ref { font: 500 9pt Inter; color:#8f7a45; letter-spacing:.03em; margin-left:2.5mm; white-space:nowrap; }
.mysteries p { font-size:11pt; line-height:1.5; }
.takeaway { margin-top:4mm; background:var(--cream); border-radius:3mm; padding:4mm 5mm; border-left:3pt solid var(--red); }
.label { font: 600 8pt Inter; letter-spacing:.14em; text-transform:uppercase; color:var(--red); margin-bottom:1.5mm; }
.question { font: italic 600 16.5pt/1.3 'Cormorant Garamond'; }
.intention { margin-top:5mm; }
.lines i { display:block; height:7.6mm; border-bottom:.7pt solid #cdbf9f; }

/* fechamento */
.closing { display:flex; flex-direction:column; align-items:center; text-align:center; padding-top:18mm; }
.closing svg:first-child { margin-bottom:6mm; }
.closing h2 { font-size:34pt; margin-bottom:5mm; }
.closing-text { margin-top:8mm; max-width:140mm; text-align:left; }
.closing-text p { font-size:11pt; line-height:1.65; margin-bottom:4mm; }
.placeholder { background:#fbeec4; padding:0 1.5mm; border-radius:1mm; font-weight:600; color:var(--red); }
.blessing { margin-top:10mm; font: italic 600 19pt/1.3 'Cormorant Garamond'; color:var(--red); }

/* contracapa */
.back { height:100%; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.back-cta { margin-top:12mm; font: italic 500 16pt 'Cormorant Garamond'; }
.back-handle { margin-top:2mm; font: 600 11pt Inter; letter-spacing:.08em; color:var(--red); }
"""


def build():
    n = 1
    pages = [capa()]
    n += 1
    pages.append(como_usar(n)); n += 1
    pages.append(oracoes(n)); n += 1
    for d in C.DIAS:
        pages.append(dia(d, n)); n += 1
    pages.append(depois(n)); n += 1
    pages.append(contracapa())
    doc = (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
           f'<title>{esc(C.TITULO)} · Altar de Casa</title>'
           f'<style>{font_css()}\n{CSS}</style></head><body>{"".join(pages)}</body></html>')
    out = HERE / "terco-meditado-7-dias.html"
    out.write_text(doc, encoding="utf-8")
    subprocess.run(["node", str(HERE / "export_pdf.js"), str(out),
                    str(HERE / "terco-meditado-7-dias.pdf"), str(HERE / "previa")], check=True)
    print("ok:", out)


if __name__ == "__main__":
    build()
