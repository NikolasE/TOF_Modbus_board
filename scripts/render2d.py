import sys, subprocess, pathlib
from playwright.sync_api import sync_playwright
pcb, out = sys.argv[1], sys.argv[2]
svg = out.replace(".png", ".svg")
subprocess.run(["kicad-cli","pcb","export","svg","--exclude-drawing-sheet","--page-size-mode","2",
  "-l","F.Cu,B.Cu,F.SilkS,F.Mask,Edge.Cuts,F.Fab" if len(sys.argv)<4 else sys.argv[3],"-o",svg,pcb],check=True,capture_output=True)
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width":1400,"height":800}, device_scale_factor=1)
    pg.set_content(f'<body style="margin:0;background:#fff"><img src="data:image/svg+xml;base64,'+__import__("base64").b64encode(pathlib.Path(svg).read_bytes()).decode()+'" style="width:1400px"></body>')
    pg.screenshot(path=out, full_page=True); br.close()
