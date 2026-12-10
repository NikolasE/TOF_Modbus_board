import pcbnew, sys
from pcbnew import VECTOR2I, FromMM as mm
OX, OY, W, H = 100, 100, 56, 20
b = pcbnew.LoadBoard("tof_node_raw.kicad_pcb")
P = {  # ref: (x, y, rot)
 "J1": (2.8, 16.8, 90), "J2": (32.2, 3.2, 270), "H1": (2.6, 2.6, 0), "H2": (32.4, 17.4, 0),
 "U4": (17.5, 3.0, 0), "C7": (13.1, 2.2, 0), "C8": (21.9, 2.2, 0),
 "R4": (12.1, 5.4, 90), "R5": (14.0, 5.4, 90), "R6": (21.0, 5.4, 90), "R7": (22.9, 5.4, 90),
 "JP2": (7.8, 2.2, 0), "C5": (9.5, 7.5, 0),
 "U2": (13.0, 12.5, 180), "C3": (18.3, 10.85, 90), "C4": (18.3, 13.85, 90),
 "U3": (23.5, 12.5, 0), "C6": (25.3, 8.2, 0), "R3": (20.6, 8.2, 0),
 "D2": (26.0, 1.9, 0), "R8": (24.5, 4.8, 90), "R9": (26.1, 4.8, 90), "R10": (27.7, 4.8, 90),
 "U1": (8.6, 17.8, 0), "C1": (12.5, 18.2, 0), "C2": (15.8, 18.2, 0), "J3": (18.7, 18.4, 90),
 "D1": (27.2, 17.9, 0), "R1": (30.0, 13.4, 0), "JP1": (33.2, 13.4, 0),
}
SH = 6.6
FIX = {"J1": (5.1, 12.5, 270), "J2": (44.9, 7.5, 90), "H1": (2.6, 2.6, 0), "H2": (47.4, 17.4, 0),
       "D1": (33.8, 17.9, 0), "R1": (36.8, 17.3, 90), "JP1": (38.8, 17.3, 90),
       "F1": (11.5, 8.6, 90), "D3": (11.5, 14.6, 90), "J3": (26.8, 17.4, 0),
       "JP3": (37.6, 2.0, 0), "JP4": (37.6, 4.6, 0), "R11": (37.6, 7.2, 0), "R12": (37.6, 9.0, 0)}
for i in range(10): FIX[f"TP{i+1}"] = (13.5 + 2.6*i, 4.0, 0)
P.update({k: None for k in FIX if k not in P})
P = {k: (FIX[k] if k in FIX else (v[0] + SH, v[1], v[2])) for k, v in P.items()}
EX = {"J2": 6, "H2": 6, "D1": 6, "R1": 6, "JP1": 6, "JP3": 6, "JP4": 6, "R11": 6, "R12": 6,
      "D2": 3.5, "R8": 3.5, "R9": 3.5, "R10": 3.5, "U3": 1.5, "C6": 1.5, "J3": 1.5}
for i in range(10): EX[f"TP{i+1}"] = 0.5 + 0.3 * i
P = {k: (v if v is None else (v[0] + EX.get(k, 0), v[1], v[2])) for k, v in P.items()}
for f in b.GetFootprints():
    r = f.GetReference()
    if r in P:
        if P[r] is None: continue
        x, y, rot = P[r]
        f.SetPosition(VECTOR2I(mm(OX + x), mm(OY + y)))
        f.SetOrientationDegrees(rot)
    else:
        print("unplaced", r)
    f.Reference().SetTextSize(VECTOR2I(mm(0.8), mm(0.8))); f.Reference().SetTextThickness(mm(0.12))
# outline
for d in b.GetDrawings():
    if d.GetLayer() == pcbnew.Edge_Cuts: b.Remove(d)
rect = pcbnew.PCB_SHAPE(b); rect.SetShape(pcbnew.SHAPE_T_RECT)
rect.SetStart(VECTOR2I(mm(OX), mm(OY))); rect.SetEnd(VECTOR2I(mm(OX + W), mm(OY + H)))
rect.SetLayer(pcbnew.Edge_Cuts); rect.SetWidth(mm(0.1)); b.Add(rect)
# design rules (JLCPCB-friendly)
ds = b.GetDesignSettings()
ds.m_TrackMinWidth = mm(0.15); ds.m_MinClearance = mm(0.15)
ds.m_ViasMinSize = mm(0.5); ds.m_MinThroughDrill = mm(0.3)
nc = ds.m_NetSettings.m_DefaultNetClass
nc.SetTrackWidth(mm(0.25)); nc.SetClearance(mm(0.15)); nc.SetViaDiameter(mm(0.7)); nc.SetViaDrill(mm(0.3))
OUTF = sys.argv[1] if len(sys.argv) > 1 else "tof_node.kicad_pcb"
b.Save(OUTF)
# --- silkscreen reference positions (board-relative mm, rotation)
REF = {
 "H1": None, "H2": None,
 "R4": (10.6, 5.4, 90), "R5": (15.5, 5.4, 90), "R6": (19.5, 5.4, 90), "R7": (22.9, 7.5, 0),
 "C1": (12.5, 16.9, 0), "U1": (8.6, 15.6, 0), "C2": (15.8, 16.9, 0), "J3": (21.2, 16.4, 0),
 "JP1": (33.2, 15.3, 0), "R1": (30.0, 12.2, 0), "D2": (28.4, 1.9, 0), "R8": None, "R9": None, "R10": None,
 "C7": (10.8, 2.2, 0), "C8": (21.9, 0.9, 0), "U4": (17.5, 5.6, 0), "C5": (8.6, 6.2, 0),
 "C6": (25.3, 7.0, 0), "R3": (18.3, 8.2, 0), "U3": (23.5, 12.5, 0), "U2": (13.0, 12.5, 90),
 "C3": (19.7, 9.4, 0), "C4": (19.7, 16.2, 0), "D1": (27.2, 15.5, 0),
 "J1": (2.8, 7.5, 0), "J2": (28.3, 6.5, 90), "JP2": (7.8, 4.1, 0),
}
RFIX = {"J1": (5.1, 4.9, 0), "J2": (44.9, 15.2, 0), "R1": (36.6, 14.6, 0), "JP1": (41.3, 17.3, 90), "D1": (33.8, 15.5, 0),
        "F1": (13.0, 8.6, 90), "D3": (13.4, 14.6, 90), "J3": (31.4, 17.4, 90), "JP3": None, "JP4": None, "R11": None, "R12": None}
for i in range(10): RFIX[f"TP{i+1}"] = None
REF.update({k: None for k in RFIX if k not in REF})
REF = {k: (None if v is None else (RFIX[k] if k in RFIX else (v[0] + SH, v[1], v[2]))) for k, v in REF.items()}
REF = {k: (v if v is None else (v[0] + EX.get(k, 0), v[1], v[2])) for k, v in REF.items()}
b = pcbnew.LoadBoard(OUTF)
for f in b.GetFootprints():
    r = f.GetReference(); t = f.Reference()
    if r not in REF: continue
    if REF[r] is None: t.SetVisible(False); continue
    x, y, rot = REF[r]
    t.SetPosition(VECTOR2I(mm(OX + x), mm(OY + y))); t.SetTextAngleDegrees(rot)
# test pads to the back + labels
for f in b.GetFootprints():
    r = f.GetReference()
    if r.startswith("TP"):
        if not f.IsFlipped(): f.Flip(f.GetPosition(), False)
        f.Reference().SetVisible(False); f.Value().SetVisible(False)
        t = pcbnew.PCB_TEXT(b); t.SetText(f.GetValue()); t.SetLayer(pcbnew.B_SilkS); t.SetMirrored(True)
        p = f.GetPosition(); t.SetPosition(VECTOR2I(p.x, p.y + mm(1.4)))
        t.SetTextSize(VECTOR2I(mm(0.8), mm(0.8))); t.SetTextThickness(mm(0.13)); b.Add(t)
# 3 mm copper keep-out around the M2 holes, both layers
for r in ("H1", "H2"):
    c = b.FindFootprintByReference(r).GetPosition()
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetLayer(layer)
        z.SetDoNotAllowCopperPour(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        ol = z.Outline(); ol.NewOutline()
        import math
        for k in range(32):
            a = 2 * math.pi * k / 32
            ol.Append(c.x + int(mm(3.0) * math.cos(a)), c.y + int(mm(3.0) * math.sin(a)))
        b.Add(z)
b.Save(OUTF)
