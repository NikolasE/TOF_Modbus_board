import pcbnew, json, math
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
bb = b.GetBoardEdgesBoundingBox(); X0, Y0 = bb.GetX()/1e6, bb.GetY()/1e6
out = {"board": [bb.GetWidth()/1e6, bb.GetHeight()/1e6], "comps": []}
for f in b.GetFootprints():
    fp = str(f.GetFPID().GetLibItemName()); r = None
    for g in f.GraphicalItems():
        if g.GetLayer() == pcbnew.F_Fab and g.GetClass() not in ("PCB_TEXT", "FP_TEXT"):
            x = g.GetBoundingBox(); q = (x.GetX()/1e6, x.GetY()/1e6, x.GetRight()/1e6, x.GetBottom()/1e6)
            r = q if r is None else (min(r[0],q[0]), min(r[1],q[1]), max(r[2],q[2]), max(r[3],q[3]))
    if r is None: continue
    th = math.radians(f.GetOrientationDegrees())
    pads = []
    for p in f.Pads():
        pp = p.GetPosition(); sz = p.GetSize(); vert = round(f.GetOrientationDegrees() + p.GetOrientationDegrees() - f.GetOrientationDegrees()) % 180 == 0
        w, h = (sz.x/1e6, sz.y/1e6) if round(p.GetOrientationDegrees()) % 180 == 0 else (sz.y/1e6, sz.x/1e6)
        pads.append([pp.x/1e6 - X0, pp.y/1e6 - Y0, w, h, p.GetNumber()])
    out["comps"].append({"ref": f.GetReference(), "fp": fp, "val": f.GetValue(),
        "box": [r[0]-X0, r[1]-Y0, r[2]-X0, r[3]-Y0], "dir": [round(math.sin(th), 3), round(math.cos(th), 3)], "pads": pads})
json.dump(out, open("comps.json", "w"))
print(len(out["comps"]))
