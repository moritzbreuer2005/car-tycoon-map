# Vorschau der uebrigen Orte: py -3.12 view_scenes.py ziel.png mitte|strip|teile|autos
import sys
from view2 import *; import world as w; from cars import CARS
mode=sys.argv[2]
if mode=="mitte":
    p=w.plaza().add(w.lobby(),0,10500).add(w.convoy(),0,0,2,90).add(w.strip(),0,13000)
    for sx in(-1,1):
        for sy in(-1,1): p.add(w.tree(),sx*2300,sy*3200,0,0,1.4)
    g=w.build()
    for x,y,yaw in((2000,0,0),(-2000,0,180),(2000,6400,0),(-2000,6400,180)): p.add(g,x,y,0,yaw); 
    p.add(w.ground())
    V=[((0,-4300,330),(0,0,200),85),((-300,-2900,260),(1900,-3300,150),90),((400,1300,260),(-1600,3400,200),85),((-500,7400,300),(0,10500,250),80),((2600,-6500,2600),(-300,2500,0),80),((0,9700,260),(0,10800,300),85),((700,-2300,260),(1700,-3300,180),80),((-600,-2500,260),(-1500,-3250,200),75),((-600,2600,260),(-1500,3250,280),80),((14000,-9000,500),(40000,-20000,2500),85)]
if mode=="strip":
    p=w.strip()
    for i in range(19): p.add(w.shop((i*5+i//6)%6),-14850+i*1650,1350,0,0)
    for i in range(6): p.add(w.shop((i*5+2)%6),(-14800,-12900,-11000,11000,12900,14800)[i],-1450,0,180)
    for y,c,k in((-260,1,"blue"),(260,8,"yellow")): p.add(CARS[c],-14000,y,2,0,1,k)
    p.add(CARS[1],13500,-260,2,0,1,"blue"); p.add(CARS[8],14000,260,2,0,1,"yellow"); p.add(w.ground(),0,-13000)
    V=[((-12700,-1100,330),(-14000,0,60),80),((15300,-1050,420),(13100,0,40),80),((-14700,-500,300),(-10000,300,150),80),((-9000,-300,300),(-7200,1300,350),85),((2500,-1200,1500),(-3000,900,200),75),((9000,-400,280),(11500,1300,400),85)]
if mode=="autos":
    pc=[(242,244,250),(63,169,255),(163,73,255),(255,180,0),(255,59,59)]
    tile([around(c,y,q,W=380,H=250,paint=pc[i%5],dist=1.75) for i,c in enumerate(CARS) for y,q in((35,18),(90,3),(0,6),(180,6),(215,25))],sys.argv[1],5); sys.exit()
if mode=="teile":
    p=w.lobby(); figure(p,0,-700); I=[around(p,-60,10,W=700,H=460,dist=1.4)]
    for n in ["Container","Lock","Convoy","Stand","Light","Tree"]+[f"Shop{i}" for i in range(6)]: I.append(around(w.ALL[n](),*((200,15) if n=="Stand" else (30,15) if n in("Container","Convoy") else (150,8) if n=="Light" else (-65,10)),W=700,H=460,dist=1.75 if n in("Light","Tree") else 1.45))
else: I=[render(p,c,t,900,560,f) for c,t,f in V if len(sys.argv)<4 or str(V.index((c,t,f))) in sys.argv[3:]]
tile(I,sys.argv[1],3 if mode=="teile" else 2)
