// Booking.com: node booking.js "<ciudad>" checkin checkout out.json
const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const [ss,ci,co,out]=process.argv.slice(2);
  const b=await chromium.launch();
  const ctx=await b.newContext({locale:'en-US',userAgent:'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'});
  const p=await ctx.newPage();
  const url=`https://www.booking.com/searchresults.html?ss=${encodeURIComponent(ss)}&checkin=${ci}&checkout=${co}&group_adults=1&no_rooms=1&group_children=0&selected_currency=USD&lang=en-us&order=price`;
  await p.goto(url,{waitUntil:'domcontentloaded',timeout:60000});
  await p.waitForTimeout(6000);
  const cards=await p.$$eval('[data-testid="property-card"]',cs=>cs.map(c=>({
    name:(c.querySelector('[data-testid="title"]')||{}).innerText,
    price:(c.querySelector('[data-testid="price-and-discounted-price"]')||{}).innerText,
    taxes:(c.querySelector('[data-testid="taxes-and-charges"]')||{}).innerText,
    dist:(c.querySelector('[data-testid="distance"]')||{}).innerText,
    addr:(c.querySelector('[data-testid="address"]')||{}).innerText,
    score:(c.querySelector('[data-testid="review-score"]')||{}).innerText,
    link:(c.querySelector('a[data-testid="title-link"]')||{}).href})));
  const title=await p.title();
  fs.writeFileSync(out,JSON.stringify({url,title,cards},null,1));
  console.log(title,cards.length);
  await b.close();
})();
