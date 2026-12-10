const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [d,cu,mk,sk,out]=process.argv.slice(2);
const u=f=>'data:image/svg+xml;base64,'+fs.readFileSync(`${d}/${f}.svg`).toString('base64');
const W=+(process.env.RW||1400);const MG=+(process.env.MARGIN??20);const R=JSON.parse(fs.readFileSync(`${d}/rect.json`));const vbw=R.vb[2],vbh=R.vb[3];const sc=W/vbw;
const lay=(f,c,extra='')=>`<div style="position:absolute;inset:0;background:${c};-webkit-mask:url(${u(f)}) 0 0/100% 100% no-repeat;${extra}"></div>`;
const svgTxt=fs.readFileSync(`${d}/${cu}.svg`,'utf8');const m=svgTxt.match(/viewBox="([\d.\-]+) ([\d.\-]+) ([\d.]+) ([\d.]+)"/);
const ar=m?(+m[4]/+m[3]):0.57;
const html=`<body style="margin:0;background:#1d1f22"><div style="position:relative;width:${W}px;height:${W*ar}px;margin:40px">
<div style="position:absolute;left:${R.rect[0]*sc}px;top:${R.rect[1]*sc}px;width:${(R.rect[2]-R.rect[0])*sc}px;height:${(R.rect[3]-R.rect[1])*sc}px;background:#0f5a2a"></div>
${lay(cu,'#2f8a3c')}
${lay(mk,'#d9b54a')}
${lay(sk,'#f2f2ee')}
${lay('holes','#1d1f22')}
${fs.existsSync(d+'/bodies.svg')?`<img src="${u('bodies')}" style="position:absolute;inset:0;width:100%;height:100%">`:''}
</div></body>`;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:W+80,height:Math.ceil(W*ar+80)},deviceScaleFactor:1});
await p.setContent(html);await p.screenshot({path:out,clip:{x:40+R.rect[0]*sc-MG,y:40+R.rect[1]*sc-MG,width:(R.rect[2]-R.rect[0])*sc+2*MG,height:Math.floor((R.rect[3]-R.rect[1])*sc+2*MG)}});await b.close();})();
