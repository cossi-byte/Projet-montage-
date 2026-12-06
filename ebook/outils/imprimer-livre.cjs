// Usage : node imprimer-livre.cjs entree.html sortie.pdf
// Imprime le livre avec Chromium : format et marges définis par la feuille de style (@page),
// signets PDF générés à partir des titres, PDF balisé pour l'accessibilité.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [entree, sortie] = process.argv.slice(2);
  const navigateur = await chromium.launch();
  const page = await navigateur.newPage();
  await page.goto('file://' + path.resolve(entree), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: sortie, preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: false, outline: true, tagged: true,
  });
  await navigateur.close();
})();
