# Move silkscreen off pads / via holes / other silk (JLC green: >=0.18 mm)
import pcbnew, itertools
from pcbnew import FromMM as mm, ToMM, VECTOR2I, EDA_ANGLE, DEGREES_T
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
CL = mm(0.18); EDGE = mm(0.35)
silk = {pcbnew.F_SilkS: pcbnew.F_Cu, pcbnew.B_SilkS: pcbnew.B_Cu}
pads = [p for fp in b.GetFootprints() for p in fp.Pads()]
vias = [t for t in b.GetTracks() if t.GetClass()=="PCB_VIA"]
X0,Y0,X1,Y1 = mm(100),mm(100),mm(156),mm(120)
def cu_obstacles(L):
    cu = silk[L]; out = []
    for p in pads:
        if p.IsOnLayer(cu): out.append(p.GetEffectiveShape(cu))
        elif p.HasHole(): out.append(p.GetEffectiveHoleShape())
    out += [v.GetEffectiveHoleShape() for v in vias]
    return out
OBS = {L: cu_obstacles(L) for L in silk}
def hits(shape, L):
    return any(shape.Collide(o, CL-1) for o in OBS[L])
# 1) drop footprint silk graphics that touch copper pads or via holes
removed = 0
for fp in b.GetFootprints():
    for d in list(fp.GraphicalItems()):
        if d.GetClass() == "MGRAPHIC" and d.GetLayer() in silk and hits(d.GetEffectiveShape(d.GetLayer()), d.GetLayer()):
            fp.Remove(d); removed += 1
print("removed graphics", removed)
# 2) relocate texts
def all_silk_shapes(L, exclude):
    out = []
    for d in b.GetDrawings():
        if d.GetLayer()==L and not d.m_Uuid.__eq__(exclude.m_Uuid): out.append(d.GetEffectiveShape(L))
    for fp in b.GetFootprints():
        for t in (fp.Reference(), fp.Value()):
            if t.IsVisible() and t.GetLayer()==L and not t.m_Uuid.__eq__(exclude.m_Uuid): out.append(t.GetEffectiveShape(L))
        for d in fp.GraphicalItems():
            if d.GetLayer()==L and not d.m_Uuid.__eq__(exclude.m_Uuid): out.append(d.GetEffectiveShape(L))
    return out
def ok(t, fp=None):
    if fp is not None:
        pb = pcbnew.BOX2I(fp.GetPosition(), VECTOR2I(0,0))
        for p in fp.Pads(): pb.Merge(p.GetBoundingBox())
        pb.Inflate(mm(1.0))
        if not pb.Contains(t.GetPosition()): return False
    L = t.GetLayer(); s = t.GetEffectiveShape(L); bb = t.GetBoundingBox()
    if bb.GetLeft()<X0+EDGE or bb.GetRight()>X1-EDGE or bb.GetTop()<Y0+EDGE or bb.GetBottom()>Y1-EDGE: return False
    if hits(s, L): return False
    return not any(s.Collide(o, CL-1) for o in all_silk_shapes(L, t))
texts = [(fp, fp.Reference()) for fp in b.GetFootprints() if fp.Reference().IsVisible()]
texts += [(None, d) for d in b.GetDrawings() if d.GetClass()=="PCB_TEXT" and d.GetLayer() in silk]
moved, hidden = [], []
for fp, t in texts:
    if ok(t): continue
    p0 = t.GetPosition(); a0 = EDA_ANGLE(t.GetTextAngle().AsDegrees(), DEGREES_T); p0 = VECTOR2I(p0.x, p0.y); h0 = t.GetTextHeight(); w0 = t.GetTextWidth()
    c = fp.GetPosition() if fp else p0
    found = False
    for h in ([h0] if not fp else [h0]):
        t.SetTextSize(VECTOR2I(int(w0*h/h0), h))
        cands = []
        for ang in (a0.AsDegrees(), (a0.AsDegrees()+90)%180):
            for r in [0.0,0.3,0.6,0.9,1.2,1.5,1.8,2.2,2.6,3.0]:
                for k in range(16):
                    import math
                    th = 2*math.pi*k/16
                    base = p0 if not fp else c
                    if not fp and r > 1.5: continue
                    cands.append((r + (0 if ang==a0.AsDegrees() else 0.25) + (0 if base is p0 else 0.1), ang, base.x+mm(r*math.cos(th)), base.y+mm(r*math.sin(th))))
        cands.sort(key=lambda x: (x[0], math.hypot(x[2]-p0.x, x[3]-p0.y)))
        for _, ang, x, y in cands:
            t.SetTextAngle(EDA_ANGLE(ang, DEGREES_T)); t.SetPosition(VECTOR2I(int(x), int(y)))
            if ok(t, fp): found = True; break
        if found: break
    if found:
        moved.append("%s %.2f,%.2f->%.2f,%.2f h%.1f" % (t.GetText(), ToMM(p0.x),ToMM(p0.y),ToMM(t.GetPosition().x),ToMM(t.GetPosition().y),ToMM(t.GetTextHeight())))
    else:
        t.SetPosition(p0); t.SetTextAngle(a0); t.SetTextSize(VECTOR2I(w0,h0))
        if fp: t.SetVisible(False); hidden.append(t.GetText())
        else: hidden.append("BOARD:"+t.GetText())
print("moved", len(moved)); print("\n".join(moved)); print("hidden/unsolved", hidden)
b.Save("tof_node.kicad_pcb")
