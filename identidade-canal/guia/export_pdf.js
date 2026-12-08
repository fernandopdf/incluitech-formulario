// Exporta o guia em PDF A4 e gera uma imagem PNG de cada página para conferência.
// Uso: node export_pdf.js <entrada.html> <saida.pdf> <pasta-previa>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [src, pdf, prevDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(src));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });

  fs.mkdirSync(prevDir, { recursive: true });
  const pages = await page.$$('section.page');
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: path.join(prevDir, `pagina-${String(i + 1).padStart(2, '0')}.png`) });
  }
  // aviso se algum conteúdo passar do fim da página
  const overflow = await page.$$eval('section.page', els => els.map((el, i) => {
    const limit = el.getBoundingClientRect().bottom - 22 * 3.78;
    const kids = [...el.children].filter(c => c.tagName !== 'FOOTER');
    const max = Math.max(...kids.map(c => c.getBoundingClientRect().bottom));
    return max > limit ? `página ${i + 1}: passa ${(max - limit).toFixed(0)}px da margem` : null;
  }).filter(Boolean));
  if (overflow.length) console.log('ATENÇÃO:', overflow.join('; '));
  await browser.close();
})();
