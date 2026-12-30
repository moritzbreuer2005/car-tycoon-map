#!/bin/bash
# ./run.sh SKRIPT.py ["PLAETZE=[0,1]"]  -> common.py davor, laeuft im offenen UEFN
cd "$(dirname "$0")"; { [ -n "$2" ] && echo "$2"; cat common.py "$1"; } > _run.py
timeout 110 python "C:/Users/mbreu/.claude/skills/uefn-maps/scripts/uefn.py" run _run.py
