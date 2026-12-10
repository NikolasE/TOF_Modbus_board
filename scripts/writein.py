import pcbnew
from pcbnew import FromMM as mm, VECTOR2I
b=pcbnew.LoadBoard("tof_node.kicad_pcb")
tmpl=[d for d in b.GetDrawings() if d.GetClass()=="PCB_TEXT" and d.GetText()=="5V" and d.GetLayer()==pcbnew.B_SilkS][0]
for d in b.GetDrawings():
    if d.GetClass()=="PCB_TEXT" and d.GetText()=="ToF node v1.2": d.SetText("ToF node v1.2e")
def box(x0,y0,x1,y1):
    r=pcbnew.PCB_SHAPE(b); r.SetShape(pcbnew.SHAPE_T_RECT); r.SetLayer(pcbnew.B_SilkS)
    r.SetStart(VECTOR2I(mm(x0),mm(y0))); r.SetEnd(VECTOR2I(mm(x1),mm(y1))); r.SetWidth(mm(0.15)); r.SetFilled(True); b.Add(r)
def label(t,x,y):
    n=tmpl.Duplicate(); n.SetText(t); n.SetTextAngle(pcbnew.EDA_ANGLE(0,pcbnew.DEGREES_T)); n.SetPosition(VECTOR2I(mm(x),mm(y))); b.Add(n)
for (t,y0) in (("ID",111.2),("FW",115.2)):
    box(101.3,y0,108.0,y0+3.2)
    label(t,109.6,y0+1.6)
b.Save("tof_node.kicad_pcb")
