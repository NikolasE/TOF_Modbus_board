import pcbnew, math
exec(open("silkfix.py").read().split("# 1)")[0].replace('b.Save','#'))
exec("def all_silk_shapes" + open("silkfix.py").read().split("def all_silk_shapes")[1].split("texts =")[0])
t=[d for d in b.GetDrawings() if d.GetClass()=="PCB_TEXT" and d.GetText().startswith("1:")][0]
best=None
for ang in (0,90):
  for xi in range(0,560,5):
    for yi in range(0,200,5):
      x,y=100+xi/10,100+yi/10
      t.SetTextAngle(EDA_ANGLE(ang,DEGREES_T)); t.SetPosition(VECTOR2I(mm(x),mm(y)))
      if ok(t):
        dd=math.hypot(x-128,y-112.5)+(0 if ang==0 else 3)
        if best is None or dd<best[0]: best=(dd,ang,x,y)
print(best)
if best:
  t.SetTextAngle(EDA_ANGLE(best[1],DEGREES_T)); t.SetPosition(VECTOR2I(mm(best[2]),mm(best[3]))); b.Save("tof_node.kicad_pcb")
