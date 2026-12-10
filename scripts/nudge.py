# post-route: move a footprint and drag track endpoints that sat on its pads
import pcbnew, sys
from pcbnew import VECTOR2I, FromMM as mm
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
ref, dx, dy = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
f = b.FindFootprintByReference(ref); d = VECTOR2I(mm(dx), mm(dy))
pads = [p for p in f.Pads()]
moved = 0
for t in b.GetTracks():
    if t.GetClass() != "PCB_TRACK": continue
    for get, put in ((t.GetStart, t.SetStart), (t.GetEnd, t.SetEnd)):
        q = get()
        if any(p.HitTest(q) for p in pads): put(q + d); moved += 1
f.Move(d)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save("tof_node.kicad_pcb"); print("moved endpoints", moved)
