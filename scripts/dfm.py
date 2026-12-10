import pcbnew, math, itertools
from pcbnew import ToMM
b=pcbnew.LoadBoard("tof_node.kicad_pcb")
bb=b.GetBoardEdgesBoundingBox(); X0,Y0,X1,Y1=[ToMM(v) for v in (bb.GetX(),bb.GetY(),bb.GetRight(),bb.GetBottom())]
def edgedist(box):
    x0,y0,x1,y1=[ToMM(v) for v in (box.GetX(),box.GetY(),box.GetRight(),box.GetBottom())]
    return min(x0-X0,y0-Y0,X1-x1,Y1-y1)
out=[]
tr=[t for t in b.GetTracks() if t.GetClass()=="PCB_TRACK"]; vias=[t for t in b.GetTracks() if t.GetClass()=="PCB_VIA"]
out.append(f"tracks: min width {min(ToMM(t.GetWidth()) for t in tr):.3f} mm ({len(tr)})")
out.append(f"vias: {len(vias)}, drill {min(ToMM(v.GetDrillValue()) for v in vias):.2f} mm, dia {min(ToMM(v.GetWidth()) for v in vias):.2f} mm, annular {min((ToMM(v.GetWidth())-ToMM(v.GetDrillValue()))/2 for v in vias):.3f} mm")
out.append(f"track/via to edge: min {min(edgedist(t.GetBoundingBox()) for t in b.GetTracks()):.3f} mm")
pads=[p for f in b.GetFootprints() for p in f.Pads()]
pe=sorted(((edgedist(p.GetBoundingBox()),p.GetParent().GetReference(),p.GetNumber()) for p in pads if p.IsOnCopperLayer()))
out.append("pads closest to edge: "+", ".join(f"{r}.{n} {d:.2f}" for d,r,n in pe[:5]))
for z in b.Zones():
    if not z.GetIsRuleArea(): out.append(f"zone {z.GetLayerName()} fill to edge: {edgedist(z.GetFilledPolysList(z.GetLayer()).BBox()) if z.IsFilled() else 'n/a'}")
holes=[(p.GetParent().GetReference(),ToMM(p.GetDrillSize().x),p.GetAttribute()) for p in pads if p.GetDrillSize().x>0]
out.append("holes: "+", ".join(f"{r} {d:.2f}{' NPTH' if a==pcbnew.PAD_ATTRIB_NPTH else ''}" for r,d,a in holes))
# SMD pad gaps (mask web) within footprints
mw=[]
for f in b.GetFootprints():
    ps=[p for p in f.Pads() if p.IsOnLayer(pcbnew.F_Cu) and p.GetNetname()]
    for a,c in itertools.combinations(ps,2):
        if a.GetNetname()==c.GetNetname(): continue
        g=ToMM(a.GetEffectivePolygon().Outline(0).Distance(c.GetEffectivePolygon().Outline(0)) if False else 0)
for f in b.GetFootprints():
    ps=[p for p in f.Pads() if p.IsOnLayer(pcbnew.F_Cu)]
    for a,c in itertools.combinations(ps,2):
        A=a.GetBoundingBox(); C=c.GetBoundingBox()
        dx=max(0,max(ToMM(A.GetX())-ToMM(C.GetRight()),ToMM(C.GetX())-ToMM(A.GetRight())))
        dy=max(0,max(ToMM(A.GetY())-ToMM(C.GetBottom()),ToMM(C.GetY())-ToMM(A.GetBottom())))
        mw.append((math.hypot(dx,dy),f.GetReference()))
mw.sort(); out.append("smallest pad-to-pad gaps (bbox): "+", ".join(f"{r} {d:.3f}" for d,r in mw[:6]))
# silkscreen
sw=[];th=[]
for d in b.GetDrawings():
    if d.GetLayer() in (pcbnew.F_SilkS,pcbnew.B_SilkS):
        if d.GetClass()=="PCB_TEXT": th.append((ToMM(d.GetTextHeight()),ToMM(d.GetTextThickness()),d.GetText()))
for f in b.GetFootprints():
    for g in f.GraphicalItems():
        if g.GetLayer() in (pcbnew.F_SilkS,pcbnew.B_SilkS) and g.GetClass()!="PCB_TEXT" and hasattr(g,'GetWidth'): sw.append(ToMM(g.GetWidth()))
    t=f.Reference()
    if t.IsVisible() and t.GetLayer() in (pcbnew.F_SilkS,pcbnew.B_SilkS): th.append((ToMM(t.GetTextHeight()),ToMM(t.GetTextThickness()),f.GetReference()))
out.append(f"silk line min width {min(sw):.3f} mm; text min height {min(x[0] for x in th):.2f} mm, min stroke {min(x[1] for x in th):.3f} mm ({len(th)} texts)")
# parts near edge (assembly)
ce=sorted((edgedist(f.GetBoundingBox(False,False)),f.GetReference()) for f in b.GetFootprints() if not f.GetReference().startswith(("TP","H","JP","J3")))
out.append("component body to edge: "+", ".join(f"{r} {d:.2f}" for d,r in ce[:6]))
out.append(f"board {X1-X0:.1f} x {Y1-Y0:.1f} mm, layers {b.GetCopperLayerCount()}, thickness {ToMM(b.GetDesignSettings().GetBoardThickness()):.1f}")
fid=[f.GetReference() for f in b.GetFootprints() if 'Fiducial' in str(f.GetFPID().GetLibItemName())]
out.append(f"fiducials on board: {fid or 'none'}")
print("\n".join(out))
