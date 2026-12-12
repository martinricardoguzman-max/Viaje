// Google Hotels with dates set via UI. node gh2.js "<query>" "Fri, Apr 9" "Sun, Apr 11" out.json
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const [q,ci,co,out]=process.argv.slice(2);
  const b=await chromium.launch(); const ctx=await b.newContext({locale:'en-US'});
  await ctx.route(/play\.google\.com|ogads-pa|googleusercontent|maps\.gstatic/, r=>r.abort());
  const p=await ctx.newPage();
  await p.goto(`https://www.google.com/travel/search?q=${encodeURIComponent(q)}&hl=en&curr=USD`,{waitUntil:'networkidle',timeout:70000});
  const inp=p.locator('input[aria-label="Check-in"]').first();
  await inp.click(); await p.waitForTimeout(1000);
  const inp2=p.locator('input[aria-label="Check-in"]').last();
  await inp2.fill(ci); await inp2.press('Enter'); await p.waitForTimeout(500);
  const out2=p.locator('input[aria-label="Check-out"]').last();
  await out2.fill(co); await out2.press('Enter'); await p.waitForTimeout(500);
  const btns=await p.$$('button'); for (const bt of btns){ const t=(await bt.innerText().catch(()=>''))||''; if(/^Done$/.test(t.trim()) && await bt.isVisible()){ await bt.click(); break; } }
  await p.waitForTimeout(6000); await p.screenshot({path: out+".png"});
  const txt=await p.evaluate(()=>document.body.innerText);
  const vals=await p.$$eval('input[aria-label="Check-in"],input[aria-label="Check-out"]',i=>i.map(x=>x.value));
  fs.writeFileSync(out,JSON.stringify({q,ci,co,vals,url:p.url(),txt},null,1)); console.log(vals, p.url().slice(0,200)); await b.close();
})();
