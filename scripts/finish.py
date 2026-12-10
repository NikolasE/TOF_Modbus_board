import pcbnew
from pcbnew import VECTOR2I, FromMM as mm
b = pcbnew.LoadBoard("tof_node.kicad_pcb")
gnd = b.FindNet("GND")
for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
    z = pcbnew.ZONE(b); z.SetLayer(layer); z.SetNet(gnd)
    ol = z.Outline(); ol.NewOutline()
    for x, y in ((100, 100), (156, 100), (156, 120), (100, 120)):
        ol.Append(mm(x), mm(y))
    z.SetLocalClearance(mm(0.25)); z.SetMinThickness(mm(0.2))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.3))
    b.Add(z)
old = [t for t in b.GetTracks() if not t.IsLocked()]
for t in old: b.Remove(t)
from ses_import import import_ses; print("import", import_ses(b, "tof_node.ses"))
# title block / silk text
t = pcbnew.PCB_TEXT(b); t.SetText("ToF node v1.2"); t.SetLayer(pcbnew.B_SilkS)
t.SetPosition(VECTOR2I(mm(128), mm(110))); t.SetTextSize(VECTOR2I(mm(1.2), mm(1.2))); t.SetTextThickness(mm(0.18)); t.SetMirrored(True); b.Add(t)
t2 = pcbnew.PCB_TEXT(b); t2.SetText("1:5V 2:A 3:B 4:GND"); t2.SetLayer(pcbnew.B_SilkS)
t2.SetPosition(VECTOR2I(mm(128), mm(112.5))); t2.SetTextSize(VECTOR2I(mm(0.9), mm(0.9))); t2.SetTextThickness(mm(0.14)); t2.SetMirrored(True); b.Add(t2)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save("tof_node.kicad_pcb")
tracks = [t for t in b.GetTracks()]
print("tracks", sum(1 for t in tracks if t.GetClass()=="PCB_TRACK"), "vias", sum(1 for t in tracks if t.GetClass()=="PCB_VIA"))
