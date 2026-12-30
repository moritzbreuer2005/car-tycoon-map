# Kartenrand: 14 Bauteile, Anordnung, Pruefung und Vorschau. Farben und Materialplaetze wie bei den anderen Modellen (Pal, Paint).
#   py -3.12 edge.py bau            schreibt out_edge/*.obj und out_edge/edge_layout.json, zaehlt, prueft freie Flaechen
#   py -3.12 edge.py ebenen         sucht fast gleiche Ebenen (Flimmern) wie zcheck.py, je Teil und wo Teile sich beruehren
#   py -3.12 edge.py bild NAME ...  Vorschau view_edge_NAME.png (Namen: siehe VIEWS)
#   py -3.12 edge.py teile          alle Bauteile einzeln, view_edge_teile.png
# out_edge/geo_base.py ist eine eingefrorene Kopie von geo.py, damit Umbauten dort diesen Rand nicht zerbrechen.
import sys,os,math,json,random
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+"/out_edge"; sys.path.insert(0,OUT)
from geo_base import *
from geo_base import M as Base
G0=-60  # Fuss aller Teile, der Rasen liegt bei -44
class M(Base):
    def band(s,x,y,z,sx,sy,h,c,yaw=0,slot="Pal"):
        # nur vier Seiten, fuer Fensterbaender
        r=math.radians(yaw); C,S=math.cos(r),math.sin(r); q=[(x+a*C-b*S,y+a*S+b*C) for a,b in((-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2))]; s.walls(q,z,h,c,slot)
    def walls(s,q,z,h,c,slot="Pal",q2=None):
        # Seitenwaende eines Grundrisses gegen den Uhrzeigersinn, q2 = Grundriss oben
        q2=q2 or q
        for i in range(len(q)):
            a,b=q[i],q[(i+1)%len(q)]; e,f=q2[i],q2[(i+1)%len(q)]
            s.face([(*a,z),(*b,z),(*f,z+h),(*e,z+h)],c,(b[1]-a[1],a[0]-b[0],0),slot)
    def plan(s,x,y,sx,sy,ch,yaw=0):
        r=math.radians(yaw); C,S=math.cos(r),math.sin(r); a,b=sx/2,sy/2
        return [(x+u*C-v*S,y+u*S+v*C) for u,v in((-a+ch,-b),(a-ch,-b),(a,-b+ch),(a,b-ch),(a-ch,b),(-a+ch,b),(-a,b-ch),(-a,-b+ch))]
    def octo(s,x,y,z,sx,sy,h,c,ch=40,yaw=0,top=None,bev=0,slot="Pal"):
        # Quader mit abgeschraegten senkrechten Kanten, bev = Schraege oben
        q=s.plan(x,y,sx,sy,ch,yaw); s.walls(q,z,h-bev,c,slot)
        if bev: p=s.plan(x,y,sx-2*bev,sy-2*bev,ch,yaw); s.walls(q,z+h-bev,bev,top or c,"Pal" if top else slot,p); q=p
        s.face([(*v,z+h) for v in q],top or c,(0,0,1),"Pal" if top else slot)
    def lathe(s,x,y,z,prof,c,n=12,slot="Pal",cap=True):
        # Drehkoerper aus [(Radius,Hoehe)] von unten nach oben; c = Farbe oder f(Ring,Streifen)->(Farbe,Platz)
        A=[2*math.pi*i/n for i in range(n)]
        for k in range(len(prof)-1):
            (r,h),(R,H)=prof[k],prof[k+1]
            for i in range(n):
                a,b=A[i],A[(i+1)%n]; m=A[i]+math.pi/n; col,sl=c(k,i) if callable(c) else (c,slot)
                p=[(x+q*math.cos(w),y+q*math.sin(w),z+t) for q,w,t in((r,a,h),(r,b,h),(R,b,H),(R,a,H))]
                if r<.01: p=p[1:]
                elif R<.01: p=p[:3]
                s.face(p,col,((H-h)*math.cos(m),(H-h)*math.sin(m),r-R),sl)
        if cap and prof[-1][0]>.01:
            r,h=prof[-1]; col,sl=c(len(prof)-2,0) if callable(c) else (c,slot); s.face([(x+r*math.cos(w),y+r*math.sin(w),z+h) for w in A],col,(0,0,1),sl)
    def ball(s,x,y,z,r,h,c,n=9,k=3,top=None,half=False):
        # Busch oder Baumkrone; top = hellere obere Haelfte
        lo=0 if half else -90; q=[(r*math.cos(math.radians(lo+(90-lo)*i/k)),h*math.sin(math.radians(lo+(90-lo)*i/k))) for i in range(k+1)]
        s.lathe(x,y,z,q,(lambda j,i:(top if top and j>=k/2 else c,"Pal")),n,cap=False)
import geo as _G; from cars import AB
FONT={k:v.split("/") for k,v in dict(A="0110/1001/1111/1001/1001",B="1110/1001/1110/1001/1110",D="1110/1001/1001/1001/1110",E="1111/1000/1110/1000/1111",F="1111/1000/1110/1000/1000",
 H="1001/1001/1111/1001/1001",I="1/1/1/1/1",K="1001/1010/1100/1010/1001",L="1000/1000/1000/1000/1111",N="1001/1101/1011/1001/1001",O="0110/1001/1001/1001/0110",P="1110/1001/1110/1000/1000",
 R="1110/1001/1110/1010/1001",S="0111/1000/0110/0001/1110",T="11111/00100/00100/00100/00100",U="1001/1001/1001/1001/0110",W="10001/10001/10101/11011/10001",Y="10001/01010/00100/00100/00100").items()}
class Face:
    # Zeichenflaeche an einer Wand: Mitte o, Blickrichtung yaw, a = rechts, b = oben (vom Betrachter aus)
    def __init__(s,m,o,yaw): r=math.radians(yaw); s.m,s.o=m,o; s.f=(math.cos(r),math.sin(r),0); s.u=(math.sin(r),-math.cos(r),0)
    def P(s,a,b,d): return (s.o[0]+s.u[0]*a+s.f[0]*d,s.o[1]+s.u[1]*a+s.f[1]*d,s.o[2]+b)
    def poly(s,p,c,d=8,slot="Pal"): s.m.face([s.P(a,b,d) for a,b in p],c,s.f,slot)
    def rect(s,x0,y0,x1,y1,c,d=8,slot="Pal"): s.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],c,d,slot)
    def disc(s,x,y,r,c,d=8,n=16,ry=None): s.poly([(x+r*math.cos(2*math.pi*i/n),y+(ry or r)*math.sin(2*math.pi*i/n)) for i in range(n)],c,d)
    def text(s,t,x,y,h,c,d=8):
        # runde Linienschrift in denselben Feldern wie die fruehere Pixelschrift (gleiche Breite und Hoehe)
        T=_G.M()
        k=h/5; x-=(sum((len(FONT[q][0])+1 if q!=" " else 3) for q in t)-1)*k/2; sw=k*1.12
        for q in t:
            if q==" ": x+=3*k; continue
            w=len(FONT[q][0]); W_=max(.01,w*k-sw); H_=h-sw
            for p in AB[q]: T.stroke([(((a-.5)*W_ if q!="I" else 0)+x+w*k/2,(b/1.6-.5)*H_+y) for a,b in p],sw,s.P(0,0,d),s.u,(0,0,1),"white",1,s.f)
            x+=(w+1)*k
        for v in T.t: s.m.face(list(v[:3]),c,s.f)
def palm(m,x,y,z=0,h=420,k=1,seed=0,n=7):
    b=math.radians(seed*77); dx,dy=math.cos(b),math.sin(b); p=[(x+dx*q*q*h*.14,y+dy*q*q*h*.14,z+q*h) for q in(0,.5,1)]; r=[19*k,13*k,10*k]
    for i in range(2):
        A,B=[[(p[j][0]+r[j]*math.cos(a),p[j][1]+r[j]*math.sin(a),p[j][2]) for a in(2*math.pi*e/6 for e in range(6))] for j in(i,i+1)]
        for e in range(6): w=2*math.pi*(e+.5)/6; m.face([A[e],A[(e+1)%6],B[(e+1)%6],B[e]],"wood" if i else "brown",(math.cos(w),math.sin(w),0))
    X,Y,Z=p[2]
    for i in range(n):
        a=2*math.pi*i/n+seed; c,s=math.cos(a),math.sin(a); L=(160+30*(i%2))*k; w=34*k; q=lambda d,e,f:(X+c*d-s*e,Y+s*d+c*e,Z+f)
        for g in(-1,1): t="palm2" if g<0 else "palm"; m.two([q(4*k,0,4*k),q(L*.5,g*w,38*k),q(L*.62,0,56*k)],t,"palm"); m.two([q(L*.62,0,56*k),q(L*.5,g*w,38*k),q(L,0,-38*k)],t,"palm")
def tree(m,x,y,z,h,r,c="palm",t="palm2",n=8,nah=False):
    if not nah: m.lathe(x,y,z,[(r*.16,0),(r*.13,h-r*.5)],"brown",6,cap=False); m.ball(x,y,z+h,r,r*1.05,c,n,4,t); return
    # runde Krone aus vier Ballen statt eines eckigen
    m.lathe(x,y,z,[(r*.22,0),(r*.15,h*.2),(r*.12,h-r*.5)],"brown",9,cap=False); m.ball(x,y,z+h,r*.86,r*.95,c,14,7,t); w=(x*.7+y*1.3)%6.28
    for i,(q,u) in enumerate(((.56,-.22),(.5,-.05),(.54,-.3))): d=w+i*2.09; m.ball(x+math.cos(d)*r*.62,y+math.sin(d)*r*.62,z+h+u*r,r*q,r*q*.95,c,11,5,t)
def auto(c):
    m=M(); m.loft([(-212,34,88),(206,34,88),(216,72,85),(112,94,84),(-204,102,84)],c); m.loft([(96,92,76),(28,146,62),(-112,146,62),(-182,99,76)],"glass"); m.box(-42,0,143,132,118,8,c,bottom=False)
    for x in(-128,130): m.cyl(x,-93,34,34,186,"rubber","y",8,cap="steel")
    m.box(212,0,62,12,150,14,"Lyellow",bottom=False); m.box(-208,0,72,12,150,14,"Lred",bottom=False); return m
def lkw(c,k="white",slot="Pal"):
    m=M(); m.octo(-130,0,110,980,250,280,k,18); [Face(m,(-130,s*125,210),90*s).rect(-460,-45,460,45,c,5,slot) for s in(-1,1)]; m.box(-60,0,76,1080,110,34,"ink",bottom=False)
    m.loft([(395,60,122),(610,60,122),(616,170,120),(590,300,116),(470,345,112),(395,345,112)],c,slot); m.loft([(560,214,125),(613,214,123),(588,292,120),(560,292,120)],"glass"); m.box(614,0,62,18,254,40,"dark",bottom=False)
    for x in(-520,-400,250,500): m.cyl(x,-128,50,50,256,"rubber","y",8,cap="steel")
    return m
def feather(m,x,y,yaw,c,h=480,z=0,w=120):
    r=math.radians(yaw); u=(math.cos(r),math.sin(r)); P=lambda a,b:(x+u[0]*a,y+u[1]*a,z+b); m.box(x,y,z,10,10,h,"steel",yaw,bottom=False)
    m.two([P(5,h*.36),P(w,h*.42),P(w,h*.8),P(w*.6,h*.97),P(5,h)],c); m.two([P(5,h*.26),P(w,h*.32),P(w,h*.42),P(5,h*.36)],"white" if c!="white" else "red")
def kiste(m,x,y,z,yaw,c,L=610,w=240,h=250):
    # Container: Koerper mit dunklen Rahmen an den Enden
    m.box(x,y,z,L,w,h,c,yaw,bottom=False); r=math.radians(yaw)
    for e in(-1,1): m.band(x+math.cos(r)*e*(L/2-14),y+math.sin(r)*e*(L/2-14),z,34,w+8,h-2,"ink",yaw)
CC=["red","teal","orange","navy2","yellow","sky","rust","green","white","purple"]; FLC=["red","yellow","sky","white","orange","green"]
def tag(m,n,slot="Paint"): m.t[n:]=[(*t[:5],slot) for t in m.t[n:]]  # alles ab Dreieck n bekommt den Lack

# ---------- 1 Hafen: Wasser, Strand, Kaimauer, Leuchtturm, Segelboote (steht einmal auf 0,0)
SHORE=[(15600,-13000),(16300,-15600),(17600,-19000),(20500,-22500),(25500,-25200),(33000,-27500),(62000,-31000)]
WZ=-24; N1=52000
def water():
    m=M(); r=random.Random(5); F=62000
    # Wasser in zwei Toenen: hell am Ufer, satt weiter draussen
    near=[(20400,N1),(20400,7600),(19600,-9000),(20600,-15500),(23500,-19500),(28500,-22300),(35500,-24200),(F,-27200)]
    m.face([(x,y,WZ) for x,y in SHORE[::-1]+[(15600,9400),(18200,9400),(18200,N1)]+near],"sky",(0,0,1)); m.face([(x,y,WZ) for x,y in near+[(F,N1)]],"blue",(0,0,1))
    # Strand: Schaum, Sandkante, Ruecken bis unter den Rasen
    def strand(P):
        N=[]
        for i,p in enumerate(P): a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)]; d=unit((b[0]-a[0],b[1]-a[1],0)); N.append((d[1],-d[0]))  # landeinwaerts
        s=lambda j,q,z:(P[j][0]+N[j][0]*q,P[j][1]+N[j][1]*q,z)
        for i in range(len(P)-1):
            for q0,z0,q1,z1,c in((-170,WZ+10,20,WZ+12,"white"),(20,WZ+12,900,14,"sand"),(900,14,2100,-62,"sand")): m.face([s(i,q0,z0),s(i+1,q0,z0),s(i+1,q1,z1)],c,(0,0,1)); m.face([s(i,q0,z0),s(i+1,q1,z1),s(i,q1,z1)],c,(0,0,1))
    strand(SHORE); strand([(18200,N1),(18200,24000)])
    m.face([(15600,-13000,G0),(15600,-13000,0),(12150,-13000,0),(12150,-13000,G0)],"dark",(0,-1,0))
    # Kaiflaeche
    y0,y1=-13000,10000; n=9
    for i in range(n): a,b=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n; m.rect(12150,a,15600,b,0,"quay" if i%2 else "quay2")
    m.face([(12150,y0,G0),(12150,y1,G0),(12150,y1,0),(12150,y0,0)],"dark",(-1,0,0)); m.face([(12150,y1,G0),(16500,y1,G0),(16500,y1,0),(12150,y1,0)],"dark",(0,1,0))
    m.rect(15600,9400,18200,y1,0,"quay"); m.rect(16500,y1,18200,24000,0,"quay2"); m.face([(16500,y1,G0),(16500,24000,G0),(16500,24000,0),(16500,y1,0)],"dark",(-1,0,0)); m.face([(16500,24000,G0),(18200,24000,G0),(18200,24000,0),(16500,24000,0)],"dark",(0,1,0))
    # Kaimauer mit gelber Kante, Poller, Kranschienen
    def wall(x0,y0,x1,y1,nx,ny):
        L=math.hypot(x1-x0,y1-y0); yaw=math.degrees(math.atan2(y1-y0,x1-x0)); cx,cy=(x0+x1)/2,(y0+y1)/2
        m.face([(x0,y0,G0),(x1,y1,G0),(x1,y1,0),(x0,y0,0)],"dark",(nx,ny,0)); m.box(cx-nx*27,cy-ny*27,-4,L-6,60,16,"yellow",yaw,bottom=False)
        for i in range(int(L//2400)): t=(i+.5)/(L//2400); x,y=x0+(x1-x0)*t-nx*130,y0+(y1-y0)*t-ny*130; m.lathe(x,y,-2,[(26,0),(34,50),(48,70)],lambda k,i:("ink" if k<1 else "red","Pal"),6)
    wall(15600,-13000,15600,9400,1,0); wall(15600,9400,18200,9400,0,-1); wall(18200,9400,18200,24000,1,0)
    for x in(14000,15150): m.box(x,-1700,-4,34,22000,10,"steel",bottom=False)
    # Leuchtturm auf Felsen
    X,Y=21500,-10800
    for a,b,q,c in((0,0,((1050,0),(900,170),(640,300)),"steel"),(780,500,((520,0),(400,150),(220,230)),"plate"),(-820,-420,((420,0),(300,120),(160,170)),"plate")): m.lathe(X+a,Y+b,-80,q,c,9)
    m.lathe(X,Y,215,[(330,0),(300,480),(268,960),(238,1440),(210,1920)],lambda k,i:("red" if k%2 else "white","Pal"),12); m.lathe(X,Y,2130,[(330,0),(330,60)],"navy2",12); m.lathe(X,Y,2188,[(180,0),(180,254)],"Lyellow",10,cap=False)
    m.lathe(X,Y,2440,[(270,0),(150,130),(24,220),(24,380)],"red",12); m.octo(X-430,Y+60,200,520,420,230,"white",20); m.frus(X-430,Y+60,430,580,480,300,30,150,"red")
    # Segelboote und Bojen
    for x,y,w,c in((20000,-4500,70,"red"),(23500,5200,110,"yellow"),(27500,-14500,40,"white"),(20800,-15200,150,"orange"),(28500,9500,95,"pink")):
        b=M(); b.loft([(-420,30,120),(470,55,16),(300,-40,60),(-380,-40,100)],"white"); b.box(-60,0,28,300,120,60,"wood",bottom=False); b.lathe(0,0,30,[(9,0),(7,1150)],"steel",5)
        b.two([(-14,0,130),(-400,0,150),(-14,0,1130)],c); b.two([(14,0,140),(400,0,90),(14,0,1000)],"white" if c!="white" else "sky"); m.add(b,x,y,WZ+4,w,1.25)
    for i,(x,y) in enumerate(((18800,-8200),(19500,2500),(22800,-1800),(22300,12000))): m.lathe(x,y,WZ,[(110,0),(110,60),(50,200),(50,280)],"red" if i%2 else "yellow",8); m.ball(x,y,WZ+300,46,46,"Lred" if i%2 else "Lyellow",6,2)
    # Einzelstuecke der Stadt: Fernsehturm hinter der Mitte, Dachschild auf dem Hotel von CityA_03
    X1,Y1=-1400,23800; m.lathe(X1,Y1,G0,[(620,0),(320,1700),(210,7600)],"white",12,cap=False); m.lathe(X1,Y1,7500,[(200,0),(1050,550),(1050,900),(600,1400),(230,1560)],lambda k,i:(("plate2","glass","white","red")[k],"Pal"),16); m.lathe(X1,Y1,9050,[(130,0),(90,1300),(20,3200)],lambda k,i:(("white","red")[k],"Pal"),8)
    hx,hy,hz=4600+3850,18100-430,2936*1.06; m.box(hx,hy,hz,1500,30,540,"navy"); m.box(hx,hy,hz-20,1540,44,26,"gold"); [Face(m,(hx,hy+s*15,hz+275),90*s).text("DRIFT INN",0,0,215,"Lyellow",20) for s in(-1,1)]
    # wenige breite Wellenstriche
    for i in range(30):
        x,y=r.uniform(20900,33000),r.uniform(-15000,24000)
        if math.hypot(x-X,y-Y)<1700: continue
        w=r.uniform(260,700); m.face([(x,y-w,WZ+12),(x+44,y,WZ+12),(x,y+w,WZ+12),(x-44,y,WZ+7)],"sky" if i%3 else "white",(0,0,1))
    return m
# ---------- 2 Containerbruecke. x = zum Wasser, Beine bei x -575 und 575
def crane():
    m=M(); H=2900
    def B(a,b,w,h): n=len(m.t); m.beam(a,b,w,h,"red"); tag(m,n)
    for x in(-575,575):
        for y in(-560,560): B((x,y,60),(x,y*.86,H),130,130); m.box(x,y,-50,150,380,120,"ink",bottom=False); m.box(x,y*.985,300,154,154,150,"white",bottom=False)
        B((x,-540,1050),(x,540,1050),110,130); B((x,-485,H),(x,485,H),130,150)
    for y in(-1,1):
        B((-575,y*515,1300),(575,y*500,H-60),80,80); B((-1700,y*190,H+90),(3900,y*190,H+90),90,170); B((575,y*482,H),(480,y*120,4150),90,90); B((-575,y*482,H),(480,y*120,4150),70,70)
        for x in(3300,1900,-1500): m.beam((480,y*120,4120),(x,y*190,H+190),34,34,"steel")
    for x in(-1700,1600,3900): m.box(x,0,H+30,70,384,110,"white")
    m.box(480,0,4110,150,330,90,"white"); m.lathe(480,0,4198,[(40,0),(40,70)],"Lred",8); m.octo(-1100,0,H+176,620,460,330,"white",40); [Face(m,(-1100,s*230,H+350),90*s).rect(-230,-60,230,60,"glass",5) for s in(-1,1)]
    m.box(2325,0,H-50,460,330,60,"ink"); m.octo(1960,0,H-240,200,200,220,"glass",30,top="white")
    for x in(2150,2500):
        for y in(-70,70): m.beam((x,y,H-50),(x,y,1750),10,10,"ink")
    m.box(2325,0,1701,520,200,60,"yellow"); kiste(m,2325,0,1450,0,"orange"); m.box(2325,0,1444,600,236,8,"orange"); return m
# ---------- 3 Containerschiff. x = Bug, Wasserlinie bei z 0
def ship():
    m=M(); r=random.Random(3)
    S=[(-5400,560,700,640),(-4700,800,850,560),(2600,820,850,560),(4000,560,760,600),(4900,220,470,700),(5550,20,60,800)]  # x, halbe Breite unten, oben, Deckhoehe
    def P(q,t,sd): x,a,b,d=q; return (x+(t*120 if x>4500 else 0),sd*(a+(b-a)*t),-60+(d+60)*t)
    for a,b in zip(S,S[1:]):
        for sd in(-1,1):
            for z0,z1,c,sl in((0,.24,"red","Pal"),(.24,.3,"white","Pal"),(.3,1,"navy2","Paint")): q=[P(a,z0,sd),P(b,z0,sd),P(b,z1,sd),P(a,z1,sd)]; m.face(q[:3],c,(.2,sd,0),sl); m.face([q[0],q[2],q[3]],c,(.2,sd,0),sl)
        q=[P(a,1,-1),P(b,1,-1),P(b,1,1),P(a,1,1)]; m.face(q[:3],"dark",(0,0,1)); m.face([q[0],q[2],q[3]],"dark",(0,0,1))
    m.face([P(S[0],t,s) for t,s in((0,-1),(0,1),(1,1),(1,-1))],"navy2",(-1,0,0),"Paint")
    # Ladung: Buchten mit Containern, nur die sichtbaren Seiten
    HS=[3,4,4,3,4,2]
    for b,hs in enumerate(HS):
        x=-2350+b*1010; W=6 if b<5 else 4; m.box(x,0,560,930,W*250-30,hs*250-20,"ink",bottom=False)
        for h in range(hs):
            for sd in(-1,1): Face(m,(x,sd*(W*125-15),560+h*250+125),90*sd).rect(-455,-112,455,108,r.choice(CC),6)
            for e in(-1,1):
                o=HS[b+e] if 0<=b+e<6 else 0
                if h<o and not(b==4 and e>0): continue
                for w in range(W): Face(m,(x+e*465,(w-(W-1)/2)*250,560+h*250+125),0 if e>0 else 180).rect(-112,-112,112,108,r.choice(CC),6)
        for w in range(W): y=(w-(W-1)/2)*250; m.rect(x-455,y-108,x+455,y+108,560+hs*250-14,r.choice(CC))
    # Aufbau, Bruecke, Schornstein, Rettungsboote
    m.octo(-3950,0,550,1250,1420,1250,"white",120)
    for k in range(4):
        for a,w,d in((0,1420,625),(90,1010,710),(180,1420,625),(270,1010,710)): Face(m,(-3950+d*round(math.cos(math.radians(a))),d*round(math.sin(math.radians(a))),760+k*280),a).rect(-w/2+140,-55,w/2-140,55,"glass",7)
    m.octo(-3780,0,1800,820,1900,330,"white",60); Face(m,(-3370,0,1970),0).rect(-860,-75,860,75,"glass",7); [Face(m,(-3780,s*950,1970),90*s).rect(-340,-75,340,75,"glass",7) for s in(-1,1)]; m.octo(-3780,0,2130,900,1980,40,"orange",60)
    m.lathe(-3700,0,2170,[(26,0),(20,620)],"steel",6); m.box(-3700,0,2560,60,520,40,"white"); m.lathe(-3700,0,2788,[(30,0),(30,50)],"Lred",6)
    m.lathe(-4850,0,560,[(330,0),(330,620),(330,900),(300,900),(300,1060)],lambda k,i:(("white","Pal"),("navy2","Paint"),("ink","Pal"),("ink","Pal"))[k],12)
    for sd in(-1,1): m.octo(-3000,sd*720,640,560,150,150,"orange",50); Face(m,(200,sd*838,330),90*sd).text("HAPPY HONK",0,0,250,"white",24)
    m.lathe(4650,0,680,[(20,0),(14,520)],"steel",6); m.lathe(4650,0,1198,[(30,0),(30,42)],"Lyellow",6); return m
# ---------- 4 Containerlager mit Sattelzug, 1500 (x) mal 3000 (y)
def stacks():
    m=M(); r=random.Random(11); H=[[3,4,4,2],[2,3,3,1]]; last=None
    for j in range(2):
        for i in range(4):
            for k in range(H[j][i]):
                c=r.choice([q for q in CC[:9] if q!=last]); last=c; kiste(m,-560+i*265,-1000+j*660,k*252,90,c)
    kiste(m,-560,500,0,8,"yellow"); m.add(lkw("navy2","white","Paint"),-430,1130,4,0,1)
    for y in(-1420,700): m.octo(620,y,-4,110,110,94,"yellow",20,top="ink")
    m.lathe(640,-300,-4,[(30,0),(30,44),(17,44),(11,1500)],"steel",8)
    for s in(-1,1): m.box(640+s*70,-300,1490,130,180,60,"dark"); m.box(640+s*70,-300,1482,110,160,10,"Lwhite")
    return m
# ---------- 5 Stadt vorne: 9000 breit, 3000 tief, von beiden Seiten schoen
def haus(m,x,y,w,d,h,c,fl=380,bh=180,ch=60,z0=330,roof="white",slot="Pal",slit=False):
    m.octo(x,y,G0,w,d,h-G0,c,ch,slot=slot); S=[(Face(m,(x,y+s*d/2,0),90*s),w) for s in(-1,1)]+[(Face(m,(x+s*w/2,y,0),0 if s>0 else 180),d) for s in(-1,1)]
    for F,W in S:
        if slit: k=max(2,int(W//400)); [F.rect((i-(k-1)/2)*W*.86/k-90,z0,(i-(k-1)/2)*W*.86/k+90,h-190,"glass",18) for i in range(k)]
        else:
            q=random.Random(int(x+y+W)); a0,a1=-W/2+ch+30,W/2-ch-30; n=max(3,int((a1-a0)//230)); g=(a1-a0)/n; K=max(1,int((h-z0-60)//fl))
            for i in range(K):
                z=z0+i*fl; F.rect(a0-14,z-26,a1+14,z-8,"white",30); F.rect(a0,z,a1,z+bh,"glass",18)
                for k in range(n):
                    u=a0+k*g
                    if q.random()<.22: F.rect(u+16,z+8,u+g-16,z+bh-8,"yellow",26)
                    else: F.poly([(u+g*.22,z+20),(u+g*.36,z+20),(u+g*.56,z+bh-20),(u+g*.42,z+bh-20)],"plate2",26)
                    if k: F.rect(u-13,z,u+13,z+bh,c if slot=="Pal" else "white",36)
            F.rect(-95,0,95,210,"white",24); F.rect(-75,0,75,190,"ink",32); F.rect(-6,0,6,190,"white",40)
    m.octo(x,y,h-20,w+50,d+50,56,roof,ch); m.octo(x,y,h-110,w+24,d+24,34,"white",ch)
def dach(m,x,y,z,w,d,r):
    # Dachaufbauten: Bruestung, Klimageraete, Wassertank, Antenne
    for sx in(-1,1): m.box(x+sx*(w/2-20),y,z,40,d,70,"white",bottom=False); m.box(x,y+sx*(d/2-20),z,w-80,40,70,"white",bottom=False)
    for k in range(3):
        X,Y=x+r.uniform(-.3,.3)*w,y+(k-1)*d*.3; m.box(X,Y,z,170,130,110,"concrete",bottom=False); m.lathe(X,Y,z+110,[(50,0),(50,16)],lambda k,i:("steel" if k<1 else "ink","Pal"),8)
    X,Y=x+r.choice((-1,1))*w*.27,y; m.box(X,Y,z,20,20,150,"ink",bottom=False); m.lathe(X,Y,z+120,[(95,0),(95,180),(110,180),(8,250)],"rust",9)
    m.lathe(x-w*.1,y+d*.2,z,[(10,0),(5,420)],"steel",5); m.lathe(x-w*.1,y+d*.2,z+415,[(20,0),(20,34)],"Lred",5)
def cityA():
    m=M(); rd=random.Random(5)
    haus(m,-3900,0,1150,1300,2500,"cream",roof="red"); m.lathe(-3900,150,2530,[(190,0),(190,300),(235,300),(0,460)],lambda k,i:("rust" if k<1 else "white","Pal"),10)  # Wasserturm
    haus(m,-2500,200,1300,1500,3700,"blue",slot="Paint",slit=True); m.octo(-2500,200,3730,800,950,420,"white",60); m.lathe(-2500,200,4148,[(22,0),(14,700)],"steel",6); m.lathe(-2500,200,4840,[(40,0),(40,60)],"Lred",6)
    # runder Turm mit Baendern und Kuppel
    m.lathe(-950,-100,G0,[(640,0),(640,2960)],"white",14,cap=False); [m.lathe(-950,-100,300+i*430,[(652,0),(652,210)],"glass",14,cap=False) for i in range(6)]; m.lathe(-950,-100,2890,[(700,0),(700,80)],"teal",14); m.ball(-950,-100,2968,600,430,"teal",14,3,"teal",True); m.lathe(-950,-100,3385,[(16,0),(6,420)],"gold",6)
    # Stufenturm
    for w,z0,h,k,c in((1350,G0,2360,5,"orange"),(1000,2300,1300,3,"yellow"),(640,3600,800,1,"white")):
        m.octo(700,250,z0,w,w,h,c,90); m.octo(700,250,z0+h-10,w+40,w+40,50,"white",90)
        for i in range(k): [Face(m,(700+round(math.cos(math.radians(a)))*w/2,250+round(math.sin(math.radians(a)))*w/2,max(z0,0)+260+i*400),a).rect(-w/2+130,0,w/2-130,190,"glass",9) for a in(0,90,180,270)]
    m.frus(700,250,4430,420,420,30,30,900,"gold",bottom=False)
    # Haus mit schraegem Glasdach
    haus(m,2250,-100,1300,1250,1900,"purple",roof="steel"); q=[(1600,-725,1930),(2900,-725,1930),(2900,525,1930),(1600,525,1930)]; t=[(2900,-725,2700),(2900,525,2700)]
    m.hull([[q[0],q[1],t[0]],[q[3],q[2],t[1]],[q[1],q[2],t[1],t[0]],[q[0],t[0],t[1],q[3]]],"white",cols={3:"sky"})
    # Hotel (das Dachschild gibt es nur einmal, siehe water)
    haus(m,3850,150,1350,1400,2900,"pink",roof="teal"); m.octo(3850,250,2930,700,600,260,"white",60)
    # niedrige Haeuser und Baeume davor und dahinter
    for x,y,w,h,c,k in((-3200,-1250,1150,760,"teal","white"),(-1750,-1300,900,620,"yellow","rust"),(1650,-1250,1250,700,"red","white"),(3050,-1300,900,900,"sky","white"),(-2300,1450,1500,800,"orange","white"),(2300,1450,1700,700,"teal","white")):
        s=-1 if y<0 else 1; m.octo(x,y,G0,w,700,h-G0,c,30); m.octo(x,y,h-6,w+50,750,36,k,30); F=Face(m,(x,y+s*350,0),90*s); n=max(3,int(w//260)); g=(w-120)/n
        for i in range(n):
            u=-w/2+60+i*g
            if i==n//2: F.rect(u+30,0,u+g-30,250,"white",8); F.rect(u+45,0,u+g-45,235,"ink",15)
            else: F.rect(u+20,95,u+g-20,h*.42+10,"white",8); F.rect(u+32,107,u+g-32,h*.42-2,"yellow" if i%3==0 else "glass",15); F.poly([(u+60,125),(u+90,125),(u+130,h*.42-20),(u+100,h*.42-20)],"plate2",21)
            F.rect(u+30,h*.55-12,u+g-30,h*.8+12,"white",8); F.rect(u+42,h*.55,u+g-42,h*.8,"glass" if (i+int(x))%2 else "yellow",15)
            c2=("red","orange","blue")[int(abs(x))%3] if i%2 else "white"; m.hull([[F.P(u+a,h*.46+b,e) for a,b,e in((0,30,4),(g,30,4),(g,-20,110),(0,-20,110))],[F.P(u+a,h*.46+b,e) for a,b,e in((0,18,4),(g,18,4),(g,-32,110),(0,-32,110))]],c2)
        m.box(x-w*.25,y,h+28,170,130,100,"concrete",bottom=False); m.box(x+w*.2,y,h+28,110,110,150,"steel",bottom=False)
    for x,y,z,w,d in((-3900,-300,2530,1050,500),(3850,150,2930,1250,1300)): dach(m,x,y,z+6,w,d,rd) if z<2600 else None
    for x,y,z in((-2650,100,4150),(-2350,330,4150),(3750,150,3190),(3980,330,3190)): m.box(x,y,z,170,130,110,"concrete",bottom=False); m.lathe(x,y,z+110,[(50,0),(50,16)],lambda k,i:("steel" if k<1 else "ink","Pal"),8)
    for a in range(4): t=math.radians(45+90*a); m.beam((-950+640*math.cos(t),-100+640*math.sin(t),2975),(-950+640*math.cos(t),-100+640*math.sin(t),3120),14,14,"white")
    for x,y in((-4150,-1250),(-2400,-1500),(200,-1350),(2350,-1500),(4000,-1350),(-3800,1500),(-600,1400),(3900,1450)): tree(m,x,y,G0,560,250,n=7)
    return m
# ---------- 6 Stadt hinten: helle, sehr hohe Tuerme, 15000 breit
def cityB():
    m=M()
    for x,y,w,d,h,c,k,g in((-6600,0,1900,1700,5200,"concrete",5,"plate"),(-4300,500,1700,1700,8200,"steel",7,"plate2"),(-2300,-300,1500,1500,6100,"white",6,"plate"),(2100,300,1800,1600,9300,"concrete",8,"plate2"),(4200,-300,1700,1500,6600,"steel",6,"plate2"),(6500,300,2000,1700,7600,"white",6,"plate")):
        m.octo(x,y,G0,w,d,h-G0,c,180,top="white"); f=(h-900)/k
        for i in range(k): m.band(x,y,600+i*f,w+60,d-400,f*.5,g); m.band(x,y,600+i*f,w-400,d+60,f*.5,g)
        for s_ in(-1,1):
            for F,W in((Face(m,(x,y+s_*(d+60)/2,0),90*s_),w-400),(Face(m,(x+s_*(w+60)/2,y,0),0 if s_>0 else 180),d-400)):
                n=max(3,int(W//330)); q=random.Random(int(x+W+s_))
                for i in range(k):
                    z=600+i*f
                    for j in range(1,n): F.rect(-W/2+W*j/n-22,z,-W/2+W*j/n+22,z+f*.5,"white",40)
                    for j in range(n):
                        if q.random()<.3: F.rect(-W/2+W*j/n+50,z+f*.06,-W/2+W*(j+1)/n-50,z+f*.44,"sky" if q.random()<.6 else "yellow",30)
        if h<8000 and x!=4200: m.box(x+w*.22,y+d*.2,h-10,330,300,230,"concrete",bottom=False); m.box(x-w*.25,y-d*.2,h-10,220,260,150,"steel",bottom=False)
    m.octo(-4300,500,8190,1100,1100,900,"white",120); m.lathe(-4300,500,9080,[(50,0),(16,1500)],"steel",6); m.frus(2100,300,9290,1500,1300,60,60,1700,"plate2",bottom=False); m.octo(4200,-300,6590,1100,900,500,"sky",100); m.lathe(6500,300,7590,[(700,0),(560,300),(0,480)],"sky",12)
    return m
# ---------- 7 Tribuene, Vorderseite +x, 4000 breit
def stand():
    m=M(); r=random.Random(21); R=7; D=136; Z=70
    m.box(690,0,G0,20,4000,190,"blue",bottom=False); m.box(690,0,126,34,4040,14,"white")
    for i in range(10): Face(m,(700,-1800+i*400,50),0).poly([(-90,-45),(0,-45),(50,0),(0,45),(-90,45),(-40,0)],("yellow","white","red","white")[i%4],4)
    for k in range(R):
        x=560-k*D; z=60+k*Z; m.rect(x-D/2,-2000,x+D/2,2000,z,"concrete" if k%2 else "steel"); m.face([(x+D/2,-2000,z-Z),(x+D/2,2000,z-Z),(x+D/2,2000,z),(x+D/2,-2000,z)],("red","white","navy2")[k%3],(1,0,0))
        for j in range(13):
            if j in(3,6,9) or r.random()<.08: continue
            y=-1860+j*310+r.uniform(-50,50); c=r.choice(["red","blue","yellow","green","pink","sky","orange","white"]); m.frus(x,y,z,56,84,44,66,110,c,bottom=False); m.frus(x,y,z+110,46,46,38,38,46,r.choice(["cream","brown","sand","wood"]),bottom=False)
            if r.random()<.2: m.frus(x+10,y,z+158,14,90,26,130,54,c,bottom=False)
    top=60+(R-1)*Z; b=560-(R-1)*D-D/2
    for s in(-1,1):
        p=[(560+D/2,G0)]+[(560+D/2-(k+e)*D,60+k*Z) for k in range(R) for e in(0,1)]+[(b,G0)]; m.face([(x,s*2000,z) for x,z in p],"white",(0,s,0)); m.box(560-3*D,s*2012,G0,900,20,130,"red",bottom=False)
    # Rueckwand mit grossen Pfeilen, Dach auf Stuetzen, Fahnen
    m.box(b-20,0,G0,40,4040,1180,"navy2",bottom=False); m.box(b-20,0,1060,60,4080,40,"yellow")
    for i in range(7): Face(m,(b-40,-1620+i*540,420),180).poly([(-150,-170),(20,-170),(150,0),(20,170),(-150,170),(-20,0)],"yellow" if i%2 else "white",8)
    F=[(b-90,-2100,1240),(b-90,2100,1240),(640,2100,1420),(640,-2100,1420)]; U=[(x,y,z-50) for x,y,z in F]; m.hull([F,U]+[[F[i],F[(i+1)%4],U[(i+1)%4],U[i]] for i in range(4)],"white",cols={1:"sky",4:"red"})
    for i in range(5): Y=-1900+i*950; m.beam((b-20,Y,1090),(b-20,Y,1210),34,34,"steel"); m.beam((b,Y,900),(360,Y,1310),30,40,"steel")
    for i in range(6): feather(m,b-60,-2000+i*800,90,FLC[i],330,1235,110)
    return m
# ---------- 8 Werbeturm: drei Seiten, drei erfundene Marken. Seite 0 = +x
def board():
    m=M(); w,h,z=1900,950,1300; d=w/2/math.tan(math.radians(60))+40
    for k in range(3): a=math.radians(60+120*k); m.lathe(500*math.cos(a),500*math.sin(a),G0,[(52,0),(44,850)],"white",8,cap=False)
    m.lathe(0,0,G0,[(760,0),(760,90),(690,90),(610,150),(300,185)],lambda k,i:("concrete" if k<2 else "palm2","Pal"),12)
    A=[(math.cos(math.radians(60+120*k))*1185,math.sin(math.radians(60+120*k))*1185) for k in range(3)]
    for q in(z-h/2-90,z+h/2+50): m.prism(A,q,40,"white"); m.face([(x,y,q) for x,y in A],"ink",(0,0,-1))
    for k in range(3):
        th=120*k; r=math.radians(th); o=(d*math.cos(r),d*math.sin(r),z); F=Face(m,o,th); m.box(o[0]-14*math.cos(r),o[1]-14*math.sin(r),z-h/2-50,24,w+100,h+100,"white",th)
        F.rect(-w/2,-h/2,w/2,h/2,("sky","navy","orange")[k],3)
        if k==0: # Toast
            F.text("TURBO",350,170,225,"navy",10); F.text("TOAST",360,-150,212,"red",10); X=-560; F.poly([(X-250,-300),(X+250,-300),(X+250,120),(X+290,200),(X+230,320),(X-230,320),(X-290,200),(X-250,120)],"wood",9); F.poly([(X-205,-255),(X+205,-255),(X+205,110),(X+240,190),(X+195,275),(X-195,275),(X-240,190),(X-205,110)],"cream",15)
            for s in(-1,1): F.disc(X+s*85,70,38,"ink",21,10)
            F.poly([(X-110,-40),(X+110,-40),(X+60,-120),(X-60,-120)],"red",21)
        if k==1: # Banane
            F.text("BANANA",350,180,198,"Lyellow",10); F.text("OIL",350,-130,270,"white",10); X=-560; A1=[math.radians(-170+20*i) for i in range(9)]
            B=[(X+270*math.cos(a),120+330*math.sin(a)) for a in A1]; I=[(X+215*math.cos(a),150+190*math.sin(a)) for a in A1]
            for i in range(8): F.poly([B[i],B[i+1],I[i+1],I[i]],"yellow",9)
            for q in(B[0],B[8]): F.disc(q[0]*.985+X*.015,q[1]+22,40,"brown",15,8)
        if k==2: # wackliges Rad
            F.text("WOBBLE",350,160,190,"white",10); F.text("WHEELS",350,-130,190,"ink",10); X=-590; F.disc(X,0,330,"ink",9,18,300); F.disc(X,0,215,"white",15,16,190)
            for i in range(5): a=2*math.pi*i/5+.3; F.poly([(X+q*math.cos(a)-e*math.sin(a),(q*math.sin(a)+e*math.cos(a))*.9) for q,e in((40,-30),(185,-42),(185,42),(40,30))],"red",21)
            F.disc(X,0,62,"yellow",27,12)
    return m
# ---------- 9 Riesenrad, dreht in der Ebene y-z, Vorderseite +x
def wheel():
    m=M(); R,C,N=2100,2650,16; pc=["red","yellow","sky","green","orange","pink","white","purple"]
    m.lathe(0,0,G0,[(1500,0),(1500,100),(1400,100),(1400,130)],lambda k,i:("navy2" if k<2 else "concrete","Pal"),16)
    for x in(-1,1):
        for y in(-1,1): m.beam((x*560,y*1050,60),(x*250,y*60,C),130,130,"white"); m.box(x*560,y*1050,60,240,240,110,"red",bottom=False)
        P=[(x*190,R*math.cos(2*math.pi*(i+.5)/N),C+R*math.sin(2*math.pi*(i+.5)/N)) for i in range(N)]
        for i in range(N): m.beam(P[i],P[(i+1)%N],50 if i%2 else 44,90 if i%2 else 84,"red" if i%2 else "white")
        for i in range(0,N,2): a=2*math.pi*(i+.5)/N; m.beam((x*190,130*math.cos(a),C+130*math.sin(a)),P[i],30,34,"steel")
        F=Face(m,(x*290,0,C),0 if x>0 else 180); F.disc(0,0,310,"yellow",6,16); F.poly([(math.sin(math.pi*i/5)*(250 if i%2==0 else 105),math.cos(math.pi*i/5)*(250 if i%2==0 else 105)) for i in range(10)],"red",14)
    m.cyl(-285,0,C,320,570,"white","x",16)
    for i in range(N):
        a=2*math.pi*(i+.5)/N; y,z=R*math.cos(a),C+R*math.sin(a); c=pc[i%8]; m.lathe(0,y,z-330,[(90,0),(165,50),(165,130),(150,130),(150,220),(180,220),(120,290),(0,315)],lambda k,i:("glass" if k==3 else c,"Pal"),6,cap=False)
    m.octo(1150,620,40,420,420,300,"white",40); m.lathe(1150,620,338,[(330,0),(0,200)],lambda k,i:("red" if i%2 else "white","Pal"),10); Face(m,(1360,620,230),0).rect(-130,-60,130,60,"glass",6); return m
# ---------- 10 Heissluftballon, 0 = Korbboden
def balloon():
    m=M(); P=[(120,330),(330,560),(560,880),(640,1180),(580,1450),(380,1680),(0,1810)]
    m.lathe(0,0,0,P,lambda k,i:(("yellow" if i%2 else "navy2","Pal") if k==3 else ("red","Paint") if i%4<2 else ("white","Pal")),16,cap=False)
    m.octo(0,0,0,150,150,120,"wood",24,top="ink"); m.box(0,0,-3,130,130,8,"brown"); m.band(0,0,96,162,162,26,"brown")
    for x in(-1,1):
        for y in(-1,1): m.beam((x*62,y*62,115),(x*80,y*80,350),6,6,"ink")
    m.lathe(20,0,118,[(24,0),(18,66)],"blue",6); m.lathe(20,0,182,[(17,0),(17,34)],"cream",6); return m
# ---------- 11 Hochstrasse, 6000 lang in x, Fahrbahn auf 1300
def bridge():
    m=M(); D=1300
    for i in range(2): m.rect(-3000+i*3000,-518,i*3000,518,D,"asphalt2" if i else "asphalt")
    for s in(-1,1):
        m.box(0,s*540,D-150,6000,44,240,"white"); m.box(0,s*563,D-60,5992,14,70,"blue"); m.face([(-3000,s*518,D-152),(3000,s*518,D-152),(3000,s*330,D-240),(-3000,s*330,D-240)],"steel",(0,s*.4,-1))
    m.face([(-3000,-330,D-240),(3000,-330,D-240),(3000,330,D-240),(-3000,330,D-240)],"steel",(0,0,-1))
    for x in(-1500,1500):
        m.octo(x,0,G0,300,420,D-340,"concrete",70); m.frus(x,0,D-410,300,420,340,900,180,"concrete"); m.octo(x,0,G0,420,560,150,"steel",70)
        for s in(-1,1): m.lathe(x,s*545,D+80,[(13,0),(9,620)],"steel",5); m.beam((x,s*545,D+690),(x,s*330,D+730),12,12,"steel"); m.box(x,s*330,D+712,50,120,14,"Lwhite")
    for i in range(6): m.rect(-2750+i*1000,-9,-2250+i*1000,9,D+4,"white")
    for x,y,a,o in((-2000,250,180,auto("yellow")),(-300,250,180,lkw("red","white","Paint")),(1900,-250,0,auto("red")),(-1700,-250,0,auto("sky"))): m.add(o,x,y,D+2,a,1.12)
    return m
# ---------- 12 Huegel mit Windrad und Baeumen
def hill():
    m=M(); n=14; R=[(4300,-10),(3700,520),(2800,1050),(1700,1430),(600,1560)]; J=[1+.13*math.sin(4*math.pi*i/n+.6)+.06*math.sin(10*math.pi*i/n) for i in range(n)]
    V=[[(q*(J[i]*.6+.4 if k>2 else J[i])*math.cos(2*math.pi*i/n),q*(J[i]*.6+.4 if k>2 else J[i])*.8*math.sin(2*math.pi*i/n),G0+h+10) for i in range(n)] for k,(q,h) in enumerate(R)]
    for k in range(4):
        for i in range(n): a,b,c,d=V[k][i],V[k][(i+1)%n],V[k+1][(i+1)%n],V[k+1][i]; m.face([a,b,c],("grass2","grass2","grass","lime")[k],(0,0,1)); m.face([a,c,d],("grass2","grass2","grass","lime")[k],(0,0,1))
    m.face(V[4],"lime",(0,0,1))
    m.lathe(0,0,1450,[(120,0),(90,1500),(62,3000)],"white",10); m.octo(40,0,4440,420,170,170,"white",40); m.cyl(240,0,4525,85,90,"red","x",10,r2=30)
    for k in range(3):
        a=math.radians(90+120*k+12); u=(math.cos(a),math.sin(a)); P=lambda d,e:(275,u[0]*d-u[1]*e,4525+u[1]*d+u[0]*e); m.two([P(50,-30),P(420,-95),P(1500,-28),P(1700,0),P(1500,18),P(420,60),P(50,40)],"white","concrete")
    for x,y,s in((2300,500,1),(2650,-300,1.25),(1900,-1150,.95),(3050,850,.85),(-1800,900,1.1),(-2500,-200,1.2),(1200,1500,1)): tree(m,x,y,1500-(math.hypot(x,y/.8)/4000)**1.5*1500-150,620*s,330*s,"palm" if s<1.1 else "teal","palm2" if s<1.1 else "palm",7)
    return m
# ---------- 13 Hain: Palmen, runde Baeume, Buesche, Steine auf einer Grasinsel
def grove():
    m=M(); m.lathe(0,0,G0,[(980,0),(900,45),(600,70)],"grass2",12)
    for i,(x,y,h,k) in enumerate(((-480,-200,820,1.7),(-120,330,1020,1.9),(330,-330,900,1.75),(560,280,700,1.5))): palm(m,x,y,-5,h,k,i*1.7+1,7)
    tree(m,60,-60,0,560,270,nah=True); tree(m,-640,330,-10,420,210,"teal","palm2",nah=True)
    for x,y,s,c in((-760,-120,130,"palm"),(-300,-520,160,"palm2"),(700,-80,150,"palm2"),(380,600,140,"palm"),(-330,650,120,"palm2")): m.ball(x,y,-20,s,s*.95,c,14,6,"lime" if c=="palm2" else "palm2",True)
    m.lathe(560,-480,-20,[(130,0),(110,70),(50,110)],"steel",7); return m
# ---------- 14 Ringstrasse, 3300 lang in x: Hecke, Fahrbahn, Leitplanke, Reifen, Laterne, Fahnen
VL,VW=3300,1100
def verge():
    m=M(); h=VL/2; z=-18; m.rect(-h,-550,0,550,z,"asphalt"); m.rect(0,-550,h,550,z,"asphalt2")
    for s in(-1,1): m.face([(-h,s*550,G0),(h,s*550,G0),(h,s*550,z),(-h,s*550,z)],"dark",(0,s,0)); m.rect(-h,s*505-9,h,s*505+9,z+4,"white"); m.face([(s*h,-550,G0),(s*h,550,G0),(s*h,550,z),(s*h,-550,z)],"dark",(s,0,0))
    for i in range(3): m.rect(-1300+i*1100,-9,-900+i*1100,9,z+4,"white")
    # Hecke mit weichen Kanten, dazwischen weiss-blaue Pfosten
    for x,l in((-1120,900),(0,980),(1120,900)): m.octo(x,-690,G0,l,130,165,"palm",28,top="palm2",bev=28)
    for x in(-560,560): m.octo(x,-690,G0,90,90,130,"white",18,top="blue")
    # Leitplanke, Reifenstapel, Laterne, Fahnen
    for i in range(4): m.box(-h+412+i*825,628,G0,22,20,125,"steel",bottom=False)
    for i in range(3): m.box(-1100+i*1100,612,14,1100,14,46,"white" if i!=1 else "red")
    for i in range(3): m.lathe(-520+i*104,740,-46,[(46,k*36) for k in range(4 if i==1 else 3)],lambda k,j,i=i:(("rubber","white","red")[k],"Pal"),8)
    m.lathe(500,720,G0,[(28,0),(28,40),(13,40),(9,740)],lambda k,i:("ink" if k<2 else "steel","Pal"),6,cap=False); m.beam((500,720,672),(500,500,705),12,12,"steel"); m.box(500,480,694,46,130,14,"dark"); m.box(500,480,688,36,110,7,"Lwhite")
    feather(m,-1280,740,0,"red",520,-50,130); feather(m,1180,740,0,"yellow",520,-50,130); return m
ALL=dict(EdgeWater=water,EdgeCrane=crane,EdgeShip=ship,EdgeStacks=stacks,EdgeCityA=cityA,EdgeCityB=cityB,EdgeStand=stand,EdgeBoard=board,EdgeWheel=wheel,EdgeBalloon=balloon,EdgeBridge=bridge,EdgeHill=hill,EdgeGrove=grove,EdgeVerge=verge)
PC=dict(Common="F2F4FA",Rare="3FA9FF",Epic="A349FF",Legendary="FFB400",Mythic="FF3B3B",Diamond="7DF3FF")  # MI_Paint_* aus 10a.py

# ---------- Anordnung: (Name, Modell, x, y, z, Drehung, (kx,ky,kz), Lack oder None, nah = Kollision und Schatten)
def place():
    L=[]; cnt={}
    def p(t,x,y,z=0,yaw=0,k=1,lack=None,nah=False): cnt[t]=cnt.get(t,0)+1; L.append((f"Edge_{t}_{cnt[t]:02d}",("Edge"+t) if t!="Tree" else "Tree",x,y,z,yaw,k if isinstance(k,tuple) else (k,k,k),lack,nah))
    # Osten: Hafen
    p("Water",0,0,nah=True)
    for i,y in enumerate((-9300,-3600,2700,7900)): p("Crane",14575,y,0,0,(1,1,(1,.94,1.05,.97)[i]),("Mythic","Rare","Legendary","Mythic")[i],True)
    for i,(y,a) in enumerate(((-11000,0),(-6600,180),(-700,0),(5200,180))): p("Stacks",12990 if a else 13160,y,0,a,1,("Rare","Mythic","Epic","Legendary")[i],True)
    p("Ship",17000,-4400,WZ,90,1,"Rare"); p("Ship",26500,5000,WZ,68,1.05,"Mythic"); p("Ship",21500,17500,WZ,-95,.9,"Legendary")
    # Westen: Rennpark
    for y in(-6400,0,6400): p("Stand",-13150,y,0,0,1,None,True)
    p("Wheel",-17600,3200,0,12,1.15); p("Board",-11300,-11000,0,60,1,None,True); p("Board",11300,-11000,0,0,1,None,True); p("Board",-13800,9600,0,90,.85,None,True)  # in den Ecken, damit hinter den Plaetzen Ruhe bleibt
    # Sueden: Hochstrasse ueber Land und Wasser, beide Enden im Huegel
    for i in range(7): p("Bridge",-18200+i*6000,-17600,0,180*(i%2),1,("Rare","Epic","Mythic","Legendary")[i%4])
    p("Board",0,-13100,0,210,1,None,True)
    # Tribuenen und Werbung an der Rennstrecke
    for s in(-1,1): p("Stand",s*6300,10520,0,90,(.9,1,.9),None,True)
    p("Board",-17700,13000,0,240,1,None,True); p("Board",17350,13000,0,180,.85,None,True)
    # Norden: Stadt in zwei Ebenen, zieht sich um die Nordwestecke
    for i,x in enumerate((-13800,-4600,4600,13700)): p("CityA",x,18100+(i%2)*500,0,180*(i%2),(1,1,(1,.88,1.06,.9)[i]),("Rare","Legendary","Epic","Mythic")[i])
    p("CityA",-21800,11500,0,90,1,"Diamond")
    for x,y,a,k in((-21000,25500,20,1),(-6000,26500,180,1.05),(9400,26000,0,.95),(-26200,14400,85,.8)): p("CityB",x,y,0,a,k)
    # Huegel mit Windraedern
    for x,y,a,k in((-23500,-3500,20,1.15),(-25500,5000,200,1.3),(-21800,-10500,75,1),(-23600,-17800,0,1.3),(-12500,-24500,200,1.2),(-2500,-25500,330,1.35),(7500,-24500,90,1.15),(17500,-27000,150,1.2),(23200,-17600,180,1.25)): p("Hill",x,y,0,a,k)
    # Ballons
    for x,y,z,k,c in((-15500,-9000,3300,1.3,"Mythic"),(-19500,-2500,5200,1.2,"Legendary"),(-16500,9000,4200,1.2,"Epic"),(-7000,-15000,4300,1.25,"Rare"),(6500,-20500,5600,1.3,"Mythic"),(19500,-7500,5400,1.2,"Legendary"),(9500,17000,5600,1.2,"Rare")): p("Balloon",x,y,z,x%360,k,c)
    # Haine
    for x,y,k in((-3300,10550,.85),(3300,10550,.85),(-9200,10500,.8),(9200,10500,.8),(-13300,-3200,1.05),(-13300,3200,1.05),(-9000,-13000,1.25),(-4600,-13300,1.1),(4600,-13300,1.15),(9300,-13000,1.25),(-13500,-14000,1.35),(-17800,-6300,1.4)): p("Grove",x,y,0,(x*7+y*3)%360,k,None,True)
    # Ringstrasse
    for i in range(6):
        for s in(-1,1): p("Verge",s*11300,-10450+VL*(i+.5),0,-90 if s>0 else 90,1,None,True)
    k=2*10540/7/VL  # endet vor den Ecken, dort steht je ein Werbeturm als Verkehrsinsel
    for i in range(7): p("Verge",(i-3)*VL*k,-11000,0,180,(k,1,1),None,True)
    # einzelne Palmen (vorhandenes SM_Tree) als Uebergang
    for x,y,k in((11300,9750,1.5),(-11300,9750,1.5),(2700,-10000,1.3),(-2700,-10000,1.3),(-15200,8300,1.8),(-15200,1200,1.8),(16900,15600,1.6),(-16900,10900,1.7),(-16700,15000,1.8)): p("Tree",x,y,-40,(x+y)%360,k,None,True)
    return L

# ---------- Ausgabe mit weichen Normalen: Kanten unter 42 Grad werden verrundet beleuchtet, groessere bleiben hart
def glatt(t,grad=42):
    from collections import defaultdict
    C=math.cos(math.radians(grad)); D=defaultdict(list); K=lambda v:(round(v[0],1),round(v[1],1),round(v[2],1)); out=[]
    for a,b,c,n,_,_ in t:
        g=cross(sub(b,a),sub(c,a)); A=math.sqrt(dot(g,g))
        for v in(a,b,c): D[K(v)].append((n,A))
    for x in t:
        N=[]
        for v in x[:3]:
            q=[0,0,0]
            for n,A in D[K(v)]:
                if dot(n,x[3])>C: q=[p+o*A for p,o in zip(q,n)]
            N.append(unit(q) or x[3])
        out.append((*x[:3],tuple(N),x[4],x[5]))
    return out
def schreib(t,path,name):
    # wie geo.write (UEFN spiegelt Y beim Import), aber mit Normalen je Ecke
    sl=sorted({x[5] for x in t},key=lambda a:(a=="Pal",a)); V={};U={};N={};F=[]; ix=lambda d,k:d.setdefault(k,len(d)+1)
    for g in sl:
        F.append("usemtl "+g)
        for x in t:
            if x[5]!=g: continue
            i=IDX[x[4]]; u=((i%8+.5)/8,1-(i//8+.5)/8)
            F.append("f "+" ".join(f"{ix(V,(round(p[0],2),round(-p[1],2),round(p[2],2)))}/{ix(U,u)}/{ix(N,(round(n[0],4),round(-n[1],4),round(n[2],4)))}" for p,n in((x[0],x[3][0]),(x[2],x[3][2]),(x[1],x[3][1]))))
    open(path,"w").write("\n".join([f"o {name}"]+["v %.2f %.2f %.2f"%v for v in V]+["vt %g %g"%u for u in U]+["vn %g %g %g"%n for n in N]+F)+"\n"); return sl
def lies(path):
    V=[];U=[];N=[];T=[];g="Pal"; names=[p[0] for p in PAL]
    for l in open(path):
        w=l.split()
        if not w: continue
        if w[0]=="v": V.append((float(w[1]),-float(w[2]),float(w[3])))
        elif w[0]=="vt": U.append(int(float(w[1])*8)+8*int((1-float(w[2]))*8))
        elif w[0]=="vn": N.append((float(w[1]),-float(w[2]),float(w[3])))
        elif w[0]=="usemtl": g=w[1]
        elif w[0]=="f": q=[tuple(int(y)-1 for y in z.split("/")) for z in w[1:]]; a,c,b=q; i=U[a[1]]; T.append((V[a[0]],V[b[0]],V[c[0]],(N[a[2]],N[b[2]],N[c[2]]),names[i] if i<len(names) else "white",g))
    return T
# ---------- Vorschau: Tiefenpuffer, Rueckseiten fehlen wie im Spiel, weiche Schattierung, kein Dunst
COL={n:tuple(int(h[k:k+2],16) for k in(0,2,4)) for n,h,_ in PAL}; GLOW={n:g for n,_,g in PAL}
SUN=unit((-.45,-.35,.82)); SKY=((60,150,240),(150,215,248))
def bild(S,cam,to,W=1280,H=720,fov=80):
    # S = [(Dreiecke, x,y,z, yaw, (kx,ky,kz), Lackfarbe)]
    from array import array; from PIL import Image
    f=unit(sub(to,cam)); r=unit(cross((0,0,1),f)); u=cross(f,r); k=W/2/math.tan(math.radians(fov/2)); img=[]; NEAR=10
    for y in range(H): t=min(1,y/H*1.6); img.append(bytearray(bytes(int(a+(b-a)*t) for a,b in zip(*SKY))*W))
    Z=[array("f",[0])*W for _ in range(H)]; memo={}
    def farbe(c,s,g,d): # s = Licht in 1/64
        q=(c,s,g,d)
        if q not in memo: l=s/64; l=l+(1.08-l)*g; memo[q]=bytes(int(min(255,v*l)*(1-d/40)+w*d/40) for v,w in zip(c,SKY[1]))
        return memo[q]
    for T,X,Y,ZZ,yaw,(kx,ky,kz),lack in S:
        a=math.radians(yaw); C,Sn=math.cos(a),math.sin(a)
        for x in T:
            P=[]
            for v in x[:3]: p,q=v[0]*kx,v[1]*ky; w=(X+p*C-q*Sn-cam[0],Y+p*Sn+q*C-cam[1],ZZ+v[2]*kz-cam[2]); P.append((dot(w,r),dot(w,u),dot(w,f)))
            if P[0][2]<NEAR and P[1][2]<NEAR and P[2][2]<NEAR: continue
            n=cross(sub(P[1],P[0]),sub(P[2],P[0])); D=dot(n,P[0])
            n0=x[3][0]; w=(n0[0]*kx,n0[1]*ky)
            # Umlauf im Bild gegen die Normale pruefen: (r,u,f) ist linkshaendig zur Welt
            fn=unit(cross(sub(x[1],x[0]),sub(x[2],x[0])))
            if not fn: continue
            if dot(fn,n0)<0: n=(-n[0],-n[1],-n[2]); D=-D
            if D>=0 if HAND>0 else D<=0: continue
            L=[]
            for m in x[3]: mx,my=m[0]*C-m[1]*Sn,m[0]*Sn+m[1]*C; L.append(.52+.12*m[2]+.06*abs(mx)+.52*max(0,mx*SUN[0]+my*SUN[1]+m[2]*SUN[2]))
            Q=[(*p,l) for p,l in zip(P,L)]
            if min(p[2] for p in P)<NEAR:
                O=[]
                for i in range(3):
                    p,q=Q[i],Q[(i+1)%3]
                    if p[2]>=NEAR: O.append(p)
                    if (p[2]>=NEAR)!=(q[2]>=NEAR): t=(NEAR-p[2])/(q[2]-p[2]); O.append(tuple(g+(h-g)*t for g,h in zip(p,q)))
                Q=O
            R=[(W/2+p[0]*k/p[2],H/2-p[1]*k/p[2]) for p in Q]; E=len(R); ys=[q[1] for q in R]; xs=[q[0] for q in R]
            if max(xs)<0 or min(xs)>W: continue
            y0=max(0,math.ceil(min(ys)-.5)); y1=min(H-1,math.floor(max(ys)-.5))
            if y0>y1 or abs(D)<1e-6: continue
            zx=n[0]/k/D; zy=-n[1]/k/D; zc=n[2]/D-zx*W/2-zy*H/2; dist=sum(p[2] for p in Q)/E; d=min(12,int(dist/4500))
            c=lack if x[5]=="Paint" and lack else (242,244,250) if x[5]=="Paint" else (95,191,63) if x[5]=="Trim" else COL[x[4]]; g=GLOW[x[4]] if x[5]=="Pal" else 0
            flat=max(L)-min(L)<.02 or max(xs)-min(xs)<3; px=farbe(c,int(L[0]*64),g,d)
            for y in range(y0,y1+1):
                yy=y+.5; I=[]
                for i in range(E):
                    (ax,ay),(bx,by)=R[i],R[(i+1)%E]
                    if (ay<=yy)!=(by<=yy): t=(yy-ay)/(by-ay); I.append((ax+(bx-ax)*t,Q[i][3]+(Q[(i+1)%E][3]-Q[i][3])*t))
                if len(I)<2: continue
                I.sort(); xa=max(0,math.ceil(I[0][0]-.5)); xb=min(W-1,math.floor(I[-1][0]-.5))
                if xa>xb: continue
                row=Z[y]; im=img[y]; z=zc+zy*yy+zx*(xa+.5)
                if flat:
                    for q in range(xa,xb+1):
                        if z>row[q]: row[q]=z; im[3*q:3*q+3]=px
                        z+=zx
                else:
                    ds=(I[-1][1]-I[0][1])/max(1e-6,I[-1][0]-I[0][0]); l=(I[0][1]+ds*(xa+.5-I[0][0]))*64; ds*=64
                    for q in range(xa,xb+1):
                        if z>row[q]: row[q]=z; im[3*q:3*q+3]=farbe(c,int(l),g,d)
                        z+=zx; l+=ds
    return Image.frombytes("RGB",(W,H),b"".join(img))
HAND=1
hexrgb=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
def welt():
    # vorhandene Welt aus den fertigen Dateien in models/out (dort arbeitet jemand anders, hier wird nur gelesen)
    A={}; q=lambda n:A.setdefault(n,lies(f"{HERE}/out/SM_{n}.obj")); S=[]; a=lambda n,x,y,z=0,yaw=0,k=1,c=None:S.append((q(n),x,y,z,yaw,(k,k,k),c))
    a("Ground",0,0); a("Plaza",0,0); a("Lobby",0,10500); a("Strip",0,13000)
    for X,yaw in((2000,0),(-2000,180)):
        for j in(-1,0,1):
            Y=j*6400; s=1 if yaw==0 else -1; a("PlotFloor",X,Y,0,yaw); a("PlotBuild",X,Y,0,yaw)
            for i in range(8): a("Stand",X+s*7260,Y+s*(-2310+i*660),0,yaw)
    for i in range(19): a(f"Shop{(i*5+i//6)%6}",-14850+i*1650,14350)
    for i in range(6): a(f"Shop{(i*5+2)%6}",(-14800,-12900,-11000,11000,12900,14800)[i],11550,0,180)
    for i,(x,y) in enumerate(((5900,-6400),(6700,-900),(-5900,800),(-14000,12740),(-14000,13260))): a(f"Car{i}",x,y,2,90*(i<3),1,hexrgb(list(PC.values())[i]))
    return S
def rand(A=None):
    A=A if A is not None else {}; S=[]
    for l,n,x,y,z,yaw,k,c,_ in place():
        if n not in A: A[n]=lies(f"{OUT}/SM_{n}.obj" if n!="Tree" else f"{HERE}/out/SM_Tree.obj")
        S.append((A[n],x,y,z,yaw,k,hexrgb(PC[c]) if c else None))
    return S
VIEWS=dict( # Kamera, Ziel, Blickwinkel. Augenhoehe 170, Spielkamera etwa 260
 platz_nord=((0,-2600,250),(0,6000,700),80),platz_sued=((-250,2600,250),(100,-9000,500),80),platz_ost=((500,-3200,260),(9000,-3230,900),85),platz_west=((-300,3200,260),(-9000,3200,900),85),
 plot1=((2900,-6100,250),(9000,-6900,600),85),plot1_hof=((8300,-3900,250),(14000,-7500,900),85),plot5=((-2900,-250,250),(-9000,400,600),85),plot5_hof=((-9900,-2600,250),(-14000,1200,900),85),
 strip=((-14900,12500,300),(-6000,13500,500),85),strip_ende=((13500,12300,260),(19000,14200,700),85),strip_sued=((3000,13900,300),(6500,10500,500),85),
 intro=((2150,-6200,1300),(5800,-6400,0),70),intro_west=((-2150,200,1300),(-5800,0,0),70),ecke=((-9900,-9750,300),(-11700,-11600,250),85),oben=((-2500,-19500,9000),(1500,3000,0),80),oben2=((30000,-14000,9500),(3000,3000,0),75),lobby=((0,8800,260),(300,14000,900),85))
def frei():
    # nichts vom Rand darf in Plaetze, Mitte, Lobby, Strecke, Geschaefte oder die Wege dazwischen ragen
    Z={"Plaetze Ost":(2000,-9600,10300,9600),"Plaetze West":(-10300,-9600,-2000,9600),"Mitte, Weg und Lobby":(-2000,-9600,2000,11600),"Strecke":(-15900,11650,15900,14350),"Geschaefte Nord":(-15650,14290,15650,15400),"Geschaefte Sued W":(-15560,10550,-10240,11650),"Geschaefte Sued O":(10240,10550,15560,11650)}
    hit={}; near={}; cells={}; T={n:f().t for n,f in ALL.items()}; T["Tree"]=lies(f"{HERE}/out/SM_Tree.obj")
    def clip(p,ax,v,s): 
        o=[]
        for i in range(len(p)):
            a,b=p[i-1],p[i]; x,y=s*(a[ax]-v),s*(b[ax]-v)
            if (x>=0)!=(y>=0): t=x/(x-y); o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
            if y>=0: o.append(b)
        return o
    for l,n,x,y,z,yaw,(kx,ky,kz),_,_ in place():
        r=math.radians(yaw); C,S=math.cos(r),math.sin(r)
        for t in T[n]:
            p=[(x+v[0]*kx*C-v[1]*ky*S,y+v[0]*kx*S+v[1]*ky*C) for v in t[:3]]; X=[q[0] for q in p]; Y=[q[1] for q in p]
            for zn,(x0,y0,x1,y1) in Z.items():
                g=max(x0-max(X),min(X)-x1,y0-max(Y),min(Y)-y1)
                if g<near.get(zn,(1e9,))[0]: near[zn]=(round(g),l)
                if g<0:
                    q=p
                    for c in((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)): q=clip(q,*c) if q else q
                    if len(q)>2: hit.setdefault((zn,l),0); hit[(zn,l)]+=1
            lo=min(v[2] for v in t[:3])*kz+z
            if n!="EdgeWater" and lo<250 and max(X)-min(X)<1500 and max(Y)-min(Y)<1500:
                for i in range(int(min(X)//150),int(max(X)//150)+1):
                    for j in range(int(min(Y)//150),int(max(Y)//150)+1): cells.setdefault((i,j),set()).add(l)
    print("In gesperrten Flaechen:",hit or "nichts"); print("Kleinster Abstand (cm, negativ = nur Rechtecke ueberschneiden sich):",near)
    from collections import Counter
    c=Counter(tuple(sorted(s)[:2]) for s in cells.values() if len(s)>1); print("Randteile, die sich am Boden beruehren (Felder 150 cm):",dict(c)); return hit
def bau():
    from collections import Counter
    C=Counter(p[1] for p in place()); su=0; inf={}; box={}; os.makedirs(OUT,exist_ok=True)
    for n,f in ALL.items():
        t=glatt(f().t); sl=schreib(t,f"{OUT}/SM_{n}.obj","SM_"+n); inf[n]=len(t); su+=len(t)*C[n]; V=[v for x in t for v in x[:3]]; box[n]=[round(g(v[i] for v in V)) for g in(min,max) for i in range(3)]
        print(f"{n:12} {len(t):5} x {C[n]:2} = {len(t)*C[n]:6}  {sl}  {[round(g(v[i] for v in V)) for g in(min,max) for i in range(3)]}")
    k=len(lies(f"{HERE}/out/SM_Tree.obj")); su+=k*C["Tree"]; print(f"Tree {k} x {C['Tree']}"); print("SUMME",su,"Dreiecke,",sum(C.values()),"Teile,",len(ALL),"Modelle")
    h=frei(); json.dump(dict(teile=place(),dreiecke=inf,summe=su,box=box,gesperrt=[list(x) for x in h]),open(OUT+"/edge_layout.json","w"),indent=0)
def ebenen():
    import importlib.util,geo_base; sys.modules["geo"]=geo_base; sp=importlib.util.spec_from_file_location("zc",HERE+"/zcheck.py"); z=importlib.util.module_from_spec(sp); sp.loader.exec_module(z); z.TOL=1.9
    print("Summe",sum(z.check(n,f(),6) for n,f in ALL.items()))
    g=M(); T={n:f().t for n,f in ALL.items()}  # alle Teile zusammen: liegen verschiedene Teile in derselben Ebene?
    for l,n,x,y,q,yaw,(kx,ky,kz),_,_ in place():
        if n!="Tree":
            r=math.radians(yaw); C,S=math.cos(r),math.sin(r); W=lambda v:(x+v[0]*kx*C-v[1]*ky*S,y+v[0]*kx*S+v[1]*ky*C,q+v[2]*kz)
            for t in T[n]: g.t.append((W(t[0]),W(t[1]),W(t[2]),unit((t[3][0]/kx*C-t[3][1]/ky*S,t[3][0]/kx*S+t[3][1]/ky*C,t[3][2]/kz)),t[4],l))
    h=[x for x in z.coplanar(g.t) if x[0]>50]; print("Zusammen:",len(g.t),"Dreiecke,",len(h),"Paare"); [print("   ","%.0f cm2 %s/%s bei %s Normale %s"%x) for x in h[:15]]
if __name__=="__main__":
    import time; t=time.time(); a=sys.argv[1:]
    if a[0]=="bau": bau()
    if a[0]=="ebenen": ebenen()
    if a[0]=="bild":
        S=welt()+rand()
        for n in a[1:]: bild(S,*VIEWS[n][:2],1200,675,VIEWS[n][2]).save(f"{HERE}/view_edge_{n}.png"); print(n,round(time.time()-t,1),"s",flush=True)
    if a[0]=="teile":
        from PIL import Image; I=[]
        for n in (a[1:] or list(ALL)):
            T=lies(f"{OUT}/SM_{n}.obj"); V=[v for x in T for v in x[:3]] if n!="EdgeWater" else [(19000,-14500,0),(24000,-7000,2500)]; lo=[min(v[i] for v in V) for i in range(3)]; hi=[max(v[i] for v in V) for i in range(3)]; c=[(p+q)/2 for p,q in zip(lo,hi)]; R=math.dist(lo,hi)*(.95 if n!="EdgeWater" else 1.1)
            y,p=math.radians(dict(EdgeCityA=-65,EdgeCityB=-70,EdgeShip=50,EdgeVerge=125,EdgeCrane=60,EdgeWater=200,EdgeBridge=60).get(n,28)),math.radians(16); I.append(bild([(T,0,0,0,0,(1,1,1),hexrgb("3FA9FF"))],(c[0]+R*math.cos(y)*math.cos(p),c[1]+R*math.sin(y)*math.cos(p),c[2]+R*math.sin(p)),c,640,440,52))
        q=Image.new("RGB",(640*3,440*((len(I)+2)//3)),(255,255,255)); [q.paste(b,(i%3*640,i//3*440)) for i,b in enumerate(I)]; q.save(HERE+"/view_edge_teile.png")
    print(round(time.time()-t,1),"s")
