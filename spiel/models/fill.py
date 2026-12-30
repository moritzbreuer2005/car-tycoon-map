# Fuellt leere Flaechen: Gap = Pflanzstreifen zwischen zwei Plaetzen, Rim = voller Rand ausserhalb der unsichtbaren Waende, CarHull = Huelle der Ausstellautos.
import random,os
import world as w, edge as ed
from geo import *
import geo
class M(geo.M):
    # Rund-, Hecken- und Baumteile vom Kartenrand (ed.M), alles andere von geo.M. cap gibt es nur bei den Teilen vom Rand.
    walls=ed.M.walls; plan=ed.M.plan; octo=ed.M.octo; ball=ed.M.ball; band=ed.M.band
    def lathe(s,*a,**k): return ed.M.lathe(s,*a,**k) if "cap" in k else geo.M.lathe(s,*a,**k)
def person(m,x,y,z,r):
    c=r.choice(["red","blue","yellow","green","pink","sky","orange","white","purple"]); m.frus(x,y,z,56,60,44,50,104,c,r.uniform(0,90),bottom=False); m.frus(x,y,z+104,42,42,36,36,44,r.choice(["cream","brown","sand","wood"]),bottom=False)
def flowers(m,x,y,z,n,r):
    m.ball(x,y,z+8,62,34,"palm",8,2,"palm2",True)
    for i in range(n): a=r.uniform(0,6.28); q=r.uniform(8,48); m.frus(x+q*math.cos(a),y+q*math.sin(a),z+30,16,16,22,22,16,r.choice(["red","yellow","pink","white","orange","purple"]),bottom=False)
def lamp(m,x,y,z,h=430): m.lathe(x,y,z,[(20,0),(20,26),(9,34),(8,h)],"navy",8); m.lathe(x,y,z+h,[(10,0),(30,14),(30,52),(8,72)],"Lyellow",8,top="navy")
def gap():
    r=random.Random(5); m=M(); L=7560; Z=66
    m.rbox(L/2+20,0,-44,L,356,Z+44,"concrete",10,top="brown")
    for s in(-1,1): m.rbox(L/2+20,s*166,Z,L,26,10,"white",3)
    n=10; q=L/n
    for i in range(n):
        x=20+q*(i+.5); s=1 if i%2 else -1
        # dichte Hecke, davor Blumen, oben Kronen in zwei Hoehen
        m.octo(x-q*.22,s*96,Z,q*.46,100,120+r.uniform(-15,35),"palm" if i%2 else "palm2",26,top="palm2" if i%2 else "lime",bev=26)
        m.octo(x+q*.24,-s*96,Z,q*.40,100,96+r.uniform(-10,40),"palm2" if i%3 else "palm",24,top="lime" if i%3 else "palm2",bev=24)
        flowers(m,x-q*.3,-s*92,Z,7,r); flowers(m,x-q*.1,-s*96,Z,6,r); flowers(m,x+q*.16,s*94,Z,7,r); flowers(m,x+q*.36,s*92,Z,6,r)
        w.palm(m,x-q*.05,s*22,Z,r.uniform(500,640),1.0,i*1.3,7,lite=True)
        ed.tree(m,x+q*.3,-s*18,Z,r.uniform(330,430),r.uniform(130,158),("palm","moss","teal","palm")[i%4],("palm2","lime","palm2","lime")[i%4])
        if i%2==0: lamp(m,x+q*.5,0,Z)
        elif i%4==1: m.rbox(x+q*.5,0,Z,116,116,40,"navy",6); w.tyres(m,x+q*.5,0,3,52); 
        else:
            for k,(a,c) in enumerate(((0,"red"),(12,"yellow"))): m.rbox(x+q*.5,0,Z+k*92,150-k*20,150-k*20,92,c,8,a); m.rbox(x+q*.5,0,Z+k*92+38,156-k*20,156-k*20,16,"white",3,a)
    for i in range(0,n-2,2): w.bunting(m,(20+q*(i+1),0,Z+415),(20+q*(i+3),0,Z+415),70,150)
    # Anfang zur Strasse: Beet mit Fahnen
    for y in(-110,110): w.feather(m,60,y,90,"red" if y<0 else "yellow",430,Z)
    m.ball(80,0,Z,95,120,"palm",9,3,"lime",True)
    return m
def stall(m,x,y,c,r):
    m.rbox(x,y,-30,330,190,120,c,8,top="wood"); m.rbox(x,y-97,6,300,8,60,"white",3)
    for a in(-155,155):
        for b in(-88,88): m.box(x+a,y+b,-30,12,12,290,"white",bottom=False)
    for k in range(8):
        X0,X1=x-188+k*47,x-141+k*47; cc=c if k%2 else "white"; A=[(X0,y-150,246),(X1,y-150,246),(X1,y,322),(X0,y,322)]; B=[(X0,y+150,246),(X1,y+150,246),(X1,y,322),(X0,y,322)]
        m.face(A,cc,(0,-1,1)); m.face(B,cc,(0,1,1)); m.two([(X0,y-150,246),(X1,y-150,246),((X0+X1)/2,y-150,212)],cc)
    for k in range(4): m.ball(x-110+k*74,y-20,104,26,26,r.choice(["red","yellow","orange","lime","pink"]),7,3)
def rim(seed=3):
    r=random.Random(seed); m=M(); L=3200; H=L/2; z=-30
    for i in range(8):
        for j in range(2): m.rect(-H+i*400,-420+j*420,-H+(i+1)*400,(j)*420,z,"concrete" if (i+j)%2 else "sand")
    m.face([(-H,-420,-46),(H,-420,-46),(H,-420,z),(-H,-420,z)],"dark",(0,-1,0))
    # hinten Baeume in zwei Reihen, davor Staende, Laster, Autos, ganz vorne Leute
    for i in range(8):
        x=-H+200+i*400
        (w.palm(m,x,330,z,r.uniform(560,760),1.35,i*1.7,7,lite=True) if i%2 else ed.tree(m,x,320,z,r.uniform(430,560),r.uniform(170,215),("palm","moss","palm","teal")[i//2],"palm2"))
        m.octo(x+190,385,z,190,70,110,"palm2" if i%2 else "palm",22,top="lime",bev=22)
    for x,c in((-1330,"red"),(-880,"teal"),(560,"orange"),(1010,"blue")): stall(m,x,30,c,r)
    m.add(ed.lkw("yellow","white"),-150,110,z,0,.8)
    for i,(x,c) in enumerate(((-430,"pink"),(-190,"sky"),(50,"lime"),(290,"red"),(1370,"purple"))): m.add(ed.auto(c),x if i<4 else 1400,-215 if i<4 else 60,z,90,.95)
    for i in range(34): x=r.uniform(-H+60,H-60); y=r.uniform(-395,-150); (abs(x+70)>520) and person(m,x,y,z,r)
    for x in(-1560,-660,760): w.tyres(m,x,-330,3,48)
    for i,x in enumerate((-1100,-500,420,1180)): w.feather(m,x,-360,0,("red","yellow","sky","orange")[i],470,z)
    for x in(-1600+20,0,1600-20): lamp(m,x,230,z,470)
    for a,b in((-1580,0),(0,1580)): w.bunting(m,(a,230,430),(b,230,430),110,150)
    return m
def hull():
    # (x, z, halbe Breite)
    m=M(); m.loft([(-228,14,100),(228,14,100),(234,62,96),(112,86,92),(-228,90,92)],"white"); m.loft([(92,84,84),(22,134,70),(-116,136,70),(-184,88,82)],"white"); return m
NEW=dict(Gap=gap,Rim=rim,CarHull=hull)
if __name__=="__main__":
    from view import sheet
    os.makedirs("out_fill",exist_ok=True); D={k:f() for k,f in NEW.items()}
    print({k:(len(m.t),m.write(f"out_fill/SM_{k}.obj","SM_"+k)) for k,m in D.items()})
    sheet([(D["Gap"],{"yaw":205,"pitch":24}),(D["Rim"],{"yaw":-60,"pitch":18}),(D["Rim"],{"yaw":-100,"pitch":30}),(D["CarHull"],{"yaw":-35,"pitch":22})],"fill.png",2)
