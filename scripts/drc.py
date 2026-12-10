import pcbnew
b=pcbnew.LoadBoard("tof_node.kicad_pcb"); pcbnew.WriteDRCReport(b,"drc.rpt",pcbnew.EDA_UNITS_MILLIMETRES,True)
