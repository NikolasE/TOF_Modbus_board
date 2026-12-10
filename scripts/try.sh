#!/bin/bash
# args: C3 C4 J3
python3 - "$1" "$2" "$3" <<'PY'
import sys,re
s=open('place_base.py').read()
s=s.replace('"C3": (18.3, 10.85, 90)', '"C3": (%s)'%sys.argv[1]).replace('"C4": (18.3, 13.85, 90)','"C4": (%s)'%sys.argv[2]).replace('"J3": (26.8, 17.4, 0)','"J3": (%s)'%sys.argv[3])
open('place.py','w').write(s)
PY
./run_all.sh > /tmp/claude-0/ra.log 2>&1
bad=$(grep -E "^\[" drc.rpt | grep -v lib_footprint | grep -v silk_over_copper | wc -l)
echo "C3=$1 C4=$2 J3=$3 -> $(grep 'unconnected pads' drc.rpt | grep -o '[0-9]*') unconnected, $bad other"
