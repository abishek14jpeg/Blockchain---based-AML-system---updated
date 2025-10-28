#!/usr/bin/bash
set -euo pipefail

# Script to create venv, install plotting deps, generate plots and serve them
ROOT="$(dirname "$0")"
VENV="$ROOT/.venv"

# create venv if missing
if [ ! -d "$VENV" ]; then
  python3 -m venv "$VENV"
fi

# activate
source "$VENV/bin/activate"

pip install --upgrade pip
pip install matplotlib seaborn pandas

# generate plots
python3 "$ROOT/visualize_outputs.py"

# serve the plots directory
cd "$ROOT/plots"
# use a lightweight server on port 8000
python3 -m http.server 8000
