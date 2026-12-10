const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [views, outPrefix] = [JSON.parse(process.argv[2]), process.argv[3]];
  const three = fs.readFileSync(path.join(process.env.THREE_DIR, 'three.module.js'), 'utf8');
  const threeUrl = 'data:text/javascript;base64,' + Buffer.from(three).toString('base64');
  const b64 = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  for (const [name, v] of Object.entries(views)) {
    const p = await b.newPage({viewport: {width: 1600, height: 1000}});
    p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
    p.on('pageerror', e => console.log('pageerror:', e.message));
    const html = `<html><body style="margin:0"><script type="importmap">{"imports":{"three":"${threeUrl}"}}</script>
<script>window.DATA=${fs.readFileSync('comps.json')};window.TEX_TOP="${b64('tex_top.png')}";window.TEX_BOT="${b64('tex_bot.png')}";window.VIEW=${JSON.stringify(v)};</script>
<script type="module">${fs.readFileSync('scene.js', 'utf8')}</script></body></html>`;
    await p.setContent(html); await p.waitForFunction(() => window.renderNow, null, {timeout: 60000});
    await p.waitForTimeout(1500); await p.evaluate(() => window.renderNow());
    await p.screenshot({path: `${outPrefix}_${name}.png`}); await p.close();
  }
  await b.close();
})();
