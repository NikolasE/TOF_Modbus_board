import pcbnew, sys
from pcbnew import FromMM as mm, ToMM, VECTOR2I
b=pcbnew.LoadBoard("tof_node.kicad_pcb")
W,H=float(sys.argv[1]),float(sys.argv[2])
obs=[]
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.IsOnLayer(pcbnew.B_Cu) or p.HasHole():
            bb=p.GetBoundingBox(); obs.append((ToMM(bb.GetLeft()),ToMM(bb.GetTop()),ToMM(bb.GetRight()),ToMM(bb.GetBottom())))
for v in b.GetTracks():
    if v.GetClass()=="PCB_VIA":
        x,y=ToMM(v.GetPosition().x),ToMM(v.GetPosition().y); r=0.15
        obs.append((x-r,y-r,x+r,y+r))
for d in b.GetDrawings():
    if d.GetLayer()==pcbnew.B_SilkS:
        bb=d.GetBoundingBox(); obs.append((ToMM(bb.GetLeft()),ToMM(bb.GetTop()),ToMM(bb.GetRight()),ToMM(bb.GetBottom())))
M=0.3
res=[]
x=100.6
while x+W<155.4:
    y=100.6
    while y+H<119.4:
        if all(x+W+M<o[0] or x-M>o[2] or y+H+M<o[1] or y-M>o[3] for o in obs): res.append((round(x,1),round(y,1)))
        y+=0.2
    x+=0.2
print(len(res)); 
import collections
print(res[:3], res[-3:])
# cluster by x
xs=sorted(set(r[0] for r in res)); print(xs[:5], xs[-5:])
