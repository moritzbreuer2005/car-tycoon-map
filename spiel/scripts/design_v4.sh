#!/bin/bash
# Neue Autos (runder, eigene Markenzeichen) und runde Schrift am Rand einbauen. Teil 1 Modelle, Teil 2 Bilder. UEFN muss offen sein, keine Runde laufen.
cd "$(dirname "$0")/.."; r(){ bash scripts/run.sh "$@"; }
l(){ for k in 1 2 3 4 5 6 7 8; do o=$(r 18_lods.py "ONLY=\"$1\""); echo "$1 $(echo "$o" | tail -1)"; echo "$o" | grep -q "offen: 0" && break; done; }
if [ "$1" = modelle ]; then
  r 10h_cars.py 'DIR="out"; NAMES=[f"Car{i}" for i in range(10)]'; r gc.py | tail -1
  r 10h_cars.py 'DIR="out_mini"; NAMES=[f"Mini{i}" for i in range(10)]'; r 10h_cars.py 'DIR="out_fx"; NAMES=["Mini10"]'
  r 10h_cars.py 'DIR="out_edge"; NAMES=["EdgeBoard","EdgeShip","EdgeWater","EdgeCityA","EdgeCityB"]'
  r 10h_cars.py 'DIR="out"; NAMES=["Container","PlotDetail"]'; r 10h_cars.py 'DIR="out"; NAMES=[f"Shop{i}" for i in range(6)]'; r gc.py | tail -1; r 67_plotdetail.py
  for i in 0 10 20 30 40; do r 10g_fx.py "LO=$i; HI=$((i+10))"; r gc.py | tail -1; done; r 10g_fx.py 'LO=50; HI=60'
  l Car; l Container; l Plot; l Shop; l Mini; l Edge; l Fx; r gc.py | tail -1
fi
if [ "$1" = bilder ]; then
  python look_build.py keys > look_keys.txt
  r 90_look.py "EXT='_h.png';SRC=unreal.SceneCaptureSource.SCS_SCENE_COLOR_HDR;$(cat look_keys.txt)" | tail -2 | cut -c1-200
  python look_build.py bilder; r 19b_look_tex.py | tail -2
fi
python C:/Users/mbreu/.claude/skills/uefn-maps/scripts/uefn.py mem; echo FERTIG
