// Google Hotels: node gh.js "<query>" checkin checkout out.json
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const [q,ci,co,out]=process.argv.slice(2);
  const b=await chromium.launch(); const ctx=await b.newContext({locale:'en-US'});
  await ctx.route(/play\.google\.com|ogads-pa/, r=>r.abort());
  const p=await ctx.newPage();
  const url=`https://www.google.com/travel/search?q=${encodeURIComponent(q)}&qs=&hl=en&curr=USD&checkin=${ci}&checkout=${co}`;
  await p.goto(url,{waitUntil:'networkidle',timeout:70000}); await p.waitForTimeout(3000);
  // try to set dates via URL param 'ts' is complex; read what is shown
  const txt=await p.evaluate(()=>document.body.innerText);
  fs.writeFileSync(out,JSON.stringify({url,txt},null,1)); console.log(txt.slice(0,3000)); await b.close();
})();
