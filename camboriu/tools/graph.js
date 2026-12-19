// Google Flights price graph: node graph.js "<query>" out.json
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const [q,out]=process.argv.slice(2);
const b=await chromium.launch();const ctx=await b.newContext({locale:'en-US'});
await ctx.route(/play\.google\.com|ogads-pa/, r=>r.abort());
const p=await ctx.newPage();
const url='https://www.google.com/travel/flights?q='+encodeURIComponent(q)+'&curr=USD&hl=en';
await p.goto(url,{waitUntil:'networkidle',timeout:70000});await p.waitForTimeout(2000);
if (await p.evaluate(()=>/unusual traffic/i.test(document.body.innerText))){console.log('CAPTCHA');process.exit(2);}
const btn=p.getByRole('button',{name:/Price graph/i}).first();
await btn.click();await p.waitForTimeout(5000);
const labels=await p.$$eval('[aria-label]',els=>els.map(e=>e.getAttribute('aria-label')).filter(a=>/\$|US\$/.test(a)&&/20\d\d|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec/.test(a)));
const txt=await p.evaluate(()=>document.body.innerText);
fs.writeFileSync(out,JSON.stringify({q,url,labels,txt},null,1));
console.log(labels.length);console.log(labels.slice(0,10).join('\n'));await b.close();})();
