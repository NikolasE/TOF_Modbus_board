# function labels for the solder jumpers (front silk); refs stay on the fab layer
import pcbnew
from pcbnew import VECTOR2I, FromMM as mm
OX, OY = 100, 100
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
for r in ("JP1", "JP2", "JP3", "JP4"): b.FindFootprintByReference(r).Reference().SetVisible(False)
L = [("ADDR RST", 14.4, 4.1, 0, 0.8), ("TERM", 47.2, 17.3, 90, 0.8),
     ("BIAS", 40.0, 3.3, 90, 0.8), ("A", 41.6, 2.0, 0, 0.8), ("B", 41.6, 4.6, 0, 0.8)]
for s, x, y, rot, h in L:
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetLayer(pcbnew.F_SilkS)
    t.SetPosition(VECTOR2I(mm(OX + x), mm(OY + y))); t.SetTextAngleDegrees(rot)
    t.SetTextSize(VECTOR2I(mm(h), mm(h))); t.SetTextThickness(mm(0.15)); b.Add(t)
# DFM: JLCPCB min silk line/stroke 0.15 mm
SILK = (pcbnew.F_SilkS, pcbnew.B_SilkS)
for f in b.GetFootprints():
    for t in (f.Reference(), f.Value()):
        if t.GetLayer() in SILK and t.GetTextThickness() < mm(0.15): t.SetTextThickness(mm(0.15))
    for g in f.GraphicalItems():
        if g.GetLayer() in SILK:
            if g.GetClass() in ("PCB_TEXT", "FP_TEXT"):
                if g.GetTextThickness() < mm(0.15): g.SetTextThickness(mm(0.15))
            elif g.GetWidth() < mm(0.15): g.SetWidth(mm(0.15))
for d in b.GetDrawings():
    if d.GetLayer() in SILK and d.GetClass() == "PCB_TEXT" and d.GetTextThickness() < mm(0.15): d.SetTextThickness(mm(0.15))
b.Save("tof_node.kicad_pcb")
