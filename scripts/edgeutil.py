import re
def edge_origin(edge_svg, b):
    t = open(edge_svg).read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    pts = [tuple(map(float, p)) for p in re.findall(r'([\d.]+),([\d.]+)', re.search(r'd="M ([^"]+)"', t).group(1))]
    bb = b.GetBoardEdgesBoundingBox()
    ox = bb.GetX()/1e6 - min(p[0] for p in pts); oy = bb.GetY()/1e6 - min(p[1] for p in pts)
    return vb, ox, oy, (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
