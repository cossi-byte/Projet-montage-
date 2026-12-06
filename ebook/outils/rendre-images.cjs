// Usage : node rendre-images.cjs dossier-svg dossier-sortie dossier-outils
// Convertit les infographies SVG en PNG (pour l'EPUB) et produit la couverture PNG 1600 × 2560.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [dossier, sortie, outils] = process.argv.slice(2);
  const navigateur = await chromium.launch();
  for (const f of fs.readdirSync(dossier).filter(f => f.endsWith('.svg') && !f.startsWith('couverture'))) {
    const svg = fs.readFileSync(path.join(dossier, f), 'utf8');
    const [, w, h] = svg.match(/viewBox="0 0 (\d+) (\d+)"/);
    const page = await navigateur.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 2 });
    await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(sortie, f.replace('.svg', '.png')) });
    await page.close();
  }
  const couv = fs.readFileSync(path.join(outils, 'couverture.html'), 'utf8')
    .replace('<!--ASSIETTE-->', fs.readFileSync(path.join(dossier, 'couverture-assiette.svg'), 'utf8'));
  const css = fs.readFileSync(path.join(outils, 'couverture.css'), 'utf8');
  const page = await navigateur.newPage({ viewport: { width: 800, height: 1280 }, deviceScaleFactor: 2 });
  await page.setContent(`<html><head><style>html,body{margin:0}.couv{width:100vw;height:100vh}${css}</style></head><body>${couv}</body></html>`);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(sortie, 'couverture.png') });
  await navigateur.close();
})();
