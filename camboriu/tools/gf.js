// Google Flights scraper (USD, 1 adulto, economy). Uso: node gf.js queries.json out.json [concurrency]
// queries.json: [{id, q}]  donde q es la consulta en lenguaje natural de Google Flights
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const qs = JSON.parse(fs.readFileSync(process.argv[2]));
  const outFile = process.argv[3];
  const conc = +(process.argv[4] || 4);
  const done = fs.existsSync(outFile) ? JSON.parse(fs.readFileSync(outFile)) : [];
  const have = new Set(done.filter(d => d.rows && d.rows.length).map(d => d.id));
  const todo = qs.filter(q => !have.has(q.id));
  const b = await chromium.launch();
  const results = done.filter(d => have.has(d.id));
  let i = 0; let STOP = false;
  async function worker() {
    while (i < todo.length && !STOP) {
      const q = todo[i++];
      let res = null;
      for (let att = 0; att < 3; att++) {
        const ctx = await b.newContext({ locale: 'en-US' });
        await ctx.route(/play\.google\.com|ogads-pa/, r => r.abort());
        const p = await ctx.newPage();
        const url = `https://www.google.com/travel/flights?q=${encodeURIComponent(q.q)}&curr=USD&hl=en`;
        try {
          await p.goto(url, { waitUntil: 'networkidle', timeout: 70000 });
          await p.waitForTimeout(2500);
          if (await p.evaluate(() => /unusual traffic/i.test(document.body.innerText))) { process.stderr.write('Google mostró CAPTCHA: se detiene la búsqueda\n'); STOP = true; await ctx.close(); break; }
          const more = await p.$('button[aria-label*="more flights" i]');
          if (more) { await more.click().catch(()=>{}); await p.waitForTimeout(2500); }
          const rows = await p.$$eval('li', ls => ls.map(l => l.innerText.replace(/\n+/g, ' | ')).filter(t => /\$\d/.test(t) && / hr| min/.test(t) && t.includes(' | ')));
          const uniq = [...new Set(rows)];
          if (!uniq.length && att < 2) { await ctx.close(); continue; }
          const noRes = await p.$$eval('body', b => /No results returned|no flights/i.test(b[0].innerText));
          res = { id: q.id, q: q.q, url, rows: uniq, noRes, ts: new Date().toISOString() };
        } catch (e) { res = { id: q.id, q: q.q, url, err: e.message }; }
        await ctx.close(); break;
      }
      if (!res) break;
      await new Promise(r=>setTimeout(r,4000));
      results.push(res);
      fs.writeFileSync(outFile, JSON.stringify(results, null, 1));
      process.stderr.write(`${results.length}/${qs.length} ${q.id} ${res.rows ? res.rows.length : 'ERR'}\n`);
    }
  }
  await Promise.all(Array.from({ length: conc }, worker));
  await b.close();
})();
