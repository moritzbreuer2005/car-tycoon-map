#!/bin/bash
# Kopiert den Stand aus dem Arbeitsordner ins Repo (Ordner spiel/). Danach selbst committen und pushen. Keine Videobilder, keine Sicherungen.
cd "$(dirname "$0")"; Z=design_repo/spiel; mkdir -p $Z
for d in verse scripts phone_out signs_out sounds antigravity tex_fx look_out; do rm -rf "$Z/$d"; cp -r $d $Z/; done
rm -rf $Z/models; mkdir -p $Z/models; cp models/*.py $Z/models/; cp -r models/out models/out_edge models/out_mini models/out_extra models/out_fx models/out_fill $Z/models/; cp models/view_{cars,plot,center,parking,strip,edge_oben,edge_intro}.png $Z/models/ 2>/dev/null
mkdir -p $Z/phone_preview; cp phone_preview/*_16x9.png phone_preview/*.py $Z/phone_preview/
cp *.md car_data.json gen_tables.py look_build.py economy.py check.py lesbar.py push_stand.sh $Z/
rm -f $Z/scripts/_run.py; find $Z -name __pycache__ -prune -exec rm -rf {} +
