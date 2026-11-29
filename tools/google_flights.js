const { chromium } = require('playwright');
(async () => {
  const combos = JSON.parse(process.argv[2]);
  const b = await chromium.launch();
  const out = [];
  for (const [to,d1,d2,pax] of combos) { for (let att=0; att<3; att++) {
    const ctx = await b.newContext({ locale: 'en-US' });
    const p = await ctx.newPage();
    const url = `https://www.google.com/travel/flights?q=Flights%20to%20${to}%20from%20MDZ%20on%20${d1}%20through%20${d2}%20${pax||1}%20adults&curr=USD`;
    try {
      await p.goto(url, { waitUntil: 'networkidle', timeout: 70000 });
      await p.waitForTimeout(3000);
      const rows = await p.$$eval('li', ls => ls.map(l => l.innerText.replace(/\n+/g,' | ')).filter(t => /\$\d/.test(t) && /hr/.test(t)).slice(0,6));
      if (!rows.length && att<2) { await ctx.close(); continue; }
      out.push({to,d1,d2,pax:pax||1,url,rows: rows.filter(r=>r.includes(' | '))});
    } catch(e) { out.push({to,d1,d2,err:e.message,url}); }
    await ctx.close(); break;
  } }
  console.log(JSON.stringify(out));
  await b.close();
})();
