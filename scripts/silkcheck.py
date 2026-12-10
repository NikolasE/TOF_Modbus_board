import pcbnew, sys
from pcbnew import FromMM as mm, ToMM
b = pcbnew.LoadBoard(sys.argv[1] if len(sys.argv)>1 else "tof_node.kicad_pcb")
CL = mm(float(sys.argv[2]) if len(sys.argv)>2 else 0.18)
silk = {pcbnew.F_SilkS: pcbnew.F_Cu, pcbnew.B_SilkS: pcbnew.B_Cu}
items = []
for d in b.GetDrawings():
    if d.GetLayer() in silk: items.append(("board", d))
for fp in b.GetFootprints():
    for t in (fp.Reference(), fp.Value()):
        if t.IsVisible() and t.GetLayer() in silk: items.append((fp.GetReference(), t))
    for d in fp.GraphicalItems():
        if d.GetLayer() in silk and (not hasattr(d,"IsVisible") or d.IsVisible()): items.append((fp.GetReference(), d))
pads = [p for fp in b.GetFootprints() for p in fp.Pads()]
vias = [t for t in b.GetTracks() if t.GetClass()=="PCB_VIA"]
bad = 0
for owner, it in items:
    L = it.GetLayer(); cu = silk[L]
    s = it.GetEffectiveShape(L)
    desc = it.GetText() if hasattr(it,"GetText") else it.GetClass()+"@%.2f,%.2f"%(ToMM(it.GetPosition().x),ToMM(it.GetPosition().y))
    for p in pads:
        if not p.IsOnLayer(cu) and not p.HasHole(): continue
        ps = p.GetEffectiveShape(cu if p.IsOnLayer(cu) else pcbnew.F_Cu)
        if s.Collide(ps, CL - 1):
            bad += 1; print("PAD ", owner, repr(desc), "vs", p.GetParent().GetReference(), p.GetNumber())
    for v in vias:
        hs = v.GetEffectiveHoleShape()
        if s.Collide(hs, CL - 1):
            bad += 1; print("VIAH", owner, repr(desc), "vs via %.2f,%.2f" % (ToMM(v.GetPosition().x), ToMM(v.GetPosition().y)))
print("TOTAL", bad)
