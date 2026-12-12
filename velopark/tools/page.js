const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const [url,out,wait]=process.argv.slice(2);
  const b=await chromium.launch(); const ctx=await b.newContext({locale:'es-AR',userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'});
  const p=await ctx.newPage();
  await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(+(wait||25000));
  const txt=await p.evaluate(()=>document.body.innerText);
  await p.screenshot({path:out+'.png'});
  fs.writeFileSync(out,JSON.stringify({url,title:await p.title(),txt})); console.log(await p.title()); console.log(txt.slice(0,3000)); await b.close();
})();
