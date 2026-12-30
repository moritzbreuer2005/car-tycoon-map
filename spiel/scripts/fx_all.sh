#!/bin/bash
# Alles fuer die Sonderautos in kleinen Paketen
cd "$(dirname "$0")/.."; bash scripts/run.sh 55_fx.py "PART=1"; bash scripts/run.sh 55_fx.py "PART=2"
for i in 0 10 20 30 40; do bash scripts/run.sh 10g_fx.py "LO=$i; HI=$((i+10))"; bash scripts/run.sh gc.py | tail -1; done
bash scripts/run.sh 10g_fx.py 'LO=50; HI=60'; bash scripts/run.sh 10g_fx.py 'ONLYNEW="Mini10"'
for k in 1 2 3 4 5 6 7 8; do r=$(bash scripts/run.sh 18_lods.py 'ONLY="Fx"'); echo "$r" | tail -1; echo "$r" | grep -q "offen: 0" && break; done
bash scripts/run.sh 18_lods.py 'ONLY="Mini10"'; bash scripts/run.sh gc.py | tail -1
python C:/Users/mbreu/.claude/skills/uefn-maps/scripts/uefn.py mem; echo FERTIG
