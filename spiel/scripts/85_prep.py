import json,sys
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"; P=B+"pruef/"
o=open(P+"SM_AlleAutos.tri","w")
for i in (2,6,9):
    V=[]
    for l in open(f"{B}models/out/SM_Car{i}.obj"):
        w=l.split()
        if w and w[0]=="v": V.append((w[1],str(-float(w[2])),w[3]))
        if w and w[0]=="f": o.write(" ".join(" ".join(V[int(x.split("/")[0])-1]) for x in w[1:4])+"\n")
o.close()
with open(P+"teile.txt","w") as f:
    for r in json.load(open(P+"teile.json")):
        if r[2]=="Cube" or not r[13]: continue
        if r[2]=="SM_Car0": r[2]="SM_AlleAutos"
        f.write("\t".join(str(x) for x in r)+"\n")
with open(P+"texte.txt","w") as f:
    for r in json.load(open(P+"texte.json")): f.write("\t".join(str(x) for x in r)+"\n")
