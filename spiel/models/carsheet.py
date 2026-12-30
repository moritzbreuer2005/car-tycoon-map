# Autos aus der Naehe: py -3.12 carsheet.py ziel.png 0 3 7  (Nummern) [gross]
import sys,time
from view2 import *; from cars import CARS
t=time.time(); pc=[(242,244,250),(63,169,255),(163,73,255),(255,180,0),(255,59,59)]
N=[int(a) for a in sys.argv[2:]] or range(10); I=[]
for i in N:
    c=CARS[i]; V=[v for t_ in c.t for v in t_[:3]]; print(i,len(c.t),[(round(min(v[k] for v in V)),round(max(v[k] for v in V))) for k in range(3)])
    for y,q in((35,16),(90,3),(0,6),(212,22)): I.append(around(c,y,q,W=470,H=300,paint=pc[i%5],dist=1.5,ss=1))
tile(I,sys.argv[1],4); print(round(time.time()-t,1),"s")
