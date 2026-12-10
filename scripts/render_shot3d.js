const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const ROOT = __dirname;
const types = {'.html':'text/html','.js':'text/javascript','.png':'image/png','.glb':'model/gltf-binary'};
(async () => {
  const views = JSON.parse(process.argv[2]);
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--ignore-gpu-blocklist']});
  for (const [name, q] of Object.entries(views)) {
    const p = await b.newPage({viewport: {width: 2400, height: 1500}});
    p.on('console', m => { if (m.type() === 'error') console.log(name, 'console:', m.text()); });
    p.on('pageerror', e => console.log(name, 'pageerror:', e.message));
    await p.route('http://board.local/**', r => {
      const f = path.join(ROOT, decodeURIComponent(new URL(r.request().url()).pathname));
      if (!f.startsWith(ROOT) || !fs.existsSync(f)) return r.fulfill({status: 404});
      r.fulfill({status: 200, body: fs.readFileSync(f), contentType: types[path.extname(f)] || 'application/octet-stream'});
    });
    await p.goto('http://board.local/scene.html?' + q);
    await p.waitForFunction(() => window.DONE, null, {timeout: 180000});
    await p.screenshot({path: path.join(ROOT, `out_${name}.png`), omitBackground: true});
    await p.close(); console.log('ok', name);
  }
  await b.close();
})();
