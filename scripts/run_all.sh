#!/bin/bash
set -e
export KICAD7_SYMBOL_DIR=/usr/share/kicad/symbols KICAD7_FOOTPRINT_DIR=/usr/share/kicad/footprints
PY=/opt/kicad-venv/bin/python
$PY place.py 2>&1 | grep -v assert || true
#$PY preroute.py 2>&1 | grep -v assert || true
$PY dsn_prep.py 2>&1 | grep -v assert || true
rm -f tof_node.ses
(cd ../fr && timeout 500 xvfb-run -a java -jar freerouting.jar -de ../tofnode/tof_node.dsn -do ../tofnode/tof_node.ses -mp 150 -mt 0 -da 2>&1 | grep -E "INFO .*completed" || true)
$PY finish.py 2>&1 | grep -v assert || true
$PY labels.py 2>&1 | grep -v assert || true
$PY drc.py 2>&1 | grep -v assert || true
grep -E "^\*\* Found" drc.rpt; grep -E "^\[" drc.rpt | sed 's/(.*//' | sort | uniq -c
