import pcbnew, sys
from pcbnew import VECTOR2I, FromMM as mm
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
x, y, dx, dy = map(float, sys.argv[1:5])
P = VECTOR2I(mm(x), mm(y)); d = VECTOR2I(mm(dx), mm(dy))
v = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA" and (t.GetPosition() - P).EuclideanNorm() < mm(0.05)][0]
c = v.GetPosition()
for t in b.GetTracks():
    if t.GetClass() != "PCB_TRACK": continue
    if (t.GetStart() - c).EuclideanNorm() < mm(0.01): t.SetStart(c + d)
    if (t.GetEnd() - c).EuclideanNorm() < mm(0.01): t.SetEnd(c + d)
v.SetPosition(c + d)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save("tof_node.kicad_pcb")
