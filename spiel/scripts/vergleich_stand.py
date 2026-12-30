# Laeuft ausserhalb von UEFN: vergleicht uefn_stand.json (aus _lies.py) mit den alten Modelldateien
import json,os
r=json.load(open("uefn_stand.json"))
for n,d in sorted(r.items()):
    for q in("out_v4","out_edge_v3"):
        p=f"models/{q}/{n}.obj"
        if os.path.exists(p):
            f=sum(l[:2]=="f " for l in open(p)); print(n,len(d["at"]),"x",d["tri"],"gleich" if f==d["tri"] else f"ANDERS, Datei {f}")
