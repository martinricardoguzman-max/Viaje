const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({locale:'es-AR'});const p=await ctx.newPage();
await p.goto(process.argv[2],{waitUntil:'domcontentloaded',timeout:70000});
await p.waitForTimeout(+(process.argv[3]||8000));const t=await p.evaluate(()=>document.body.innerText);console.log(p.url().slice(0,150));console.log(t.slice(0,1500));await b.close();})();
