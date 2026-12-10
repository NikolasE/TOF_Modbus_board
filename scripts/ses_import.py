import re, pcbnew
from pcbnew import VECTOR2I
def parse(s):
    toks = re.findall(r'\(|\)|"[^"]*"|[^\s()]+', s); st=[[]]
    for t in toks:
        if t=='(': st.append([])
        elif t==')': x=st.pop(); st[-1].append(x)
        else: st[-1].append(t.strip('"'))
    return st[0][0]
def find(node, key):
    for c in node:
        if isinstance(c, list) and c and c[0]==key: yield c
def import_ses(b, path):
    ses = parse(open(path).read())
    routes = next(find(ses, "routes"))
    res = next(find(routes, "resolution")); scale = {"um":1000}[res[1]] / int(res[2])  # nm per unit
    layers = {"F.Cu": pcbnew.F_Cu, "B.Cu": pcbnew.B_Cu}
    P = lambda x, y: VECTOR2I(int(float(x)*scale), int(-float(y)*scale))
    n_t = n_v = 0
    for net in find(next(find(routes, "network_out")), "net"):
        ni = b.FindNet(net[1])
        for w in find(net, "wire"):
            for path in find(w, "path"):
                layer, width, pts = path[1], float(path[2])*scale, path[3:]
                pts = [p for p in pts if not isinstance(p, list)]
                for i in range(0, len(pts)-2, 2):
                    t = pcbnew.PCB_TRACK(b); t.SetStart(P(pts[i], pts[i+1])); t.SetEnd(P(pts[i+2], pts[i+3]))
                    t.SetWidth(int(width)); t.SetLayer(layers[layer]); t.SetNet(ni); b.Add(t); n_t += 1
        for v in find(net, "via"):
            m = re.search(r'(\d+):(\d+)_um', v[1])
            via = pcbnew.PCB_VIA(b); via.SetPosition(P(v[2], v[3]))
            via.SetWidth(int(m.group(1))*1000); via.SetDrill(int(m.group(2))*1000)
            via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); via.SetNet(ni); b.Add(via); n_v += 1
    return n_t, n_v
