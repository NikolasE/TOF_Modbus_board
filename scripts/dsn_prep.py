import pcbnew, re
b = pcbnew.LoadBoard("tof_node.kicad_pcb"); pcbnew.ExportSpecctraDSN(b, "tof_node.dsn")
s = open("tof_node.dsn").read()
s = s.replace('(class kicad_default "" +3V3 +5V ADDR_RESET GND ', '(class kicad_default "" ADDR_RESET ')
s = s.replace(' UART_TX VBUS', ' UART_TX', 1)
i = s.index('  (wiring'); j = s.rfind(')', 0, i)
s = s[:j] + '''  (class power +3V3 +5V GND VBUS
      (circuit
        (use_via Via[0-1]_700:300_um)
      )
      (rule
        (width 400)
        (clearance 150.1)
      )
    )
  )
''' + s[i:]
I = 350  # inset routing boundary 0.35 mm (DSN units are um)
s = re.sub(r'\(path pcb 0\s+156000 -120000\s+100000 -120000\s+100000 -100000\s+156000 -100000\s+156000 -120000\)',
  f'(path pcb 0 {156000-I} {-120000+I} {100000+I} {-120000+I} {100000+I} {-100000-I} {156000-I} {-100000-I} {156000-I} {-120000+I})', s)
assert f'{156000-I}' in s
open("tof_node.dsn", "w").write(s)
