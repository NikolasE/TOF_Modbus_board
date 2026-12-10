#!/bin/bash
# usage: render2d.sh pcb out.png [layers]
L=${3:-F.Cu,B.Cu,F.SilkS,Edge.Cuts,F.Fab}
kicad-cli pcb export svg --exclude-drawing-sheet --page-size-mode 2 -l "$L" -o "${2%.png}.svg" "$1" >/dev/null && node shot.js "${2%.png}.svg" "$2"
