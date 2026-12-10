import pcbnew, re, sys
pcb, edge_svg, out, side = sys.argv[1:5]
b = pcbnew.LoadBoard(pcb)
from edgeutil import edge_origin
vb, ox, oy, RECT = edge_origin(edge_svg, b)
c = []
def X(x):
    x = x/1e6 - ox
    return vb[2]-x if side == "bottom" else x
for f in b.GetFootprints():
    for p in f.Pads():
        if p.GetDrillSize().x > 0:
            pos = p.GetPosition(); c.append((X(pos.x), pos.y/1e6-oy, p.GetDrillSize().x/2e6 + (0.12 if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH else 0)))
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA":
        pos = t.GetPosition(); c.append((X(pos.x), pos.y/1e6-oy, t.GetDrillValue()/2e6))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb[2]} {vb[3]}">' + "".join(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r:.3f}" fill="#000"/>' for x, y, r in c) + '</svg>'
open(out, "w").write(svg)

import json, os
json.dump({"vb": vb, "rect": RECT}, open(os.path.join(os.path.dirname(out), "rect.json"), "w"))
