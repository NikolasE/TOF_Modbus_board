// runs in browser; expects window.DATA, window.TEX_TOP, window.TEX_BOT, window.VIEW
import * as THREE from 'three';
const D = window.DATA, [BW, BH] = D.board, T = 1.6;
const W = 1600, H = 1000;
const r = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true});
r.setSize(W, H); r.setPixelRatio(1); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
r.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(r.domElement);
const s = new THREE.Scene(); s.background = new THREE.Color(0x26282c);
const cam = new THREE.PerspectiveCamera(32, W / H, 1, 1000);
const V = window.VIEW; cam.position.set(...V.pos); cam.lookAt(...V.look);
s.add(new THREE.HemisphereLight(0xffffff, 0x30343a, 1.1));
const dl = new THREE.DirectionalLight(0xffffff, 2.2); dl.position.set(-25, 60, 35); dl.castShadow = true;
dl.shadow.mapSize.set(4096, 4096); Object.assign(dl.shadow.camera, {left: -40, right: 40, top: 40, bottom: -40, near: 1, far: 200});
dl.shadow.bias = -0.0004; s.add(dl);
const fill = new THREE.DirectionalLight(0xbfd4ff, 0.6); fill.position.set(30, 20, -30); s.add(fill);
const tl = new THREE.TextureLoader();
const tt = tl.load(window.TEX_TOP), tb = tl.load(window.TEX_BOT);
[tt, tb].forEach(t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; });
const side = new THREE.MeshStandardMaterial({color: 0x1d5a2c, roughness: 0.8});
const edge = new THREE.MeshStandardMaterial({color: 0xc9b98a, roughness: 0.9});
const board = new THREE.Mesh(new THREE.BoxGeometry(BW, T, BH), [edge, edge,
  new THREE.MeshStandardMaterial({map: tt, roughness: 0.55, metalness: 0.05}),
  new THREE.MeshStandardMaterial({map: tb, roughness: 0.6}), edge, edge]);
board.position.y = -T / 2; board.receiveShadow = true; board.castShadow = true; s.add(board);
// ground plane for shadow
const g = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.ShadowMaterial({opacity: 0.35}));
g.rotation.x = -Math.PI / 2; g.position.y = -T - 4; g.receiveShadow = true; s.add(g);
const M = c => new THREE.MeshStandardMaterial(c);
const mat = {
  black: M({color: 0x1b1c1e, roughness: 0.6}), ic: M({color: 0x222326, roughness: 0.75}),
  metal: M({color: 0xd4d4d4, metalness: 0.9, roughness: 0.3}), gold: M({color: 0xd9b54a, metalness: 0.9, roughness: 0.3}),
  cap: M({color: 0xb08656, roughness: 0.7}), nylon: M({color: 0xf1ece0, roughness: 0.6}), cavity: M({color: 0x3a3833, roughness: 0.9}),
  white: M({color: 0xf5f5f2, roughness: 0.4}), lens: M({color: 0x2c2238, roughness: 0.15, metalness: 0.3}),
  diff: M({color: 0xf3efe2, roughness: 0.2, transparent: true, opacity: 0.9}),
};
const P = (x, y) => [x - BW / 2, y - BH / 2];
function box(x0, y0, x1, y1, z0, z1, m) {
  const [ax, az] = P((x0 + x1) / 2, (y0 + y1) / 2);
  const o = new THREE.Mesh(new THREE.BoxGeometry(Math.abs(x1 - x0), z1 - z0, Math.abs(y1 - y0)), m);
  o.position.set(ax, (z0 + z1) / 2, az); o.castShadow = true; o.receiveShadow = true; s.add(o); return o;
}
function cyl(x, y, rad, z0, z1, m) {
  const [ax, az] = P(x, y); const o = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, z1 - z0, 32), m);
  o.position.set(ax, (z0 + z1) / 2, az); o.castShadow = true; s.add(o); return o;
}
for (const c of D.comps) {
  const [x0, y0, x1, y1] = c.box, fp = c.fp, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, horiz = (x1 - x0) >= (y1 - y0);
  if (/^(R_|C_|LED_0603|Fuse_)/.test(fp)) {
    const h = fp.startsWith('R_') ? 0.45 : fp.includes('0805') ? 1.0 : 0.8;
    const body = fp.startsWith('R_') ? mat.black : fp.startsWith('LED') ? mat.white : mat.cap;
    const L = horiz ? x1 - x0 : y1 - y0, e = 0.2 * L;
    if (horiz) { box(x0, y0, x0 + e, y1, 0, h, mat.metal); box(x1 - e, y0, x1, y1, 0, h, mat.metal); box(x0 + e, y0, x1 - e, y1, 0, h * 0.98, body); }
    else { box(x0, y0, x1, y0 + e, 0, h, mat.metal); box(x0, y1 - e, x1, y1, 0, h, mat.metal); box(x0, y0 + e, x1, y1 - e, 0, h * 0.98, body); }
  } else if (fp.startsWith('D_SOD')) {
    for (const [px, py, w, hh] of c.pads) box(px - w * 0.3, py - hh * 0.3, px + w * 0.3, py + hh * 0.3, 0, 0.2, mat.metal);
    box(x0, y0, x1, y1, 0.05, 1.0, mat.ic);
  } else if (/^(TSSOP|SOIC|SOT-23)/.test(fp)) {
    const h = fp.startsWith('SOIC') ? 1.5 : 1.0;
    for (const [px, py, w, hh] of c.pads) box(px - w * 0.35, py - hh * 0.25, px + w * 0.35, py + hh * 0.25, 0, 0.25, mat.metal);
    box(x0, y0, x1, y1, 0.08, h, mat.ic);
    const p1 = c.pads.find(p => p[4] === '1'); if (p1) cyl(cx + (p1[0] - cx) * 0.6, cy + (p1[1] - cy) * 0.6, 0.18, h, h + 0.01, mat.black);
  } else if (fp.startsWith('ST_VL53')) {
    box(cx - 2.2, cy - 1.2, cx + 2.2, cy + 1.2, 0, 1.0, mat.black);
    cyl(cx - 1.1, cy, 0.42, 1.0, 1.03, mat.lens); cyl(cx + 1.1, cy, 0.42, 1.0, 1.03, mat.lens);
  } else if (fp.includes('PLCC4')) {
    box(x0, y0, x1, y1, 0, 0.9, mat.white); cyl(cx, cy, 0.65, 0.9, 0.92, mat.diff);
  } else if (fp.startsWith('JST_PH')) {
    const [dx, dy] = c.dir, HT = 4.8;
    for (const [px, py, w, hh, n] of c.pads) {
      if (n === 'MP') box(px - w * 0.4, py - hh * 0.4, px + w * 0.4, py + hh * 0.4, 0, 1.2, mat.metal);
      else box(px - w * 0.18, py - hh * 0.45, px + w * 0.18, py + hh * 0.45, 0, 0.2, mat.metal);
    }
    box(x0, y0, x1, y1, 0, HT, mat.nylon);
    // opening on the face pointing (dx, dy)
    const inset = 0.6, depthF = 0.02;
    if (Math.abs(dx) > 0.5) {
      const fx = dx > 0 ? x1 : x0;
      box(fx - depthF, y0 + inset, fx + depthF, y1 - inset, 0.7, HT - 0.7, mat.cavity);
      const pins = c.pads.filter(p => p[4] !== 'MP');
      for (const p of pins) box(fx - 0.05, p[1] - 0.25, fx + 0.05, p[1] + 0.25, 2.1, 2.6, mat.gold);
    } else {
      const fy = dy > 0 ? y1 : y0;
      box(x0 + inset, fy - depthF, x1 - inset, fy + depthF, 0.7, HT - 0.7, mat.cavity);
    }
  } else if (fp.startsWith('PinHeader')) {
    const xs = c.pads.map(p => p[0]), ys = c.pads.map(p => p[1]);
    box(Math.min(...xs) - 0.635, Math.min(...ys) - 0.5, Math.max(...xs) + 0.635, Math.max(...ys) + 0.5, 0, 1.0, mat.black);
    for (const [px, py] of c.pads) box(px - 0.2, py - 0.2, px + 0.2, py + 0.2, 0, 4.0, mat.gold);
  }
}
r.render(s, cam);
tt.onload = tb.onload = null;
window.renderNow = () => { r.render(s, cam); return true; };
