// Genera informe/viaje_maceio_2027.pdf a partir de informe/index.html
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(__dirname, '../informe/index.html'), { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: `@page{size:A4 landscape;margin:10mm} body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    section{box-shadow:none;border:1px solid #e5e7eb;margin:8px 0} main{max-width:none} tr{break-inside:avoid}
    table{font-size:11px} .grid{grid-template-columns:repeat(3,1fr)} .card{break-inside:avoid} .ph img{height:110px} header{padding:16px 24px}` });
  await p.pdf({ path: path.resolve(__dirname, '../informe/viaje_maceio_2027.pdf'), format: 'A4', landscape: true, printBackground: true });
  await b.close();
})();
