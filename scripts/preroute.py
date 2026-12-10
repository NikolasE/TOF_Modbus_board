# fixed VBUS pass-through J2 -> F1/J1 on B.Cu (Freerouting tends to leave it unrouted)
import pcbnew
from pcbnew import VECTOR2I, FromMM as mm
b = pcbnew.LoadBoard("tof_node.kicad_pcb"); n = b.FindNet("VBUS"); W = mm(0.5)
def trk(a, c, layer):
    t = pcbnew.PCB_TRACK(b); t.SetStart(VECTOR2I(mm(a[0]), mm(a[1]))); t.SetEnd(VECTOR2I(mm(c[0]), mm(c[1])))
    t.SetWidth(W); t.SetLayer(layer); t.SetNet(n); t.SetLocked(True); b.Add(t)
def via(p):
    v = pcbnew.PCB_VIA(b); v.SetPosition(VECTOR2I(mm(p[0]), mm(p[1]))); v.SetWidth(mm(0.7)); v.SetDrill(mm(0.3)); v.SetNet(n); v.SetLocked(True); b.Add(v)
A, B = (145.4, 110.5), (113.6, 110.5)
trk((148.05, 110.5), A, pcbnew.F_Cu); via(A); trk(A, B, pcbnew.B_Cu); via(B); trk(B, (111.5, 109.54), pcbnew.F_Cu)
b.Save("tof_node.kicad_pcb")
