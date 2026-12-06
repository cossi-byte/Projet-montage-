// Usage : node imprimer-pdf.cjs entree.html sortie.pdf
const { chromium } = require('playwright');
(async () => {
  const [entree, sortie] = process.argv.slice(2);
  const navigateur = await chromium.launch();
  const page = await navigateur.newPage();
  await page.goto('file://' + require('path').resolve(entree), { waitUntil: 'networkidle' });
  await page.pdf({
    path: sortie, format: 'A5', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font-family:Inter,sans-serif;font-size:7pt;color:#888;">L\'Assiette qui protège — <span class="pageNumber"></span></div>',
    margin: { top: '15mm', bottom: '17mm', left: '13mm', right: '13mm' },
  });
  await navigateur.close();
})();
