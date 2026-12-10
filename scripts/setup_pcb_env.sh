#!/usr/bin/env bash
# Set up the KiCad + SKiDL + Freerouting PCB toolchain (Ubuntu 22.04/24.04).
# Usage: bash setup_pcb_env.sh            (asks for sudo for the apt steps)
# Re-running is safe.
set -euo pipefail

KICAD_SERIES="${KICAD_SERIES:-9.0}"          # 9.0 via official PPA; set to "distro" for Ubuntu's own package
VENV="${VENV:-$HOME/.venvs/pcb}"
FR_VERSION="${FR_VERSION:-1.9.0}"
FR_DIR="${FR_DIR:-$HOME/.local/share/freerouting}"

echo "== KiCad"
sudo apt-get update
sudo apt-get install -y software-properties-common python3-venv python3-pip default-jre-headless curl
if [ "$KICAD_SERIES" != "distro" ]; then
  sudo add-apt-repository -y "ppa:kicad/kicad-${KICAD_SERIES}-releases"
  sudo apt-get update
fi
sudo apt-get install -y --install-recommends kicad      # includes symbols, footprints, 3D models, kicad-cli, pcbnew python module
KVER=$(kicad-cli version | cut -d. -f1)
echo "kicad-cli $(kicad-cli version)"

echo "== Python venv with SKiDL (sees the system pcbnew module)"
SYS_PY=$(dpkg -L python3-pcbnew 2>/dev/null | grep -oE 'python3\.[0-9]+' | head -1 || echo python3)
"/usr/bin/${SYS_PY}" -m venv --system-site-packages "$VENV"
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q skidl kinet2pcb

echo "== Freerouting $FR_VERSION (autorouter, needs Java)"
mkdir -p "$FR_DIR"
curl -fL -o "$FR_DIR/freerouting.jar" \
  "https://github.com/freerouting/freerouting/releases/download/v${FR_VERSION}/freerouting-${FR_VERSION}.jar"

echo "== Environment variables for SKiDL / kinet2pcb"
RC="$HOME/.bashrc"
MARK="# >>> pcb toolchain >>>"
if ! grep -q "$MARK" "$RC"; then
  cat >> "$RC" <<RCEOF
$MARK
export KICAD${KVER}_SYMBOL_DIR=/usr/share/kicad/symbols
export KICAD${KVER}_FOOTPRINT_DIR=/usr/share/kicad/footprints
export KICAD_SYMBOL_DIR=/usr/share/kicad/symbols
alias pcbpy="$VENV/bin/python"
alias freerouting="java -jar $FR_DIR/freerouting.jar"
# <<< pcb toolchain <<<
RCEOF
fi
# KiCad global library tables (normally created on first GUI start)
CFG="$HOME/.config/kicad/${KVER}.0"
mkdir -p "$CFG"
for t in fp-lib-table sym-lib-table; do
  [ -f "$CFG/$t" ] || cp "/usr/share/kicad/template/$t" "$CFG/$t"
done

echo "== Check"
"$VENV/bin/python" -c "import pcbnew, skidl; print('pcbnew', pcbnew.Version(), '| skidl', skidl.__version__)" 2>&1 | grep -v -e WARNING -e assert
echo "Done. Open a new shell (or 'source ~/.bashrc')."
echo "Note: the ToF node scripts were written for KiCad 7 (set_default_tool(KICAD7)); on KiCad ${KVER} change that to KICAD${KVER}."
