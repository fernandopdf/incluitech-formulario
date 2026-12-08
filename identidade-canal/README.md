# Identidade visual — Altar de Casa (@altardecasa)

Tudo é desenhado em SVG (sem fotos nem imagens de terceiros) e os textos são convertidos em curvas
a partir das fontes `@fontsource/cormorant-garamond` e `@fontsource/inter`.

## Gerar de novo

```bash
npm install
pip install cairosvg fonttools
python3 scripts/build_logos.py     # símbolo e logos A, B, C
python3 scripts/build_youtube.py   # foto de perfil e banner
```

## Arquivos para subir no YouTube

- `png/perfil-800.png`: foto de perfil (800 × 800)
- `png/banner-2560x1440.png`: banner do canal (2560 × 1440)
- `png/banner-guias-conferencia.png`: o banner com as áreas de recorte marcadas; serve só para conferir, não suba este

Logo escolhido: **variação C** (`svg/logo-c-vertical.svg`).

## Guia "Terço Meditado em 7 Dias"

- `guia/terco-meditado-7-dias.pdf`: PDF A4 pronto para imprimir ou enviar (12 páginas)
- `guia/terco-meditado-7-dias.html`: mesma versão em HTML, com as fontes embutidas
- `guia/conteudo.py`: o texto do guia; edite aqui e rode `python3 guia/build_guia.py`
