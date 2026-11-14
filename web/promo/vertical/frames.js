const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + process.cwd() + '/promo.html'); await p.evaluate(() => window.ready);
  const ts = [2.6, 6.9, 10.6, 13.0, 17.2, 19.4, 22.6, 25.6, 29.5];
  for (const t of ts) { await p.evaluate(t => render(t), t); await p.screenshot({ path: `f-${t}.jpg`, type: 'jpeg', quality: 85 }); }
  await b.close();
})();
