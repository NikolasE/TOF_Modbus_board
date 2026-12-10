import pcbnew, re, sys
pcb, edge_svg, out = sys.argv[1:4]
b = pcbnew.LoadBoard(pcb)
from edgeutil import edge_origin
vb, ox, oy, RECT = edge_origin(edge_svg, b)
S = []
def rect(x0,y0,x1,y1,fill,rx=0.05,extra=''):
    S.append(f'<rect x="{x0-ox:.3f}" y="{y0-oy:.3f}" width="{x1-x0:.3f}" height="{y1-y0:.3f}" rx="{rx}" fill="{fill}" {extra}/>')
def text(x,y,s,size,fill="#cfcfcf",rot=0):
    S.append(f'<text x="{x-ox:.3f}" y="{y-oy:.3f}" font-family="DejaVu Sans,Arial" font-size="{size}" fill="{fill}" text-anchor="middle" dominant-baseline="middle" transform="rotate({rot} {x-ox:.3f} {y-oy:.3f})">{s}</text>')
def fabbox(f):
    r = None
    for g in f.GraphicalItems():
        if g.GetLayer() == pcbnew.F_Fab and g.GetClass() != "PCB_TEXT" and g.GetClass()!="FP_TEXT":
            bx = g.GetBoundingBox(); q = (bx.GetX()/1e6, bx.GetY()/1e6, bx.GetRight()/1e6, bx.GetBottom()/1e6)
            r = q if r is None else (min(r[0],q[0]), min(r[1],q[1]), max(r[2],q[2]), max(r[3],q[3]))
    return r
shadow = 'filter="url(#sh)"'
for f in b.GetFootprints():
    ref = f.GetReference(); fp = str(f.GetFPID().GetLibItemName()); val = f.GetValue()
    bx = fabbox(f)
    if bx is None: continue
    x0,y0,x1,y1 = bx
    horiz = (x1-x0) >= (y1-y0); cx, cy = (x0+x1)/2, (y0+y1)/2
    rot = (f.GetOrientationDegrees()) % 360
    if "PLCC4" in fp:
        rect(x0,y0,x1,y1,"#f4f4f0",0.12,shadow)
        S.append(f'<circle cx="{cx-ox:.3f}" cy="{cy-oy:.3f}" r="0.62" fill="#e9e6d8" stroke="#cfcab5" stroke-width="0.05"/>')
        for dx, col in ((-0.25,"#e04848"),(0,"#3fbf5a"),(0.25,"#3f7be0")):
            S.append(f'<rect x="{cx+dx-0.09-ox:.3f}" y="{cy-0.09-oy:.3f}" width="0.18" height="0.18" fill="{col}"/>')
    elif fp.startswith(("R_", "C_", "LED_", "Fuse_")):
        body = {"R": "#1b1b1b", "C": "#b58a55", "L": "#e8efe6", "F": "#c9a43c"}[fp[0]]
        rect(x0,y0,x1,y1,"#c9c9c9",0.05,shadow)
        e = 0.22*((x1-x0) if horiz else (y1-y0))
        if horiz: rect(x0+e,y0,x1-e,y1,body,0.02)
        else: rect(x0,y0+e,x1,y1-e,body,0.02)
        if fp.startswith("LED_"):
            S.append(f'<circle cx="{cx-ox:.3f}" cy="{cy-oy:.3f}" r="0.28" fill="#46d16a" opacity="0.9"/>')
        if fp.startswith("R_"):
            text(cx,cy,{"120":"121","10k":"103","4.7k":"472","1k":"102","100":"101","3.6k":"362","680":"681","330":"331"}.get(val,""),0.42,"#e8e8e8",0 if horiz else 90)
    elif fp.startswith("D_SOD"):
        for p in f.Pads():
            pp = p.GetPosition(); sz = p.GetSize(); w, h = sz.x/1e6, sz.y/1e6
            if p.GetOrientationDegrees() % 180: w, h = h, w
            rect(pp.x/1e6-w*0.3, pp.y/1e6-h*0.3, pp.x/1e6+w*0.3, pp.y/1e6+h*0.3, "#d0d0d0", 0.03)
        rect(x0,y0,x1,y1,"#202124",0.12,shadow)
        k = [p for p in f.Pads() if p.GetNumber()=="1"][0].GetPosition()
        kx, ky = k.x/1e6, k.y/1e6
        if horiz: rect(cx+(kx-cx)*0.55-0.15, y0+0.1, cx+(kx-cx)*0.55+0.15, y1-0.1, "#9a9a9a", 0.02)
        else: rect(x0+0.1, cy+(ky-cy)*0.55-0.15, x1-0.1, cy+(ky-cy)*0.55+0.15, "#9a9a9a", 0.02)
    elif fp.startswith(("SOT-23","TSSOP","SOIC")):
        # leads
        for p in f.Pads():
            pp = p.GetPosition(); sz = p.GetSize()
            w, h = (sz.x/1e6, sz.y/1e6) if p.GetOrientationDegrees()%180==0 else (sz.y/1e6, sz.x/1e6)
            px, py = pp.x/1e6, pp.y/1e6
            rect(px-w*0.35, py-h*0.35, px+w*0.35, py+h*0.35, "#d0d0d0", 0.03)
        rect(x0,y0,x1,y1,"#202124",0.12,shadow)
        p1 = [p for p in f.Pads() if p.GetNumber()=="1"][0].GetPosition()
        dx = (p1.x/1e6-cx); dy = (p1.y/1e6-cy)
        S.append(f'<circle cx="{cx+dx*0.62-ox:.3f}" cy="{cy+dy*0.62-oy:.3f}" r="0.18" fill="#3a3b3e"/>')
        lab = {"STM32G030F6P6":"STM32G030","MAX3485":"MAX3485","SP3485EN":"SP3485","XC6206P332MR":"662K","NUP2105L":"NUP"}.get(val,val)
        sz = 0.75 if fp.startswith(("TSSOP","SOIC")) else 0.45
        text(cx,cy,lab,sz,"#bdbdbd",0 if horiz else 90)
    elif fp.startswith("ST_VL53"):
        bw, bh = 4.4, 2.4
        rect(cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2,"#141414",0.15,shadow)
        for dx in (-1.1, 1.1):
            S.append(f'<circle cx="{cx+dx-ox:.3f}" cy="{cy-oy:.3f}" r="0.42" fill="#3b2f4a" stroke="#6b5a80" stroke-width="0.06"/>')
        text(cx,cy,val,0.3,"#888")
    elif fp.startswith("JST_PH"):
        for p in f.Pads():
            if p.GetNumber() == "MP":
                pp = p.GetPosition(); sz = p.GetSize(); vert = round(f.GetOrientationDegrees()) % 180 == 0
                w, h = (sz.x/1e6, sz.y/1e6) if vert else (sz.y/1e6, sz.x/1e6)
                rect(pp.x/1e6-w*0.4, pp.y/1e6-h*0.4, pp.x/1e6+w*0.4, pp.y/1e6+h*0.4, "#cfcfcf", 0.05)
        rect(x0,y0,x1,y1,"#f1ece0",0.15,shadow)
        # cavity
        m = 0.55
        rect(x0+m,y0+m,x1-m,y1-m,"#d8d1c0",0.1)
        for p in f.Pads():
            if p.GetNumber() == "MP": continue
            pp = p.GetPosition(); sz = p.GetSize(); vert = round(f.GetOrientationDegrees()) % 180 == 0
            w, h = (sz.x/1e6, sz.y/1e6) if vert else (sz.y/1e6, sz.x/1e6)
            rect(pp.x/1e6-w*0.3, pp.y/1e6-h*0.45, pp.x/1e6+w*0.3, pp.y/1e6+h*0.45, "#d6d6d6", 0.03)
    elif fp.startswith("PinHeader"):
        rect(x0,y0,x1,y1,"#1d1d1d",0.08,shadow)
        for p in f.Pads():
            pp = p.GetPosition(); S.append(f'<rect x="{pp.x/1e6-0.2-ox:.3f}" y="{pp.y/1e6-0.2-oy:.3f}" width="0.4" height="0.4" fill="#d9b54a"/>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb[2]} {vb[3]}"><defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%">'
       '<feDropShadow dx="0.12" dy="0.15" stdDeviation="0.12" flood-color="#000" flood-opacity="0.55"/></filter></defs>' + "".join(S) + '</svg>')
open(out, "w").write(svg)
