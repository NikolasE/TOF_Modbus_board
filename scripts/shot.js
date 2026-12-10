const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [svg,out,w]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+(w||1400),height:600},deviceScaleFactor:1});
await p.setContent(`<body style="margin:0;background:#fff"><img src="data:image/svg+xml;base64,${fs.readFileSync(svg).toString('base64')}" style="width:${w||1400}px"></body>`);
await p.screenshot({path:out,fullPage:true});await b.close();})();
