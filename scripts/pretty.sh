#!/bin/bash
# pretty.sh pcb out.png [mirror]  -> realistic-looking 2D render (top or bottom with -m)
PCB=$1; OUT=$2; SIDE=${3:-top}; D=$(mktemp -d)
if [ "$SIDE" = top ]; then CU=F.Cu; MK=F.Mask; SK=F.SilkS; M=""; else CU=B.Cu; MK=B.Mask; SK=B.SilkS; M="-m"; fi
for L in $CU $MK $SK Edge.Cuts; do
  kicad-cli pcb export svg $M --black-and-white --exclude-drawing-sheet --page-size-mode 2 --drill-shape-opt 0 -l "$L,Edge.Cuts" -o $D/$L.svg "$PCB" >/dev/null
done
# drills: plot copper with actual drill shapes in negative trick -> use separate export with drill shapes on both copper layers
kicad-cli pcb export svg $M --black-and-white --exclude-drawing-sheet --page-size-mode 2 --drill-shape-opt 2 -l "$CU,Edge.Cuts" -o $D/drill.svg "$PCB" >/dev/null
/opt/kicad-venv/bin/python holes.py "$PCB" $D/Edge.Cuts.svg $D/holes.svg $SIDE 2>&1 | grep -v assert
[ "${4:-}" = parts ] && /opt/kicad-venv/bin/python bodies.py "$PCB" $D/Edge.Cuts.svg $D/bodies.svg 2>&1 | grep -v assert
node pretty.js $D $CU $MK $SK "$OUT"
