import pcbnew, math
src = open("silkfix.py").read()
exec(src.split("# 1)")[0])
exec("def all_silk_shapes" + src.split("def all_silk_shapes")[1].split("texts =")[0])
BODIES=[(100.6,106.45,108.4,118.55),(147.6,101.45,155.4,113.55)]
def add(txt, px, py, side, outward):
    t = pcbnew.PCB_TEXT(b); t.SetText(txt); t.SetLayer(pcbnew.F_SilkS)
    t.SetTextSize(VECTOR2I(mm(0.8), mm(0.8))); t.SetTextThickness(mm(0.15))
    b.Add(t); best=None
    for ang in (0, 90):
      t.SetTextAngle(EDA_ANGLE(ang, DEGREES_T))
      for i in range(-20, 45):
        for j in range(0, 30):
            x = px + side*i*0.1; y = py + outward*(j*0.1 - 0.3)
            t.SetPosition(VECTOR2I(mm(x), mm(y)))
            bb=t.GetBoundingBox()
            if any(bb.GetRight()>mm(x0) and bb.GetLeft()<mm(x1) and bb.GetBottom()>mm(y0) and bb.GetTop()<mm(y1) for x0,y0,x1,y1 in BODIES): continue
            if ok(t):
                c = math.hypot(x-(px+side*1.0), y-py) + (0.5 if ang else 0)
                if best is None or c < best[0]: best=(c,ang,x,y)
    if best is None: print("NO SPOT", txt); b.Remove(t); return
    t.SetTextAngle(EDA_ANGLE(best[1], DEGREES_T)); t.SetPosition(VECTOR2I(mm(best[2]), mm(best[3])))
    print(txt, "at", round(best[2],2), round(best[3],2), "rot", best[1])
for ref, side in (("J1", 1), ("J2", -1)):
    f = b.FindFootprintByReference(ref)
    for p in f.Pads():
        lab = {"1": "5V", "4": "GND"}.get(p.GetNumber())
        if not lab: continue
        y = pcbnew.ToMM(p.GetPosition().y)
        nb = [pcbnew.ToMM(q.GetPosition().y) for q in f.Pads() if q.GetNumber() in ("2","3")]
        outward = 1 if y > max(nb) else -1
        add(lab, pcbnew.ToMM(p.GetPosition().x), y, side, outward)
b.Save("tof_node.kicad_pcb")
