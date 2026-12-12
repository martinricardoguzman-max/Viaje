const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2],{waitUntil:'load'});
await p.pdf({path:process.argv[3],format:'A4',landscape:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#666">Viaje FuelTech Velopark 2027 · consulta 12/12/2026 · pág. <span class="pageNumber"></span>/<span class="totalPages"></span></div>',margin:{top:'10mm',bottom:'14mm',left:'10mm',right:'10mm'}});
await b.close();})();
