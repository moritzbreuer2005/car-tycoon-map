# Alle Bauteile der Welt. Platz-Koordinaten: x = weg von der Mitte (0..7600), y = rechts (-3000..3000), z = 0 Boden.
# Look: sonnige Rennstrecke am Hafen (Kran, Container, Palmen, Wimpel). Ebenen am Boden: Platten -2, Asphalt 0, Farbe 2, nie naeher als 2 cm.
from geo import *
import json
from cars import word
GAR=[450+460*i for i in range(6)]; GY=2300
BTN=dict(Truck=(500,-1350),Luck=(900,-1350),Pull=(1300,-1350),Buy=(1700,-1350),Auto=(2100,-1350),Rebirth=(2650,-1350),Album=(330,-900),Gift=(330,1250),Track=(3050,1350),Seats=(3050,-1500))
BCOL=dict(Truck="orange",Luck="lime",Pull="red",Buy="green",Auto="pink",Rebirth="purple",Album="blue",Gift="Lgold",Track="red",Seats="blue")
GCOL=["red","orange","yellow","green","sky","purple"]
BAY=[(g+185,2130) for g in GAR]
CASH=(3200,-600); DROP=(3200,350); OFFER=(1500,-1980)
TC=(5350,0); HS,RAD,TW=900,1450,800
FL=["red","yellow","sky","white","orange","green"]
# Parkplatz im Innenfeld: 12 Plaetze, Reihe A (Nase nach +x) mit Einfahrt und Knopfbucht, Reihe B gegenueber. Rastermass 345, Autos bis 480 x 210
LOT=(5350,-35,1760,2570,160); PITCH=345; GATE=310; PZ=6
STALLS=[[4860,-1082.5+PITCH*i,PZ,0] for i in range(3)]+[[4860,667.5+PITCH*i,PZ,0] for i in range(2)]+[[5840,-1070+PITCH*i,PZ,180] for i in range(7)]
BEST=(3080,880); BESTSIGN=(3355,880,265,180,190); PARKBTN=(4960,5); PARKSIGN=(4705,5,215,0,170); PARKING=(4500,310,410,180,190)
def oval(r,n=14):
    # Mittellinie im Uhrzeigersinn, Halbkreise an beiden Enden (Richtung y)
    p=[]
    for k in range(n+1):
        a=math.pi*k/n; p.append((TC[0]+r*math.cos(a),TC[1]+HS+r*math.sin(a)))
    for k in range(n+1):
        a=math.pi+math.pi*k/n; p.append((TC[0]+r*math.cos(a),TC[1]-HS+r*math.sin(a)))
    return p
def ring(m,r0,r1,z,cols,n=14,step=1,sub_=1):
    A,B=oval(r0,n),oval(r1,n); N=len(A); i=0
    for k in range(N):
        a,b,c,d=A[k],A[(k+1)%N],B[(k+1)%N],B[k]
        L=math.hypot(c[0]-d[0],c[1]-d[1]); q=max(1,round(L/step)) if step>1 else 1
        for t in range(q):
            f=lambda p,s,u:(p[0]+(s[0]-p[0])*u,p[1]+(s[1]-p[1])*u,z)
            m.face([f(a,b,t/q),f(a,b,(t+1)/q),f(d,c,(t+1)/q),f(d,c,t/q)],cols[i%len(cols)],(0,0,1)); i+=1
def kerb(m,x0,y0,x1,y1,w=30,h=4,step=190):
    L=math.hypot(x1-x0,y1-y0); n=max(1,round(L/step)); yaw=math.degrees(math.atan2(y1-y0,x1-x0))
    for i in range(n):
        t=(i+.5)/n; m.box(x0+(x1-x0)*t,y0+(y1-y0)*t,-2,L/n,w,h+2,"red" if i%2 else "white",yaw,bottom=False)
def checker(m,x0,y0,x1,y1,z,s,a,b,skip=None):
    nx,ny=max(1,round((x1-x0)/s)),max(1,round((y1-y0)/s)); dx,dy=(x1-x0)/nx,(y1-y0)/ny
    for i in range(nx):
        for j in range(ny): skip and all(skip(x0+(i+u)*dx,y0+(j+v)*dy) for u in(0,.5,1) for v in(0,.5,1)) or m.rect(x0+i*dx,y0+j*dy,x0+(i+1)*dx,y0+(j+1)*dy,z,a if (i+j)%2 else b)
def P3(o,u,v,a,b): return tuple(o[k]+u[k]*a+v[k]*b for k in range(3))
def chev(m,o,u,v,w,h,c):
    # Pfeilwinkel um den Punkt o, zeigt in Richtung u; sichtbar von der Seite u x v oder v x u (n)
    n=cross(u,v); return lambda s=1:m.face([P3(o,u,v,a*w,b*h) for a,b in((-.5,-.5),(0,-.5),(.5,0),(0,.5),(-.5,.5),(0,0))],c,tuple(x*s for x in n))
def fchev(m,x,y,z,yaw,w,h,c):
    r=math.radians(yaw); chev(m,(x,y,z),(math.cos(r),math.sin(r),0),(-math.sin(r),math.cos(r),0),w,h,c)(1)
def wcheck(m,o,u,nx,nz,s,sz=None,a="white",b="black",flip=1):
    # Karomuster an einer Wand: o = linke untere Ecke, u = waagerechte Richtung, flip = Seite
    sz=sz or s; v=(0,0,1); n=tuple(x*flip for x in cross(u,v))
    for i in range(nx):
        for j in range(nz): m.face([P3(o,u,v,(i+p)*s,(j+q)*sz) for p,q in((0,0),(1,0),(1,1),(0,1))],a if (i+j)%2 else b,n)
def slab(m,x,y,z,w,h,yaw,t,c,r=22,d=0,back=None):
    # stehende Platte mit runden Ecken, Mitte unten x,y,z; Vorderseite d vor der Ebene, Dicke t nach hinten
    a=math.radians(yaw); f=(math.cos(a),math.sin(a)); u=(-f[1],f[0]); P=[(q,k+h/2) for q,k in rr(w,h,r,2)]; T=lambda q,e:(x+u[0]*q[0]+f[0]*e,y+u[1]*q[0]+f[1]*e,z+q[1])
    e=min(4,t*.3) if t>6 else t; I=[(q*(1-2*e/w),h/2+(k-h/2)*(1-2*e/h)) for q,k in P]
    m.face([T(q,d) for q in I],c,(*f,0)); 
    for i in range(len(P)):
        j=(i+1)%len(P); o=(u[0]*(P[i][0]+P[j][0]),u[1]*(P[i][0]+P[j][0]),P[i][1]+P[j][1]-h); m.quad(T(P[i],d-e),T(P[j],d-e),T(I[j],d),T(I[i],d),c,(o[0]+f[0]*50,o[1]+f[1]*50,o[2])); t>6 and m.quad(T(P[i],d-t),T(P[j],d-t),T(P[j],d-e),T(P[i],d-e),c,o)
    if back is not False: m.face([T(q,d-t) for q in P],back or c,(-f[0],-f[1],0))
def panel(m,x,y,z,w,h,yaw,c="navy",rim="white",legs=True,t=16):
    # Schildflaeche mit runden Ecken, Vorderseite zeigt in Richtung yaw. Rahmen in der Farbe des Knopfes, damit man die Schilder auseinanderhaelt
    r=math.radians(yaw); f=(math.cos(r),math.sin(r))
    slab(m,x,y,z-16,w+32,h+32,yaw,t+6,rim,34,2,"concrete"); slab(m,x,y,z,w,h,yaw,6,c,22,6,back=False)
    if legs:
        for s in(-1,1): X,Y=x-f[0]*(t+4)-f[1]*s*w*.36,y-f[1]*(t+4)+f[0]*s*w*.36; m.lathe(X,Y,0,[(24,0),(11,9),(10,z+h*.6)],rim,8,top=False)
def zrings(m,x,y,z,P,yaw=0,base=-2):
    # Bodenzeichen aus ineinanderliegenden Umrissen gleicher Punktzahl: P = [(Punkte, Farbe des Rings nach innen)], letzter = Fuellung (Farbe None = offen)
    m.rim(P[0][0],base,z,P[0][1],x,y,yaw)
    for (a,c),(b,_) in zip(P,P[1:]): m.flat(a,z,c,x,y,yaw,b)
    if P[-1][1]: m.flat(P[-1][0],z,P[-1][1],x,y,yaw)
circ=lambda r,n=28:[(r*math.cos(2*math.pi*(i+.5)/n),r*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)]
def pedestal(m,x,y,c,r=110):
    # heller, niedriger Sockel (58 cm): Bodenring in der Farbe, weisse Trommel, gewoelbter Knopf. Das Knopf-Geraet bleibt auf z 100
    n=20; zrings(m,x,y,6,[(circ(r,n),c),(circ(r-25,n),"white")])
    m.lathe(x,y,6,[(48,0,"white"),(38,30,"white"),(44,34,c),(41,43,c),(22,51,c)],"white",13)
def palm(m,x,y,z=0,h=420,k=1,seed=0,n=7,nuts=False,lite=False):
    # gebogener Stamm mit Ringen, Blaetter gewoelbt und haengend, mit Mittelrippe
    b=math.radians(seed*77); dx,dy=math.cos(b),math.sin(b); N=3 if lite else 5; L=[]
    for i in range(N+1):
        q=i/N; r=(18-8*q**.7)*k*(1.35 if i==0 else 1); cx,cy=x+dx*q*q*h*.14,y+dy*q*q*h*.14; L.append([(cx+r*math.cos(a),cy+r*math.sin(a),z+q*h) for a in(2*math.pi*e/8 for e in range(8))])
    m.rings(L,"wood",cols=["brown","wood","brown","wood","brown"][:N],top="wood"); X,Y,Z=x+dx*h*.14,y+dy*h*.14,z+h
    for i in range(n):
        a=2*math.pi*i/n+seed; c,s=math.cos(a),math.sin(a); R=(168+26*(i%2))*k; up=(46 if i%2 else 22)*k; q=lambda d,e,f:(X+c*d-s*e,Y+s*d+c*e,Z+f)
        S=[(0,6,0),(.3,32,.85),(.62,37,.75),(.86,24,-.1),(1,0,-1.0)]; S=[S[0],(.42,34,.95),(.78,28,.2),S[4]] if lite else S; C=[]
        for t,w,f in S: zz=up*f-(38*k*t*t if t>.5 else 0)+4*k; e=min(9,w*.3)*k; C.append((q(R*t,-w*k,zz-e),q(R*t,0,zz),q(R*t,w*k,zz-e)))
        for A,B in zip(C,C[1:]):
            for u,v in((0,1),(1,2)): m.quad(A[u],B[u],B[v],A[v],"palm2" if u else "palm",(0,0,1)); m.quad(A[u],B[u],B[v],A[v],"moss",(0,0,-1))
    if nuts:
        for i in range(3): a=2.1*i+seed; m.lathe(X+17*k*math.cos(a),Y+17*k*math.sin(a),Z-20*k,[(5*k,0),(10*k,7*k),(5*k,17*k)],"brown",6,bot=True)
def feather(m,x,y,yaw,c,h=480,z=0,w=105):
    # Segelfahne mit geschwungenem Rand, von beiden Seiten farbig, unten weisser Streifen
    r=math.radians(yaw); u=(math.cos(r),math.sin(r),0); v=(0,0,1); o=(x,y,z); m.lathe(x,y,z,[(6,0),(4,h*1.01)],"steel",6)
    E=[(w*.93,.32),(w,.45),(w*.98,.6),(w*.9,.75),(w*.72,.88),(w*.42,.97),(5,1)]; c2="white" if c!="white" else "red"
    m.two([P3(o,u,v,a,h*b) for a,b in [(5,.36)]+[(w*.98,.42)]+E[1:]],c); m.two([P3(o,u,v,a,b) for a,b in((5,h*.26),(w*.93,h*.32),(w*.98,h*.42),(5,h*.36))],c2)
def bunting(m,a,b,sag=90,step=120,cols=FL,s=54):
    # Wimpelkette; Schnur als duenne Balken, Wimpel beidseitig
    L=math.dist(a[:2],b[:2]); n=max(2,round(L/step)); H=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-sag*4*t*(1-t)); u=unit((b[0]-a[0],b[1]-a[1],0)); q=max(2,n//5)
    for i in range(q): m.beam(H(i/q),H((i+1)/q),4,4,"white")
    for i in range(n):
        t=(i+.5)/n; j=min(q-1,int(t*q)); p,r=H(j/q),H((j+1)/q); f=t*q-j; c=tuple(p[k]+(r[k]-p[k])*f for k in range(3))
        m.two([(c[0]-u[0]*s/2,c[1]-u[1]*s/2,c[2]-1),(c[0]+u[0]*s/2,c[1]+u[1]*s/2,c[2]-1),(c[0],c[1],c[2]-s*1.3)],cols[i%len(cols)])
def wave(m,x,y,z,L,h,s,c,yaw=0,n=8,d=6,slot="Pal",ax=0):
    # Trapezblech: Wand der Laenge L entlang der Achse, s = Seite nach aussen
    r=math.radians(yaw); C,S=math.cos(r),math.sin(r); T=lambda a,b,q:(x+a*C-b*S,y+a*S+b*C,z+q); p=L/n; X=[]
    for i in range(n): a=-L/2+i*p; X+=[(a+p*.2,0),(a+p*.29,d),(a+p*.71,d),(a+p*.8,0)]
    X=[(-L/2,0)]+X+[(L/2,0)]
    for (a,e),(b,f) in zip(X,X[1:]): m.quad(T(a,s*e,0),T(b,s*f,0),T(b,s*f,h),T(a,s*e,h),c,(-(f-e)*C*1.0-s*S*(b-a),-(f-e)*S+s*C*(b-a),0),slot)
def crate(m,x,y,z,yaw,c):
    # Deko-Container 440 x 230 x 230 mit Wellblech
    r=math.radians(yaw); R=lambda a,b:(x+a*math.cos(r)-b*math.sin(r),y+a*math.sin(r)+b*math.cos(r)); m.frus(x,y,z+4,410,210,410,210,222,c,yaw)
    for s in(-1,1):
        wave(m,*R(0,s*106),z+16,404,198,s,c,yaw,5,6)
        for e in(-1,1): m.box(*R(e*209,s*104),z,22,22,230,"ink",yaw)
        for q in(2,212): m.box(*R(0,s*107),z+q,398,14,16,"ink",yaw,bottom=False)
    for e in(-1,1): wave(m,*R(e*206,0),z+16,188,198,-e,c,yaw+90,3,8); m.box(*R(e*211,0),z+212,14,188,16,"ink",yaw,bottom=False)
def tyres(m,x,y,n=3,r=44,cols=("rubber","white","rubber","red")):
    # runde Reifen, der oberste offen
    for k in range(n): c=cols[k%len(cols)]; m.lathe(x,y,k*30,[(r-8,0),(r,15),(r-8,30)]+([(r*.55,30)] if k==n-1 else []),c,11,top="ink" if k==n-1 else False)
def fence(m,x0,y0,x1,y1,sides=(1,),flip=1,step=630):
    # Bande: helle Felder mit runder roter Kante und Pfeilen, damit sich die blauen Schilder abheben
    L=math.hypot(x1-x0,y1-y0); n=max(1,round(L/step)); u=((x1-x0)/L,(y1-y0)/L,0); nn=cross(u,(0,0,1)); yaw=math.degrees(math.atan2(u[1],u[0])); C=["red","orange"]
    T=lambda a,b,z:(x0+u[0]*a+nn[0]*b,y0+u[1]*a+nn[1]*b,z); pr=[(11,72),(15,77),(15,87),(8,94),(-8,94),(-15,87),(-15,77),(-11,72)]
    for i in range(n):
        a,b=L*i/n,L*(i+1)/n; cc="white" if i%2 else "concrete"
        for s in(-1,1): m.quad(T(a,s*11,14),T(b,s*11,14),T(b,s*11,72),T(a,s*11,72),cc,(s*nn[0],s*nn[1],0))
        for s in sides:
            for k in(-1,1): chev(m,T(L*(i+.5)/n+k*L/n*.25,s*13,43),tuple(x*flip for x in u),(0,0,1),62,42,C[(i+(k>0))%2])(s*flip)
    m.rings([[T(a,b,z) for b,z in pr] for a in(0,L)],"red",top="red",bot="red"); m.rings([[T(a,b,z) for b,z in((13,-2),(13,14),(-13,14),(-13,-2))] for a in(0,L)],"red",top="red",bot="red")
    for a in(0,L): m.quad(T(a,-11,14),T(a,11,14),T(a,11,72),T(a,-11,72),"red",tuple((1 if a else -1)*q for q in u))
def floodlight(m,x,y,dx):
    m.lathe(x,y,0,[(44,0),(40,20),(18,40),(12,850)],"steel",10); m.rbox(x+dx*18,y,870,44,300,130,"dark",9)
    for j in range(3):
        for k in range(2): m.cyl(x+dx*36 if dx>0 else x-44,y-96+j*96,907+k*56,24,8,"Lwhite","x",8,base=dx<0)
# Zeichen auf dem Boden: o = Mitte, u = rechts, v = oben aus Sicht des Spielers
def sign_axes(d): return {"x":((0,1,0),(1,0,0)),"-x":((0,-1,0),(-1,0,0)),"y":((-1,0,0),(0,1,0)),"-y":((1,0,0),(0,-1,0))}[d]
def icon(m,pts,o,d,c,k=1):
    u,v=sign_axes(d); m.face([P3(o,u,v,a*k,b*k) for a,b in pts],c,(0,0,1))
def digits(m,t,o,d,h,c,w=None): u,v=sign_axes(d); m.text(t,o,u,v,h,c,w,(0,0,1))
def note(m,o,d,k=1):
    # Geldschein mit $
    x,y,z=o; W=lambda w,h,r:rr(w*k,h*k,r*k,3); icon(m,W(270,150,16),o,d,"white"); o1=(x,y,z+2); icon(m,W(248,128,10),o1,d,"green"); o2=(x,y,z+4); u,v=sign_axes(d)
    icon(m,[(48*k*math.cos(2*math.pi*i/20),48*k*math.sin(2*math.pi*i/20)) for i in range(20)],o2,d,"white"); digits(m,"$",(x,y,z+6),d,62*k,"dgreen",13*k)
    for sx in(-1,1): icon(m,[(sx*98*k+a,b) for a,b in W(26,26,8)],o2,d,"mint")
def carsign(m,o,d,c,bg,k=1):
    # Auto von der Seite
    x,y,z=o; icon(m,[(-150,0),(-146,42),(-120,52),(-78,58),(-42,98),(-20,106),(48,106),(66,98),(98,60),(140,48),(152,32),(152,0)],o,d,c,k)
    icon(m,[(-60,58),(-32,90),(4,92),(4,58)],(x,y,z+2),d,bg,k); icon(m,[(16,58),(16,92),(48,92),(80,58)],(x,y,z+2),d,bg,k)
    for q in(-88,92): icon(m,[(q+34*math.cos(2*math.pi*i/16),34*math.sin(2*math.pi*i/16)) for i in range(16)],(x,y,z+2),d,bg,k); icon(m,[(q+22*math.cos(2*math.pi*i/14),22*math.sin(2*math.pi*i/14)) for i in range(14)],(x,y,z+4),d,c,k)
def arrow(m,o,d,w,h,c):
    icon(m,[(-w*.2,-h/2),(w*.2,-h/2),(w*.2,0),(w/2,0),(0,h/2),(-w/2,0),(-w*.2,0)],o,d,c)
def hazard(m,x,y,z,w,h,r,b,base=-2,p=84):
    # Gelber Rahmen, darauf schraege Warnstreifen auf den geraden Seiten
    zrings(m,x,y,z,[(rr(w,h,r),"yellow"),(rr(w-2*b,h-2*b,max(4,r-b)),None)],0,base)
    for L,W,ax in((w-2*r-b,h,0),(h-2*r-b,w,1)):
        n=max(1,round(L/p)); d=L/n
        for s in(-1,1):
            for k in range(n):
                a=-L/2+(k+.25)*d; o,i=s*W/2,s*(W/2-b); q=[(a,o),(a+d*.5,o),(a+d*.5+b*.5,i),(a+b*.5,i)]
                m.quad(*[(x+(u if ax==0 else v),y+(v if ax==0 else u),z+2) for u,v in q],"ink",(0,0,1))
def floor():
    m=M(); m.skirt(0,-3000,7600,3000,-60,-2,"dark")
    cov=lambda x,y:math.hypot(x-TC[0],max(0,abs(y)-HS))<1850 or 0<=x<=3000 and -500<=y<=900 or 225<=x<=2985 and 900<=y<=2950
    checker(m,0,-3000,7600,3000,-2,400,"quay","quay2",cov)  # unter Asphalt und Rasen keine Platten
    # Fahrgasse, Vorplatz der Garagen, Garagenboden
    checker(m,0,-500,3000,900,0,400,"asphalt","asphalt2"); checker(m,225,900,2985,GY,0,400,"asphalt","asphalt2")
    kerb(m,0,-500,2930,-500); kerb(m,2985,1040,2985,2290); kerb(m,225,900,225,2290)
    for i in range(3): fchev(m,900+i*620,200,2,0,150,220,"white")
    for i,g in enumerate(GAR):
        # Garagenzone: runder Rahmen in der Farbe des Tors, grosse Nummer, Pfeile zum Tor
        c=GCOL[i]; m.rect(g-228,GY,g+228,2950,0,"concrete"); m.frame(g-196,2320,g+196,2900,20,2,c)
        zrings(m,g,1992,3,[(rr(428,576,56,3),"white"),(rr(408,556,46,3),c),(rr(344,492,26,3),None)],0,0)
        digits(m,str(i+1),(g-40,1845,2),"y",150,"white",32)
        for k in range(2): m.face([(g-40+a,1985+k*95+b,2) for a,b in((-85,-55),(0,5),(85,-55),(85,-10),(0,50),(-85,-10))],c if k else "white",(0,0,1))
    # Gehweg zwischen Gasse und Knopfreihe
    zrings(m,1790,-745,2,[(rr(2300,420,60),"white"),(rr(2276,396,50),"pave")])
    for k in range(9): m.rect(870+k*230-4,-930,870+k*230+4,-560,4,"pave2")
    # Hebel: rote Zone mit Pfeilen zum Hebel, alle Zonen mit dunklem Rand gegen den hellen Boden
    x,y=BTN["Pull"]; zrings(m,x,y+45,4,[(rr(330,440,60),"ink"),(rr(316,426,54),"red"),(rr(256,366,30),"white"),(rr(240,350,24),"red")])
    for k in range(2): m.face([(x+a,y+232-k*52-b,6) for a,b in((-78,-24),(0,20),(78,-24),(78,6),(0,50),(-78,6))],"white",(0,0,1))
    # Ausgabe unter dem Kran
    x0,y0,x1,y1=1140,-2310,1860,-1660; x,y=(x0+x1)/2,(y0+y1)/2; hazard(m,x,y,2,x1-x0,y1-y0,70,42); m.flat(rr(x1-x0-84,y1-y0-84,28),2,"asphalt",x,y)
    X,Y=OFFER; u,v=sign_axes("-y")
    for sx in(-1,1):
        for sy in(-1,1): m.stroke([(sx*265,sy*85),(sx*265,sy*150),(sx*200,sy*150)],16,(X,Y,4),u,v,"white",1,(0,0,1))
    m.stroke([(-95,-60),(95,-60),(95,60),(-95,60),(-95,-60)],14,(X,Y,4),u,v,"yellow",1,(0,0,1)); [m.stroke([(q,-34),(q,34)],12,(X,Y,4),u,v,"yellow",1,(0,0,1)) for q in(-48,0,48)]
    # Knopf BEST CARS: rote Zone, Doppelpfeil zur Strecke
    x,y=BEST; zrings(m,x,y,4,[(circ(160,28),"ink"),(circ(152,28),"red"),(circ(122,28),"white"),(circ(114,28),"red")])
    # Strecke
    ring(m,RAD-TW/2,RAD+TW/2,0,["asphalt","asphalt2"],step=400)
    ring(m,RAD-TW/2-50,RAD-TW/2,1,["red","white"],step=150); ring(m,RAD+TW/2,RAD+TW/2+50,1,["white","red"],step=150)
    A,B=oval(RAD-6),oval(RAD+6)
    for k in range(len(A)):
        a,b,c,d=A[k],A[(k+1)%len(A)],B[(k+1)%len(A)],B[k]; q=max(1,round(math.dist(a,b)/320))
        for t in range(q):
            e=a[1]+(b[1]-a[1])*(t+.25)/q
            if abs((a[1]+b[1])/2)<HS and -170<e<570 and a[0]<TC[0]: continue
            f=lambda p,s,u:(p[0]+(s[0]-p[0])*u,p[1]+(s[1]-p[1])*u,2); m.face([f(a,b,t/q),f(a,b,(t+.5)/q),f(d,c,(t+.5)/q),f(d,c,t/q)],"white",(0,0,1))
    # Rasen mit Streifen, genau bis an die Randsteine
    E=oval(RAD-TW/2-50); right=sorted((y,x) for x,y in E if x>=TC[0]-1e-6)
    def hw(y):
        for (a,p),(b,q) in zip(right,right[1:]):
            if a-1e-6<=y<=b+1e-6: return (p+(q-p)*(y-a)/(b-a) if b>a else p)-TC[0]
        return 0
    top=right[-1][0]; ys=sorted({round(a,4) for a,_ in right}|{k*317-1900 for k in range(1,12)})
    for a,b in zip(ys,ys[1:]):
        if b-a<.01: continue
        p,q=hw(a),hw(b); m.face([(TC[0]-p,a,0),(TC[0]+p,a,0),(TC[0]+q,b,0),(TC[0]-q,b,0)],"grass" if int(((a+b)/2+1900)//317)%2 else "grass2",(0,0,1))
    checker(m,TC[0]-RAD-TW/2,-90,TC[0]-RAD+TW/2,90,2,60,"white","black")
    # Zebrastreifen von der Ablage zum Parkplatz
    for k in range(8): m.rect(3515+k*100,GATE-180,3565+k*100,GATE+180,2,"white")
    # Ablage: gruene Zone mit Auto und Pfeilen zur Strecke. Geldplatte: gruene Scheibe mit Geldschein
    x,y=DROP; zrings(m,x,y,4,[(rr(660,660,95),"ink"),(rr(642,642,87),"white"),(rr(614,614,75),"Lgreen"),(rr(500,500,34),"dgreen")]); carsign(m,(x-125,y,6),"x","white","dgreen",1.25)
    for k in range(2): m.face([(x+85+k*72+a,y+b,6) for a,b in((-28,-120),(32,0),(-28,120),(18,120),(78,0),(18,-120))],"white",(0,0,1))
    x,y=CASH; zrings(m,x,y,4,[(circ(270,28),"ink"),(circ(260,28),"white"),(circ(244,28),"Lgreen"),(circ(190,28),"dgreen")]); note(m,(x-10,y,6),"x",1.08)
    # Fundament der Tribuenen
    m.rect(7262,-2650,7596,2650,0,"concrete")
    for k in range(9): m.rect(7262,-2640+k*660-6,7596,-2640+k*660+6,2,"yellow") if k<8 else m.rect(7262,2634,7596,2646,2,"yellow")
    return m
def digits_wall(m,t,o,h): m.text(t,o,(-1,0,0),(0,0,1),h,"white",h*.2,(0,-1,0))
def garages(m):
    for i,g in enumerate(GAR):
        c=GCOL[i]
        for s in(-1,1): m.box(g+s*215,2620,0,26,640,340,"white"); m.rbox(g+s*215,2290,0,30,30,338,c,8,bottom=False); m.box(g+s*215,2272,0,34,26,64,"ink",bottom=False); m.box(g+s*201,2620,150,6,600,44,c)
        m.box(g,2935,0,404,20,340,"steel"); m.box(g,2922,70,360,10,200,c); digits_wall(m,str(i+1),(g,2916,170),130)
        m.box(g,2620,340,460,660,24,"dark"); m.rbox(g,2282,336,454,44,156,c,14); m.rbox(g,2258,350,430,14,130,"white",9)
        m.box(g,2256,492,438,14,14,"white"); [m.face([(g-219+k*73+a,2246.8,492+b) for a,b in((0,0),(36.5,0),(36.5,14),(0,14))],"black",(0,-1,0)) for k in range(6)]
        m.box(g,2340,328,300,30,10,"Lwhite")
        # Saegezahndach mit runder Kante: Glas links, Dachflaeche in der Farbe der Garage
        F=[(g-226,366),(g-226,618),(g-218,636),(g-200,642),(g-150,640),(g+212,506),(g+223,496),(g+226,482),(g+226,366)]; n=len(F); a=[(x,2306,z) for x,z in F]; b=[(x,2946,z) for x,z in F]
        m.face(a,c,(0,-1,0)); m.face(b,"white",(0,1,0))
        for k in range(n):
            j=(k+1)%n; dx,dz=F[j][0]-F[k][0],F[j][1]-F[k][1]; m.quad(a[k],a[j],b[j],b[k],"glass" if k==0 else "white" if k in(1,2,3) else "dark" if k==n-1 else c,(-dz,0,dx))
        m.beam((g-160,2300,648),(g+222,2300,508),14,16,"white")
        pedestal(m,*BAY[i],c)
    # Aussenwaende
    for x,s in((GAR[0]-228,-1),(GAR[-1]+228,1)):
        m.box(x+s*3,2620,96,6,640,60,"red")
        for k in range(3): chev(m,(x+s*2.5,2440+k*180,240),(0,-1,0),(0,0,1),120,110,"orange")(1 if s<0 else -1)
def truck(m):
    m.rbox(1400,-2680,96,1900,300,300,"white",16); wave(m,1400,-2531,130,1860,240,1,"white",0,26,7)
    m.box(1400,-2527,100,1880,12,40,"red"); m.box(1400,-2527,352,1880,12,34,"red")
    m.rbox(1500,-2526,96,580,22,300,"yellow",10); m.box(1500,-2516,104,532,12,270,"black")
    # Laderampe
    m.hull([[(1240,-2524,96),(1760,-2524,96),(1760,-2335,8),(1240,-2335,8)],[(1240,-2524,60),(1760,-2524,60),(1760,-2335,0),(1240,-2335,0)]]+[[(1240,-2524,60),(1240,-2524,96),(1240,-2335,8),(1240,-2335,0)],[(1760,-2524,60),(1760,-2524,96),(1760,-2335,8),(1760,-2335,0)],[(1240,-2335,0),(1760,-2335,0),(1760,-2335,8),(1240,-2335,8)],[(1240,-2524,60),(1760,-2524,60),(1760,-2524,96),(1240,-2524,96)]],"steel")
    for s in(-1,1): m.beam((1500+s*268,-2524,100),(1500+s*268,-2335,14),20,24,"yellow")
    m.box(1400,-2680,72,1960,260,24,"dark")
    # Fahrerhaus, rund
    q=lambda x0,x1,y,z,b:[(px,-2680+py,z) for px,py in((x1,-y+b),(x1,y-b),(x1-b,y),(x0+4,y),(x0,y-4),(x0,-y+4),(x0+4,-y),(x1-b,-y))]
    m.rings([q(2470,2776,140,60,26),q(2460,2784,146,74,30),q(2460,2784,146,196,34),q(2462,2768,142,216,34),q(2464,2716,134,322,34),q(2468,2706,130,352,34),q(2480,2676,112,372,30)],"red",top="red",bot="dark")
    m.rings([q(2500,2776,137,226,34),q(2502,2732,130,316,34)],"glass"); [m.box(2560,-2680+s*133,212,16,12,120,"red") for s in(-1,1)]
    m.rbox(2782,-2680,78,16,220,60,"black",6); m.rbox(2784,-2680,54,26,296,22,"white",8); m.frus(2520,-2680,362,110,230,50,200,48,"red",dx=-20)
    for s in(-1,1): m.rbox(2782,-2680+s*118,146,14,40,28,"Lwhite",6); m.lathe(2442,-2680+s*160,60,[(12,0),(12,390),(9,400)],"steel",10)
    for x in(600,730,1980,2110,2480,2720):
        y=-2527 if x<2400 else -2532; m.lathe(x,y-30,50,[(50,0),(50,25),(43,30),(28,30)],"rubber",16,"y",top="steel"); m.lathe(x,y-4,50,[(12,3),(8,7)],"white",6,"y")
def crane(m):
    # Portalkran ueber der Ausgabe
    X=(1110,1890); Y=(-1760,-2912); c="yellow"
    for x in X:
        for y in Y: m.box(x,y,0,66,66,50,"ink",bottom=False); m.rbox(x,y,50,42,42,810,c,9,bottom=False); [m.box(x,y,130+k*160,46,46,60,"ink",bottom=False) for k in range(2)]
        m.rbox(x,(Y[0]+Y[1])/2,860,52,1300,70,c,10); m.beam((x,Y[0]-22,560),(x,Y[0]-330,856),24,24,c); m.beam((x,Y[1]+22,560),(x,Y[1]+330,856),24,24,c)
        m.box(x,(Y[0]+Y[1])/2,932,20,1300,14,"steel")
    for y in Y: m.box(1500,y,790,738,34,50,c)
    for k in range(8): m.box(1500-315+k*90,Y[0]+19,792,45,8,46,"ink")
    for y in(-2060,-1900): m.box(1500,y,948,900,44,60,"red")
    for e in(-1,1): m.box(1500+e*440,-1980,952,20,116,52,"red")
    m.rbox(1500,-1980,1010,190,230,70,"blue",16); m.rbox(1500,-1980,1080,120,120,40,"white",14); m.lathe(1500,-1980,1120,[(16,0),(16,16),(9,26)],"Lred",10)
    for sx in(-1,1):
        for sy in(-1,1): m.box(1500+sx*70,-1980+sy*40,800,5,5,212,"ink")
    m.rbox(1500,-1980,764,440,70,36,c,8); [m.box(1500+sx*205,-1980,750,28,210,26,"ink") for sx in(-1,1)]
    m.rbox(1780,-1980,760,122,132,20,"white",12); m.rbox(1780,-1980,778,110,120,134,"glass",16); m.rbox(1780,-1980,910,126,136,38,"white",18)
    feather(m,1110,-1760,0,"red",300,946,90); feather(m,1890,-1760,0,"red",300,946,90)
def tower(m,x=3350,y=2620):
    # Rennleitung, rund
    m.lathe(x,y,-2,[(196,0,"concrete"),(196,48,"concrete"),(182,62,"concrete")],"concrete",20)
    m.lathe(x,y,60,[(150,0),(146,80,"white"),(142,130,"white"),(139,230,"red"),(134,360,"white"),(131,440,"red"),(127,560,"white"),(150,572,"blue"),(222,606,"blue"),(236,614,"yellow"),(236,632,"yellow"),(200,634,"yellow"),(224,764,"glass"),(252,766,"white"),(256,780,"white"),(250,798,"white"),(190,816,"red"),(20,844,"red")],"white",20)
    for k in range(10): a=2*math.pi*(k+.5)/10; m.beam((x+203*math.cos(a),y+203*math.sin(a),692),(x+228*math.cos(a),y+228*math.sin(a),828),12,12,"white")
    m.lathe(x,y,900,[(7,0),(5,250),(13,256),(13,266),(5,274)],"steel",8); m.two([(x-6,y,1140),(x-100,y,1134),(x-190,y,1118),(x-172,y,1064),(x-190,y,1008),(x-100,y,1024),(x-6,y,1030)],"red")
    m.rbox(x-146,y,60,14,100,180,"ink",6)
def pylon(m,x,y,h,r=50,n=6,a="red",b="white",q=15):
    # runde Saeule mit Ringen, goldene Kappe
    k=h/n; m.lathe(x,y,0,[(r*1.24,0),(r*1.2,18),(r*1.0,30)],"ink",q,top=False); m.lathe(x,y,0,[(r*1.0,28)]+[(r*(1-.1*(i+1)/n),k*(i+1),a if i%2==0 else b) for i in range(n)]+[(r*1.12,h+5,"gold"),(r*1.05,h+24,"gold"),(r*.5,h+38,"gold")],a,q)
def cup(m,x,y,z,k=1):
    # Pokal auf rundem Sockel
    S=lambda P:[(p[0]*k,p[1]*k,*p[2:]) for p in P]
    m.lathe(x,y,z,S([(330,0,"white"),(330,22,"white"),(318,32,"white"),(252,32,"concrete"),(246,38,"blue"),(240,66,"blue"),(228,72,"blue"),(162,72,"white"),(156,78,"red"),(150,104,"red"),(140,110,"red"),(88,110,"white")]),"white",22,top=False)
    m.lathe(x,y,z,S([(88,110),(50,150),(31,185),(38,228),(100,282),(130,345),(144,412),(134,414),(104,340)]),"gold",18,top="yellow")
    for q in(-1,1):
        A=[(132,392),(176,398),(200,372),(198,330),(172,296),(118,290)]
        for a,b in zip(A,A[1:]): m.beam((x,y+q*a[0]*k,z+a[1]*k),(x,y+q*b[0]*k,z+b[1]*k),24*k,20*k,"gold")
def bush(m,x,y,r,c="grass2",z=0,sy=1):
    m.lathe(x,y,z,[(r*.88,0),(r,r*.34),(r*.6,r*.8)],c,9)
def build():
    m=M(); garages(m); truck(m); crane(m); tower(m)
    for k,p in BTN.items(): pedestal(m,*p,BCOL[k],78 if k=="Pull" else 110)
    pedestal(m,*BEST,"orange",92)
    m.add(lever(),BTN["Pull"][0],BTN["Pull"][1],54,0)
    # Containerstapel
    for x,y,z,yaw,c in((126,-2720,0,90,"teal"),(126,-2720,232,90,"orange"),(126,-2240,0,90,"yellow"),(3060,-2740,0,90,"rust"),(3060,-2740,232,90,"sky"),(3060,-2740,464,90,"yellow"),(3305,-2740,0,90,"green")): crate(m,x,y,z,yaw,c)
    # Schilder am Laster: jeder Rahmen in der Farbe seines Knopfes
    panel(m,478,-1800,130,436,300,90,"navy","orange"); panel(m,905,-1700,130,296,200,90,"navy","lime"); panel(m,2100,-1700,130,312,200,90,"navy","pink"); panel(m,2650,-1800,130,460,300,90,"navy","purple")
    # Zaehler MYTHIC / LEGENDARY: zwei eigene Tafeln statt einer langen blauen Wand
    for x,c in((1280,"red"),(1720,"gold")): slab(m,x,-1634,2,246,146,90,7,c,18,2); slab(m,x,-1634,12,226,126,90,4,"navy",12,8,back=False)
    m.rbox(1500,-1631,0,150,16,46,"yellow",5); [m.box(1440+k*60,-1622,8,26,3,30,"ink",0) for k in range(3)]
    for s in(-1,1): m.lathe(1500+s*362,-2346,0,[(26,0),(26,10),(15,24),(14,620)],"white",12)
    slab(m,1500,-2322,466,776,216,90,18,"yellow",24,0); slab(m,1500,-2322,482,740,184,90,6,"black",14,6,back=False)
    # Geld, Strecke, Tribuene
    panel(m,3300,1800,130,460,300,180,"navy","red"); panel(m,3300,-1950,130,460,300,180,"navy","sky")
    for s in(-1,1): m.lathe(DROP[0]+338,DROP[1]+s*350,0,[(34,0,"ink"),(32,16,"ink"),(23,26,"ink"),(22,130,"red"),(21,240,"white"),(21,350,"red"),(20,560,"white")],"white",12)
    slab(m,DROP[0]+322,DROP[1],396,772,192,180,30,"Lgreen",26,2); slab(m,DROP[0]+322,DROP[1],412,740,160,180,6,"navy",16,8,back=False)
    m.lathe(CASH[0]+309,CASH[1],0,[(26,0),(26,8),(12,20),(12,250)],"white",12); slab(m,CASH[0]+292,CASH[1],180,420,238,180,14,"Lgreen",24,-6); slab(m,CASH[0]+292,CASH[1],196,388,206,180,4,"green",14,-2,back=False)
    # BEST CARS
    x,y,z,fa,h=BESTSIGN; panel(m,x+9,y,z-h/2-6,h*16/9+12,h+12,fa,"navy","red")
    # Sammlung und Geschenk
    panel(m,150,-1050,130,380,260,45,"navy","blue")
    m.rbox(180,1500,0,170,170,120,"red",12,20); m.rbox(180,1500,120,188,188,30,"red",10,20); m.rbox(180,1500,1,192,36,152,"gold",5,20); m.rbox(180,1500,1,36,192,152,"gold",5,20)
    for s in(-1,1): m.lathe(180+s*30,1500-6,159,[(6,-12),(13,-8),(15,0),(13,8),(6,12)],"gold",12,"y",bot=True)
    m.rbox(180,1500,152,30,30,22,"gold",7,20)
    # Eingang: zwei runde Pylone, dazwischen das Schild
    for y in(-650,1050): pylon(m,53,y,840); feather(m,53,y,90 if y>0 else -90,"yellow",330,876,100)
    m.rbox(40,200,500,50,1618,240,"navy",12)
    for s in(-1,1):
        m.box(40+s*20,200,724,24,1632,18,"white"); [m.face([(40+s*34.2,-616+k*136+a,724+b) for a,b in((0,0),(68,0),(68,18),(0,18))],"black",(s,0,0)) for k in range(12)]
    m.rbox(40,200,740,30,1590,16,"gold",6)
    # Banden, Fahnen, Flutlicht
    fence(m,0,-2985,7600,-2985,(-1,1)); fence(m,0,2985,3000,2985,(1,-1)[:1]); fence(m,3000,2985,7600,2985,(-1,1))
    fence(m,14,-2970,14,-700,(-1,1)); fence(m,14,1100,14,2970,(-1,1),-1)
    for x,y,yaw,c in((50,-1400,0,"red"),(50,-1850,0,"white"),(50,1880,0,"red"),(50,2330,0,"white"),(3900,-2950,0,"yellow"),(4500,-2950,0,"red"),(6300,-2950,0,"sky"),(6900,-2950,0,"white"),(3900,2950,0,"yellow"),(4500,2950,0,"red"),(6300,2950,0,"sky"),(6900,2950,0,"white")): feather(m,x,y,yaw,c)
    floodlight(m,3580,-2560,1); floodlight(m,3680,2560,1)
    # Kurven: durchgehende Leitplanke mit rundem Holm, Pfeiltafeln
    for q in(1,-1):
        A=[]
        for k in range(18):
            a=math.radians(14+k*8); c,s_=math.cos(a),math.sin(a); A.append([(TC[0]+r*c,q*(HS+r*s_),z) for r,z in((1912,20),(1907,30),(1912,42),(1907,54),(1914,64),(1930,64),(1930,16))])
            if k%3==0: m.box(TC[0]+1942*c,q*(HS+1942*s_),0,14,14,58,"dark",math.degrees(a)*q)
        m.rings(A,"white",cols=["red" if k%2 else "white" for k in range(17)],top="red",bot="red")
        for k in range(5):
            a=math.radians(62+14*k); n=(-math.cos(a),-q*math.sin(a),0); u=(-math.sin(a),q*math.cos(a),0); o=(TC[0]+1995*math.cos(a),q*(HS+1995*math.sin(a)),0); yaw=math.degrees(math.atan2(n[1],n[0]))
            for s in(-1,1): m.box(o[0]+u[0]*s*130-n[0]*14,o[1]+u[1]*s*130-n[1]*14,0,12,12,90,"dark",yaw)
            slab(m,o[0],o[1],70,354,134,yaw,12,"yellow",20,6)
            f=(math.sin(a),-q*math.cos(a),0) if q<0 else (-math.sin(a),math.cos(a),0)
            for j in(-1,0,1): p=tuple(o[i]+f[i]*j*110+n[i]*8+(137 if i==2 else 0) for i in range(3)); chev(m,p,f,(0,0,1),90,100,"ink")(1 if dot(cross(f,(0,0,1)),n)>0 else -1)
    for x,y in((3560,-2860),(3560,2880),(7130,-2830),(7130,2830)):
        for dx,dy in((0,0),(95,0)) if x<5000 else((0,0),(-95,0)): tyres(m,x+dx,y+dy)
    # Zielbruecke ueber der Strecke, dort zahlen die Autos
    y=-75
    for x in(3425,4376): m.lathe(x,y,0,[(40,0,"red"),(38,36,"red"),(27,46,"red"),(26,190,"white"),(25,330,"red"),(24,640,"white")],"white",14)
    m.rbox(3900,y,500,911,30,110,"white",8); [wcheck(m,(3450 if s>0 else 3450,y-s*17,505),(1,0,0),18,2,50,50,"white","ink",s) for s in(1,-1)]
    m.rbox(3900,y,610,991,46,20,"red",8)
    for k in range(5): m.lathe(3700+k*100,y,470,[(24,0),(27,30)],"Lyellow",10,top=False,bot=True)
    for x in(3425,4376): feather(m,x,y,0,"red",330,626,90)
    # Wimpel
    top=(3425,-75,830); bunting(m,(3350,2360,700),top,50); bunting(m,top,(1890,-1782,900),70); bunting(m,(1110,-1782,900),(53,-650,850),60)
    # Innenraum: Pokal und Gruen an den Enden, dazwischen liegt der Parkplatz (SM_Parking)
    x=TC[0]; cup(m,x,-1625,-2,.68)
    for i,(dx,y) in enumerate(((-440,-1480),(440,-1500),(-330,1480),(300,1560))): palm(m,x+dx,y,0,430+50*(i%3),1.2,i,7)
    for dx,y,r in((-520,1330,52),(-150,1560,66),(120,1690,58),(560,1340,50),(-560,-1420,50),(560,-1400,56),(-330,-1700,48),(330,-1720,54)): bush(m,x+dx,y,r,"moss" if dx>0 else "grass2")
    return m
def parking():
    # Begehbarer Parkplatz im Innenfeld, Ursprung = Ursprung des Platzes. 12 Plaetze, Gasse 500 cm, Einfahrt am Zebrastreifen
    m=M(); X,Y,W_,H_,R_=LOT; zrings(m,X,Y,4,[(rr(W_,H_,R_,5),"white"),(rr(W_-44,H_-44,R_-22,5),"pave")],0,0)
    x0=TC[0]-1000; m.rect(x0+2,GATE-185,X-W_/2,GATE+185,4,"pave"); m.quad((x0+2,GATE-185,0),(x0+2,GATE+185,0),(x0+2,GATE+185,4),(x0+2,GATE-185,4),"white",(-1,0,0)); [m.quad((x0+2,GATE+s*185,0),(X-W_/2,GATE+s*185,0),(X-W_/2,GATE+s*185,4),(x0+2,GATE+s*185,4),"white",(0,s,0)) for s in(-1,1)]
    # helle Standflaechen, weisse Linien, blaue Nummern
    ys={0:set(),180:set()}
    for i,(x,y,z,yaw) in enumerate(STALLS):
        s=1 if yaw==0 else -1; m.flat(rr(500,248,18,2),6,"concrete",x,y); ys[yaw]|={round(y-PITCH/2,1),round(y+PITCH/2,1)}
        xn=x+s*330; m.flat(rr(92,104,24,3),6,"royal",xn,y); digits(m,str(i+1),(xn,y,8),"-x" if yaw==0 else "x",58,"white",12); m.rbox(x-s*262,y,4,14,150,14,"yellow",4,bottom=False)
    for yaw,x in((0,4860),(180,5840)):
        for y in ys[yaw]: m.rect(x-250,y-6,x+250,y+6,6,"white")
    # P-Zone in der Einfahrt, Pfeile in der Gasse
    zrings(m,4800,GATE,6,[(rr(290,290,46),"white"),(rr(266,266,36),"royal")],0,4); digits(m,"P",(4800,GATE,8),"x",180,"white",38)
    for y,d in((-420,"-y"),(-900,"-y"),(840,"y")): arrow(m,(X,y,6),d,90,170,"white")
    checker(m,X-90,GATE-30,X+90,GATE+30,6,30,"white","ink")
    # Eingangstor mit Schild PARKING
    x,y,z,fa,h=PARKING; w=h*16/9
    for s in(-1,1): m.lathe(x+18,y+s*226,2,[(34,0,"ink"),(34,12,"ink"),(24,24,"ink"),(23,90,"red"),(22,160,"white"),(21,230,"red"),(20,300,"white"),(19,500,"royal"),(24,508,"yellow"),(24,518,"yellow"),(8,530,"yellow")],"white",16)
    slab(m,x+12,y,z-h/2-24,w+48,h+48,fa,20,"yellow",30,0,"royal"); m.text("P",(x+33,y,z),(0,-1,0),(0,0,1),130,"white",28,(1,0,0)); slab(m,x+12,y,z-h/2-8,w+16,h+16,fa,5,"royal",18,6,back=False); m.box(x+18,y,z-4,14,440,14,"steel",bottom=False)
    # vier schmale Lichtbuegel ueber den Reihen
    for y in(-1242,-558,125,822):
        for s in(-1,1): m.lathe(X+s*846,y,4,[(17,0),(17,8),(9,20),(8,440)],"white",10); m.beam((X+s*846,y,440),(X+s*760,y,476),10,12,"white")
        m.rbox(X,y,468,1530,16,16,"white",4)
        for s in(-1,1): m.box(X+s*490,y,462,420,10,6,"Lwhite")
    # Knopf NEXT CARS mit blauer Zone, Schild dahinter
    x,y=PARKBTN; zrings(m,x,y,6,[(circ(128,28),"white"),(circ(119,28),"blue"),(circ(98,28),"white"),(circ(90,28),"royal")],0,4)
    m.lathe(x,y,6,[(50,0),(38,29),(43,34,"sky"),(42,42,"sky"),(24,51,"sky")],"white",14)
    for s in(-1,1): m.face([(x+72,y+s*18+a*s*34,8) for a in(0,)]+[(x+72+b,y+s*(18+a),8) for a,b in((26,16),(44,0),(26,-16))],"white",(0,0,1))
    x,y,z,fa,h=PARKSIGN; panel(m,x-9,y,z-h/2-5,h*16/9+10,h+10,fa,"navy","sky"); m.text("P",(x-38,y,z),(0,1,0),(0,0,1),110,"royal",24,(-1,0,0))
    # kleine Straucher in den Ecken
    return m
def stand():
    # Eine Tribuene, 660 breit, Blick nach -x, Ursprung vorne unten
    import random; r=random.Random(4); m=M(); C=["red","blue","yellow","green","pink","sky","orange","white"]
    m.box(5,0,0,10,656,72,"navy2"); m.box(5,0,72,18,656,10,"white")
    for k in(-1,0,1): chev(m,(-1.5,k*200,38),(0,1,0),(0,0,1),80,48,"yellow" if k else "red")(-1)
    for k in range(3):
        z=60+k*70; m.box(60+k*105,0,0,105,648,z,"steel",top="concrete",bottom=False)
        for j in range(8):
            y=-287+j*82; m.frus(84+k*105,y,z,44,60,44,60,24,"navy2" if (j+k)%3 else "white",bottom=False)
            if r.random()<.8:
                c=r.choice(C); m.frus(84+k*105,y,z+24,36,48,28,38,60,c,bottom=False); m.lathe(84+k*105,y,z+84,[(9,0),(17,13),(9,33)],r.choice(["cream","brown","sand","wood"]),6); q=r.random()
                if q<.3: m.box(84+k*105,y,z+117,34,36,10,r.choice(C))
                elif q<.6:
                    for s in(-1,1): m.box(84+k*105,y+s*27,z+66,12,12,58,c)
    m.box(330,0,0,16,656,470,"navy2"); [m.box(195,s*324.5,0,262,9,150,"navy2") for s in(-1,1)]
    m.hull([[(6,-330,440),(6,330,440),(338,330,500),(338,-330,500)],[(6,-330,456),(6,330,456),(338,330,516),(338,-330,516)],[(6,-330,440),(6,330,440),(6,330,456),(6,-330,456)],[(338,-330,500),(338,330,500),(338,330,516),(338,-330,516)],[(6,-330,440),(338,-330,500),(338,-330,516),(6,-330,456)],[(6,330,440),(338,330,500),(338,330,516),(6,330,456)]],"white")
    for k in range(4): y=-330+k*165+41; m.face([(6,y,458),(6,y+82,458),(338,y+82,518),(338,y,518)],"red",(0,0,1))
    for s in(-1,1): m.box(26,s*312,82,16,16,362,"white")
    return m
def conends(m,mark=True,bars="steel",flat=106,front=216):
    # Tueren mit vier Riegelstangen, Griffen, Scharnieren und Schildern; Vorderseite +x, Masse des Containers
    F=Wa(m,front+4,0,0,0)
    F.b(-3,22,3,206,"ink",3)
    for a in(-76,-26,26,76):
        F.b(a-4,24,a+4,204,bars,9)
        for z in(34,84,142,192): F.b(a-9,z-5,a+9,z+5,"ink",12)
        F.b(a-3,100,a+27 if a<0 else a+3,108,bars,14) if a<0 else F.b(a-27,100,a+3,108,bars,14)
    for sg in(-1,1):
        for z in(40,90,140,186): F.b(sg*93-7,z-8,sg*93+7,z+8,"ink",10)
    if mark:
        F.b(-66,152,-36,178,"white",7); [F.q(-62,157+k*6,-42-k*3,160+k*6,"ink",8.5) for k in range(3)]
        F.b(36,150,66,178,"yellow",7); m.face([F.p(a,z,8.5) for a,z in((40,154),(62,154),(51,174))],"ink",F.n)
def corners(m,L=211,B=106):
    # acht Eckbeschlaege mit Loch
    for ex in(-1,1):
        for ey in(-1,1):
            for z in(0,206):
                x,y=ex*(L-2),ey*(B-2); m.box(x,y,z,28,28,25,"steel",top="steel"); Wa(m,x+ex*14,y,z,0 if ex>0 else 180).q(-6,7,6,18,"black",1.2); Wa(m,x,y+ey*14,z,90*ey).q(-7,7,7,18,"black",1.2)
def container():
    # 440 x 230 x 230, Ursprung unten Mitte. Lack = Seltenheit, Streifen = Serie. Tueren vorn (+x), hinten das grosse Fragezeichen
    m=M(); P="Paint"; T="Trim"; m.frus(0,0,8,424,212,424,212,214,"white",slot=P)
    for s in(-1,1):
        wave(m,0,s*106,22,396,190,s,"white",0,11,8,P); W=Wa(m,0,s*106,0,90*s)
        W.b(-154,78,154,150,"ink",11.5); W.b(-148,84,148,144,"white",14,slot=T); W.text("UNCLE GUS",0,114,38,"white",16,.24,270)
        W.b(96,172,184,198,"white",11); W.text("GUS 13",140,185,15,"ink",13,.22); W.b(-184,168,-140,200,"yellow",11); m.face([W.p(a,z,12.5) for a,z in((-178,172),(-146,172),(-162,196))],"ink",W.n)
        for k in range(12): a=-192+k*32; W.q(a+3,24,a+17,40,"ink" if k%2 else "yellow",10.5,14)
        for e in(-1,1): m.box(e*209,s*104,22,22,22,186,"ink",bottom=False)
        m.box(0,s*106,2,392,16,18,"ink"); m.box(0,s*106,210,392,16,16,"ink")
        for a in(-62,62): W.q(a-22,5,a+22,17,"black",9.5); W.b(a-26,3,a-22,19,"steel",10); W.b(a+22,3,a+26,19,"steel",10)
        for k in range(9): W.b(-164+k*41-2.5,215,-164+k*41+2.5,221,"steel",10)
    for e in(-1,1): m.box(e*211,0,3,14,184,16,"ink"); m.box(e*211,0,209,14,184,16,"ink")
    corners(m)
    wave(m,-212,0,20,186,188,1,"white",90,5,5,P); B=Wa(m,-212,0,0,180); B.disc(0,114,66,"ink",7,20); B.disc(0,114,60,"white",8.5,20,0) if 0 else m.face([B.p(60*math.cos(t),114+60*math.sin(t),8.8) for t in(2*math.pi*i/20 for i in range(20))],"white",B.n,T); B.text("?",0,114,82,"white",10.6,.34)
    for y in(-48,48): m.rbox(214,y,22,8,88,184,"white",4,slot=P)
    conends(m,front=214)
    for x in(-190,-160,-130,130,160,190): m.box(x,0,221,14,196,5,"white",slot=P,bottom=False)
    m.rbox(0,0,221,240,190,7,"white",3,slot=T,bottom=False); m.face([(a*.9,b*.9,229.5) for a,b in((-60,-50),(20,-50),(20,-80),(90,0),(20,80),(20,50),(-60,50))],"white",(0,0,1)); return m
def lock():
    m=M()
    for s in(-1,1): m.lathe(s*150,0,0,[(32,0,"yellow"),(32,14,"yellow"),(13,24,"yellow"),(13,232,"white")],"white",10)
    for z in(60,150):
        m.rbox(0,0,z,300,16,44,"white",6)
        for j in range(4): m.face([(-128+j*66+a,-8.8,z+b) for a,b in((0,4),(30,4),(54,40),(24,40))],"red",(0,-1,0)); m.face([(-128+j*66+a,8.8,z+b) for a,b in((0,4),(30,4),(54,40),(24,40))],"red",(0,1,0))
    m.lathe(0,-8,135,[(76,0),(76,-13),(62,-16)],"blue",20,"y",top="white")
    # Vorhaengeschloss, rund
    R=lambda y,g:[(a,y,120+b) for a,b in rr(74-g,64-g,16,3)]
    m.rings([R(-24,0),R(-36,0),R(-40,7)],"gold",top="gold"); B=[(24,150),(24,168)]+[(24*math.cos(math.pi*k/7),170+24*math.sin(math.pi*k/7)) for k in range(1,7)]+[(-24,168),(-24,150)]
    for a,b in zip(B,B[1:]): m.beam((a[0],-31,a[1]),(b[0],-31,b[1]),12,12,"steel") if abs(a[0]-b[0])>.1 else m.box(a[0],-31,min(a[1],b[1]),12,12,abs(a[1]-b[1]),"steel")
    m.lathe(0,-40,124,[(9,0),(9,-2)],"ink",10,"y"); m.box(0,-41,104,7,2,16,"ink"); return m
def lever():
    # kurzer, heller Hebel mit roter Kugel, bleibt unter den Zahlen dahinter
    m=M(); m.rbox(0,0,0,30,44,16,"yellow",6,bottom=False); m.beam((-2,0,10),(28,0,38),9,9,"steel")
    m.lathe(33,0,28,[(8,0),(17,7),(20,18),(16,29),(7,35)],"red",12,bot=True); return m
def convoy():
    m=M(); G="gold"; m.rbox(-120,0,70,900,256,300,G,20)
    for s in(-1,1): wave(m,-120,s*127,150,850,196,s,"Lgold",0,9,8); m.box(-120,s*130,86,880,12,50,"royal"); m.box(-120,s*131,136,880,14,10,"white")
    m.box(-120,0,48,960,230,24,"dark")
    q=lambda x0,x1,y,z,b:[(px,py,z) for px,py in((x1,-y+b),(x1,y-b),(x1-b,y),(x0+4,y),(x0,y-4),(x0,-y+4),(x0+4,-y),(x1-b,-y))]
    m.rings([q(342,606,118,48,26),q(338,618,126,64,32),q(338,618,126,180,38),q(340,602,122,200,38),q(340,556,114,300,38),q(344,546,110,330,36),q(356,518,94,348,32)],G,top=G,bot="dark")
    m.rings([q(370,612,117.5,208,38),q(372,572,110,296,38)],"glass"); [m.box(424,s*113,196,14,12,112,G) for s in(-1,1)]
    m.box(618,0,72,16,186,62,"navy2"); m.rbox(622,0,50,26,262,20,"white",8); m.frus(400,0,344,100,190,60,164,48,G,dx=-20)
    for x in(-480,-350,190,440):
        for s in(-1,1): m.lathe(x,s*106,48,[(48,0),(48,s*30),(41,s*36),(27,s*36)],"rubber",14,"y",top=G if s>0 else False); s<0 and m.face([(x+27*math.cos(2*math.pi*(i+.5)/14),-142,48+27*math.sin(2*math.pi*(i+.5)/14)) for i in range(14)],G,(0,-1,0))
    for s in(-1,1): m.box(616,s*96,140,14,42,30,"Lwhite")
    for x in(-450,-120,210): m.lathe(x,0,368,[(36,0),(33,16),(18,32)],"Lyellow",10)
    # Krone auf dem Aufbau
    m.lathe(-285,0,366,[(70,0),(74,20),(78,44)],G,18)
    for k in range(6): a=2*math.pi*k/6; X,Y=-285+66*math.cos(a),66*math.sin(a); m.lathe(X,Y,404,[(17,0),(5,52)],"Lgold",6,top=False); m.lathe(X,Y,452,[(4,0),(10,8),(4,18)],"red",6)
    return m
def light(): # Startampel
    m=M(); m.lathe(0,0,0,[(44,0,"yellow"),(40,18,"yellow"),(12,28,"yellow"),(12,304,"dark")],"dark",10); m.rbox(0,0,300,50,78,214,"ink",10); m.rbox(11,0,292,40,98,232,"yellow",10)
    for k,c in enumerate(("Lgreen","Lyellow","Lred")): m.cyl(-28,0,340+k*66,26,4,c,"x",12); m.box(-40,0,368+k*66,30,60,8,"ink")
    return m
def person(m,x,y,z,r,yaw=0):
    C=["red","blue","yellow","green","pink","sky","orange","white"]; c=r.choice(C); m.lathe(x,y,z,[(16,0),(19,68)],r.choice(["royal","dark","rust"]),6,top=False); m.lathe(x,y,z,[(19,66),(25,112),(12,130)],c,6); m.lathe(x,y,z,[(9,128),(17,144),(10,162)],r.choice(["cream","brown","sand","wood"]),6)
    if r.random()<.45: m.lathe(x,y,z,[(19,154),(12,168)],r.choice(C),6)
    if r.random()<.5: a=math.radians(yaw); [m.beam((x-s*math.sin(a)*24,y+s*math.cos(a)*24,z+106),(x-s*math.sin(a)*38,y+s*math.cos(a)*38,z+172),11,11,c) for s in(-1,1)]
def planter(m,x,y,seed=0,k=1,h=430): m.lathe(x,y,-2,[(74,0,"white"),(84,42,"white"),(90,56,"blue"),(20,70,"grass2")],"white",9,top="grass2"); palm(m,x,y,46,h,k,seed,6,lite=True)
def lamp(m,x,y,dx):
    m.lathe(x,y,-2,[(28,0,"ink"),(12,32,"ink"),(9,630,"steel")],"steel",6); m.beam((x,y,622),(x+dx*130,y,650),12,12,"steel"); m.box(x+dx*130,y,632,90,40,12,"dark"); m.box(x+dx*130,y,626,76,30,7,"Lwhite")
def plaza():
    m=M(); m.skirt(-2000,-9400,2000,11200,-60,-2,"dark"); PY=(-6400,0,6400)
    def cut(a,b,holes):
        # Laengs aufteilen, damit nichts uebereinander liegt
        o=[]; 
        for h0,h1 in sorted(holes):
            if h0>a: o.append((a,min(h0,b)))
            a=max(a,h1)
        if a<b: o.append((a,b))
        return o
    for s in(-1,1):
        for i in range(35):
            for k in range(2): x=(800+k*600)*s; y=-9400+i*20600/35; m.rect(min(x,x+600*s),y,max(x,x+600*s),y+20600/35,-2,"quay" if (k+i)%2 else "quay2")
        H=[(p-500,p+900) if s>0 else (p-900,p+500) for p in PY]
        for a,b in H:
            m.rect(min(s*800,s*2000),a,max(s*800,s*2000),b,0,"asphalt2")
            for k in range(2): fchev(m,s*(1450+k*320),(a+b)/2,2,0 if s>0 else 180,150,260,"yellow")
        for a,b in cut(-9400,10100,H+[(-1320,1320)]): kerb(m,s*815,a,s*815,b,30,4,900)
    for y in range(-9400,11200,400): m.rect(-800,y,800,min(y+400,11200),0,"asphalt" if (y//400)%2 else "asphalt2")
    for k in range(47):
        y=-9300+k*400
        if abs(y)>1500 and y<9700: m.rect(-9,y-110,9,y+110,2,"white")
    # Mitte: hier haelt der goldene Laster (laengs zur Strasse)
    m.disc(0,0,2,1300,"white",36,1230); m.disc(0,0,2,1230,"royal",36,930); m.disc(0,0,2,930,"gold",36,860); m.disc(0,0,2,860,"concrete",36)
    for k in range(16): a=360*k/16; m.disc(0,0,4,1150,"yellow",1,1010,a,a+9)
    for y0,y1 in((-640,-600),(600,640)):
        for k in range(8): m.rect(-200+k*50,y0,-150+k*50,y1,4,"ink" if k%2 else "yellow")
    for x0 in(-200,160):
        for k in range(24): m.rect(x0,-600+k*50,x0+40,-550+k*50,4,"yellow" if k%2 else "ink")
    pedestal(m,-420,-520,"Lgold"); pedestal(m,420,520,"Lgold"); panel(m,-700,-650,300,640,300,-135,"black","gold")
    # Zwei goldene Tore ueber der Strasse
    for y in(-1800,1800):
        for s in(-1,1): m.rbox(s*930,y,-2,130,130,62,"ink",20,bottom=False); m.lathe(s*930,y,60,[(50,0,"royal"),(50,240,"royal"),(50,300,"gold"),(48,420,"royal"),(48,480,"gold"),(46,600,"royal")],"royal",14); feather(m,s*930,y,0 if s>0 else 180,"yellow",330,800,100)
        m.box(0,y,660,1990,110,140,"royal"); m.rbox(0,y,644,2010,126,18,"gold",7); m.rbox(0,y,798,2010,126,18,"gold",7)
        for q in(-1,1):
            for k in range(9): chev(m,(-800+k*200,y+q*57,730),(1 if q<0 else -1,0,0),(0,0,1),110,96,"yellow" if k%2 else "white")(1)
    # Lampen mit Wimpelketten
    for y in(-8200,-4500,-3000,3000,4500,8200):
        for s in(-1,1): lamp(m,s*900,y,-s)
        bunting(m,(-900,y,600),(900,y,600),90,150)
    # Palmen am Rand
    for i,(x,y) in enumerate([(sx*xx,sy*yy) for sx in(-1,1) for sy in(-1,1) for xx,yy in((1700,2050),(1700,4500),(1700,8300))]):
        planter(m,x,y,i,1.25,460)
    # Vier Blickfaenge zwischen den Einfahrten
    for x,y in((1500,3250),(-1500,-3250),(1500,-3250),(-1500,3250)):
        m.lathe(x,y,-2,[(360,0,"white"),(360,24,"white"),(350,34,"white"),(302,34,"royal"),(300,50,"gold"),(290,58,"gold")],"white",28,top="ink")
        for k in range(4): a=math.radians(45+90*k); m.cyl(x+400*math.cos(a),y+400*math.sin(a),-2,9,92,"gold",n=6); q=math.radians(135+90*k); k<3 and m.beam((x+400*math.cos(a),y+400*math.sin(a),84),(x+400*math.cos(q),y+400*math.sin(q),84),6,6,"red")
    # Auf den vier Sockeln steht der letzte Ferrooni als eigenes Teil (scripts/56_ferrari.py), Helm, Kiosk und Reifen stehen jetzt an den Strassenenden
    x,y=-1400,-8950 # Rennhelm, rund, mit gewoelbtem Visier
    N=20; H=[(148,56),(188,72),(218,112),(233,170),(230,236),(212,300),(176,352),(120,386),(50,400)]; col=["ink","white","white","red","red","white","white","red"]
    m.lathe(x,y,0,H,"red",N,top="red") if 0 else [m.lathe(x,y,0,[a,(*b,c)],c,N,top=(b is H[-1] and "red")) for a,b,c in zip(H,H[1:],col)]
    V=[(236,176),(247,188),(248,232),(238,288),(222,300)]; B=[]
    for k in range(11): t=math.radians(-78+15.6*k); e=1 if 0<k<10 else .95; B.append([(x+q*e*math.cos(t),y+q*e*math.sin(t),z) for q,z in V])
    for a,b in zip(B,B[1:]):
        for i in range(4): q=(a[i],b[i],b[i+1],a[i+1]); m.quad(*q,"glass" if i in(1,2) else "gold",(q[0][0]-x,q[0][1]-y,(-60,30,90,200)[i]))
    for s in(-1,1): m.lathe(x+40,y+s*225,205,[(40,0),(40,s*14),(26,s*20)],"gold",14,"y",top=s>0); s<0 and m.face([(x+40+26*math.cos(2*math.pi*(i+.5)/14),y-245,205+26*math.sin(2*math.pi*(i+.5)/14)) for i in range(14)],"gold",(0,-1,0))
    m.rings([[(x-150+30*k,y+a,z0+b) for a,b in((-22,-8),(-14,12),(14,12),(22,-8))] for k,z0 in enumerate((376,392,404,410,412,410,404,392,376,350))],"gold",top="gold",bot="gold")
    x,y=1400,-8950 # Kiosk, rund, mit gestreiftem Dach
    m.lathe(x,y,-2,[(190,0,"teal"),(190,96,"teal"),(208,100,"white"),(208,112,"white"),(60,112,"white"),(60,270,"cream")],"teal",20,top=False)
    for k in range(20):
        a,b=[2*math.pi*(q+.5)/20 for q in(k,k+1)]; c="red" if k%2 else "white"; g=lambda t,r,z:(x+r*math.cos(t),y+r*math.sin(t),z); o=(math.cos((a+b)/2),math.sin((a+b)/2),1)
        for (r0,z0),(r1,z1) in zip([(288,282),(200,330),(96,392),(20,440)],[(200,330),(96,392),(20,440)]): m.quad(g(a,r0,z0),g(b,r0,z0),g(b,r1,z1),g(a,r1,z1),c,o)
        t=(a+b)/2; m.two([g(a,288,282),g(b,288,282),g(b,290,258),g(t,291,246),g(a,290,258)],c)
    m.lathe(x,y,262,[(284,20),(60,14)],"cream",20,top=False); m.lathe(x,y,430,[(10,0),(24,16),(28,34),(18,54),(6,62)],"gold",12)
    for dx,dy,c in((-400,200,"yellow"),(400,-200,"sky")):
        m.lathe(x+dx,y+dy,-2,[(44,0),(40,8),(9,14),(8,240)],"white",10); m.lathe(x+dx,y+dy,68,[(76,0),(82,5),(78,10)],"white",16); m.lathe(x+dx,y+dy,68,[(8,-24),(76,0)],"white",10,top=False)
        for k in range(16): a,b=[2*math.pi*q/16 for q in(k,k+1)]; g=lambda t,r,z:(x+dx+r*math.cos(t),y+dy+r*math.sin(t),z); e=c if k%2 else "white"; m.quad(g(a,152,226),g(b,152,226),g(b,80,268),g(a,80,268),e,(0,0,1)); m.quad(g(a,80,268),g(b,80,268),g(b,6,290),g(a,6,290),e,(0,0,1)); m.quad(g(a,152,226),g(b,152,226),g(b,6,284),g(a,6,284),"concrete",(0,0,-1))
    x,y=-1420,9000 # Reifen-Denkmal, rund
    m.rbox(x,y,-2,620,340,42,"white",18,bottom=False); m.rbox(x,y,38,540,260,34,"royal",14,bottom=False)
    m.lathe(x,y,330,[(176,-74),(232,-78),(262,-62),(270,-40),(270,40),(262,62),(232,78),(176,74)],"rubber",22,"y",top=False)
    m.lathe(x,y,330,[(266,-20),(272,-18),(272,18),(266,20)],"tread",22,"y",top=False)
    for s in(-1,1):
        P=[(178,74),(170,70),(158,52)]
        for (r0,d0),(r1,d1) in zip(P,P[1:]):
            for k in range(16): a,b=[2*math.pi*q/16 for q in(k,k+1)]; g=lambda t,r,d:(x+r*math.cos(t),y+s*d,330+r*math.sin(t)); m.quad(g(a,r0,d0),g(b,r0,d0),g(b,r1,d1),g(a,r1,d1),"white",(-math.cos(a)*.6,s,-math.sin(a)*.6))
        m.face([(x+160*math.cos(2*math.pi*i/20),y+s*50,330+160*math.sin(2*math.pi*i/20)) for i in range(20)],"ink",(0,s,0))
        for k in range(5):
            a=2*math.pi*k/5+.31; U=(math.cos(a),math.sin(a)); W=(-U[1],U[0]); g=lambda u,w,d:(x+U[0]*u+W[0]*w,y+s*d,330+U[1]*u+W[1]*w); Q=[g(24,-28,74),g(24,28,74),g(166,20,64),g(166,-20,64)]; m.quad(*Q,"red",(0,s,0))
            for i,e in((1,1),(3,-1)): p,q=Q[i],Q[(i+1)%4]; m.quad(p,q,(q[0],y+s*50,q[2]),(p[0],y+s*50,p[2]),"red",(W[0]*e,0,W[1]*e))
        if s>0: m.lathe(x,y,330,[(44,66),(42,80),(26,88)],"gold",14,"y")
        else: m.lathe(x,y,330,[(44,-66),(42,-80),(26,-88)],"gold",14,"y",top=False); m.face([(x+26*math.cos(2*math.pi*(i+.5)/14),y-88,330+26*math.sin(2*math.pi*(i+.5)/14)) for i in range(14)],"gold",(0,-1,0))
    fence(m,-2000,-9385,2000,-9385,(-1,1))
    for y in(-4800,4800):
        for s in(-1,1): tyres(m,s*1150,y,2)
    return m
def strip():
    import random; r=random.Random(9); m=M(); m.skirt(-15800,-1300,15800,1300,-60,4,"dark")
    for i in range(40):
        for j in range(3): m.rect(-15800+i*790,-600+j*400,-15010+i*790,-200+j*400,0,"asphalt" if (i+j)%2 else "asphalt2")
    for s in(-1,1): kerb(m,-15785,s*620,15785,s*620,40,6,1000); [m.rect(-15800+i*1580,min(s*640,s*1300),-14220+i*1580,max(s*640,s*1300),4,"quay" if (i+(s>0))%2 else "quay2") for i in range(20)]
    for k in range(66): m.rect(-13500+k*415,-9,-13290+k*415,9,2,"white")
    # Startfelder, Start und Ziel
    for y in(-260,260): m.frame(-14330,y-150,-13760,y+150,12,2,"white")
    for a,b in((-13740,-13620),(13940,14060)): checker(m,a,-600,b,600,2,60,"white","black")
    for x,c,h in((-14000,"blue",760),(-7000,"teal",800),(0,"yellow",800),(7000,"orange",800),(14000,"red",760)):
        for y in(-712,712): m.lathe(x,y,2,[(56,0,c),(54,58,c),(34,74,c),(32,280,"white"),(31,480,c),(30,h-2,"white")],c,12)
        m.box(x,0,h,70,1500,160,c); m.rbox(x,0,h-14,78,1520,18,"white",6); m.rbox(x,0,h+158,78,1520,18,"white",6)
        for s in(-1,1):
            if abs(x)==14000: wcheck(m,(x+s*38,-744,h+2),(0,1,0),6,3,52,52,"white","black",s); wcheck(m,(x+s*38,744-312,h+2),(0,1,0),6,3,52,52,"white","black",s)
            else: n=int(x/7000)+2; [m.face([(x+s*37,-45*n+90*k+a,h+80+b) for a,b in((10,0),(45,-50),(80,0),(45,50))],"ink",(s,0,0)) for k in range(n)]
        for y in(-712,712): feather(m,x,y,0,"white" if c=="red" else "red",300,h+174,90)
    # Banden auf beiden Seiten, Zuschauer nur gegenueber der Kamera
    C=["yellow","white","red","white"]
    for s in(-1,1):
        for i in range(39):
            x=-15400+i*810
            m.box(x,s*672,4,790,18,58,"navy2" if i%2 else "blue",bottom=False); m.box(x,s*672,60,794,26,8,"white",bottom=False)
            for k in(-1,1): chev(m,(x+k*190,s*672-10.5,32),(1,0,0),(0,0,1),80,44,C[(i+k)%4])(1)  # immer zur Kamera
    for k in range(20):
        x=-15000+k*1580; m.lathe(x,900,4,[(26,0),(12,16),(9,620)],"steel",8); m.beam((x,900,618),(x,640,640),12,12,"steel"); m.box(x,640,628,40,90,12,"dark"); m.box(x,640,622,30,76,7,"Lwhite")
        if k%2==0 and k<19: bunting(m,(x,900,590),(x+1580,900,590),110,150)
        if k%2==1 and k<19: planter(m,x+790,1000,k,1.1,430)
        for j in range(1+k%2): person(m,x+230+j*170+r.uniform(0,100),r.uniform(730,800),4,r,-90+r.uniform(-20,20))
    for s in(-1,1): fence(m,s*15770,-1285,s*15770,1285,(-1,1))
    return m
def lobby():
    # Rennstand: Podest mit zwei Knoepfen, Tafel dahinter (Vorderseite -y)
    m=M(24); m.frus(0,0,-6,1500,700,1500,700,8,"royal"); m.frame(-742,-342,742,342,10,4,"yellow")
    for k in range(25): m.rect(-725+k*58,-325,-667+k*58,-267,4,"white" if k%2 else "ink")
    pedestal(m,-300,-160,"green"); pedestal(m,300,-160,"orange"); panel(m,0,300,170,1250,380,-90,"navy","yellow")
    for s in(-1,1):
        pylon(m,s*700,262,640,36,5,q=10); feather(m,s*700,262,0 if s>0 else 180,"yellow",330,676,100)
        tyres(m,s*640,-20,2)
    for x,c in((-300,"green"),(300,"orange")): # Tafeln hinter VS BOT und VS PLAYER
        W=Wa(m,x,-46,0,-90); m.box(x,-44,86,262,8,80,c); W.b(-122,92,122,160,"navy",3); [m.box(x+q*100,-44,0,10,8,88,c) for q in(-1,1)]
    m.box(0,284,575,620,50,96,"ink")
    for k in range(5): m.cyl(-240+k*120,254,623,38,6,"Lred","y",12)
    return m
# ---- Feine Teile auf senkrechten Waenden. Wa = Wand mit Mitte o und Blickrichtung yaw; a = nach rechts (vom Betrachter), z = hoch, d = Abstand vor der Wand
class Wa:
    def __init__(s,m,x,y,z,yaw,slot="Pal"): r=math.radians(yaw); s.m=m; s.o=(x,y,z); s.n=(round(math.cos(r),6),round(math.sin(r),6),0); s.u=(s.n[1],-s.n[0],0); s.sl=slot
    def p(s,a,z,d): return (s.o[0]+s.u[0]*a+s.n[0]*d,s.o[1]+s.u[1]*a+s.n[1]*d,s.o[2]+z)
    def q(s,a0,z0,a1,z1,c,d=1,sk=0,slot=None): s.m.face([s.p(a0,z0,d),s.p(a1,z0,d),s.p(a1+sk,z1,d),s.p(a0+sk,z1,d)],c,s.n,slot or s.sl)
    def b(s,a0,z0,a1,z1,c,d=6,top=None,d0=0,slot=None):
        # Leiste, die d vor der Wand steht (ohne Rueckseite)
        F=[s.p(*q,d) for q in((a0,z0),(a1,z0),(a1,z1),(a0,z1))]; B=[s.p(*q,d0) for q in((a0,z0),(a1,z0),(a1,z1),(a0,z1))]; sl=slot or s.sl; s.m.face(F,c,s.n,sl); N=[(0,0,-1),tuple(s.u),(0,0,1),tuple(-v for v in s.u)]
        for i in range(4): j=(i+1)%4; s.m.face([F[i],F[j],B[j],B[i]],(top or c) if i==2 else c,N[i],sl)
    def disc(s,a,z,r,c,d=1,n=14,r0=0): 
        P=[(a+r*math.cos(t),z+r*math.sin(t)) for t in(2*math.pi*(i+.5)/n for i in range(n))]
        if not r0: s.m.face([s.p(x,y,d) for x,y in P],c,s.n)
        else:
            Q=[(a+(x-a)*r0/r,z+(y-z)*r0/r) for x,y in P]
            for i in range(n): j=(i+1)%n; s.m.quad(s.p(*P[i],d),s.p(*P[j],d),s.p(*Q[j],d),s.p(*Q[i],d),c,s.n)
    def text(s,t,a,z,h,c,d=2,w=.24,mw=None):
        # mw = hoechste Breite: zu lange Woerter werden kleiner statt ueber die Tafel zu laufen
        if mw: h=min(h,mw*1.6/(sum(.55 if q in"I " else 1 for q in t)+max(.42,w*1.28+.2)*(len(t)-1)+w*1.28))
        word(s.m,t,s.p(a,z,d),s.u,(0,0,1),h,c,s.n,w)
    def win(s,a,z,w,h,fr="white",lit=False,cols=2,rows=1,sill=True,awn=None):
        # Fenster mit Rahmen, Sprossen, Spiegelung und Fensterbank
        s.b(a-w/2-9,z-9,a+w/2+9,z+h+9,fr,5); s.q(a-w/2,z,a+w/2,z+h,"yellow" if lit else "glass",6.5)
        s.q(a-w*.34,z+h*.12,a-w*.2,z+h*.12+h*.7,"cream" if lit else "plate2",8,w*.16)
        for i in range(1,cols): x=a-w/2+w*i/cols; s.q(x-3.5,z,x+3.5,z+h,fr,9.5)
        for i in range(1,rows): y=z+h*i/rows; s.q(a-w/2,y-3.5,a+w/2,y+3.5,fr,9.8)
        if sill: s.b(a-w/2-16,z-20,a+w/2+16,z-9,"concrete",18)
        if awn:
            n=5
            for i in range(n): x0,x1=a-w/2-14+(w+28)*i/n,a-w/2-14+(w+28)*(i+1)/n; c=awn if i%2==0 else "white"; F=[s.p(x0,z+h+34,2),s.p(x1,z+h+34,2),s.p(x1,z+h-6,70),s.p(x0,z+h-6,70)]; s.m.face(F,c,(s.n[0]*.4,s.n[1]*.4,1)); s.m.face([s.p(x0,z+h-6,70),s.p(x1,z+h-6,70),s.p(x1,z+h-22,70),s.p(x0,z+h-22,70)],c,s.n)
    def door(s,a,z,w,h,c="red",fr="white",steps=True):
        s.b(a-w/2-12,z,a+w/2+12,z+h+12,fr,7); s.q(a-w/2,z,a+w/2,z+h,c,8.5)
        for k in(-1,1) if w>130 else (0,): x=a+k*w/4; q=w/2*.62 if k else w*.62; s.q(x-q/2,z+h*.42,x+q/2,z+h*.9,"glass",10); s.q(x-q*.22,z+h*.47,x-q*.02,z+h*.85,"plate2",11.5,q*.12); s.b(x-q/2,z+h*.1,x+q/2,z+h*.32,c,12); s.b(x+(-k or 1)*q*.36-3,z+h*.34,x+(-k or 1)*q*.36+3,z+h*.44,"gold",17)
        if w>130: s.q(a-2,z,a+2,z+h,"ink",10.5)
        if steps: s.b(a-w/2-30,z-2,a+w/2+30,z+12,"concrete",60); s.b(a-w/2-20,z+12,a+w/2+20,z+22,"white",34)
    def lamp(s,a,z,c="Lwhite"): s.b(a-5,z,a+5,z+10,"ink",26); s.b(a-13,z-16,a+13,z+1,"ink",40,d0=12); s.q(a-10,z-13,a+10,z-3,c,41.5)
    def pipe(s,a,z0,z1,c="steel"): s.b(a-7,z0,a+7,z1,c,15); [s.b(a-11,z0+(z1-z0)*k-5,a+11,z0+(z1-z0)*k+5,"dark",17) for k in(.12,.5,.88)]
    def vent(s,a,z,w,h,c="steel"): s.b(a-w/2,z,a+w/2,z+h,c,11); s.q(a-w/2+6,z+6,a+w/2-6,z+h-6,"ink",12.5); [s.b(a-w/2+6,z+h*(k+1)/5-3,a+w/2-6,z+h*(k+1)/5+3,c,16,d0=12) for k in range(4)]
def aircon(m,x,y,z,yaw=0,k=1):
    # Klimageraet mit Ventilator oben und Lamellen
    m.box(x,y,z,130*k,100*k,74*k,"concrete",yaw,bottom=False); m.box(x,y,z+74*k,138*k,108*k,8*k,"steel",yaw); m.lathe(x,y,z+82*k,[(40*k,0),(40*k,9*k),(32*k,9*k)],"steel",12,top="ink")
    for j in range(4): a=math.pi/2*j+.4; m.face([(x+math.cos(a+e)*r*k,y+math.sin(a+e)*r*k,z+93*k) for r,e in((6,-.8),(29,-.28),(29,.28),(6,.8))],"concrete",(0,0,1))
    for g in(0,90,180,270):
        r=math.radians(g+yaw); w,d=(100,65) if g%180==0 else (130,50); F=Wa(m,x+math.cos(r)*d*k,y+math.sin(r)*d*k,z,g+yaw); [F.q(-w*.36*k,(14+q*14)*k,w*.36*k,(20+q*14)*k,"plate2",1.5) for q in range(4)]
def tank(m,x,y,z,r=70,h=150,c="rust"):
    # Wassertank auf Beinen
    for a in range(4): t=math.radians(45+90*a); m.beam((x+math.cos(t)*r*.8,y+math.sin(t)*r*.8,z),(x+math.cos(t)*r*.6,y+math.sin(t)*r*.6,z+72),9,9,"ink")
    m.lathe(x,y,z+70,[(r*1.05,0,"ink"),(r*1.05,8,"ink"),(r,8,c),(r,h*.33,c),(r*1.03,h*.33,"steel"),(r*1.03,h*.4,"steel"),(r,h*.4,c),(r,h*.75,c),(r*1.03,h*.75,"steel"),(r*1.03,h*.82,"steel"),(r,h*.82,c),(r,h,c),(r*1.12,h,"steel"),(8,h+42,"steel")],c,12)
def chimney(m,x,y,z,h=90,r=15): m.lathe(x,y,z,[(r*1.5,0),(r*1.5,10),(r,10),(r,h),(r*1.8,h),(r*1.8,h+8),(3,h+26)],"steel",9)
def dish(m,x,y,z): m.lathe(x,y,z,[(5,0),(5,60)],"steel",6); m.lathe(x,y-4,z+66,[(8,0),(30,-10),(40,-24)],"white",12,"y",top=False); m.lathe(x,y-4,z+66,[(40,-24),(28,-12),(4,-4)],"concrete",12,"y",top=False); m.beam((x,y-4,z+66),(x,y-38,z+72),4,4,"ink")
def parapet(m,x0,y0,x1,y1,z,c="white",h=34,t=22): 
    for a in((x0,y0,x1,y0+t),(x0,y1-t,x1,y1),(x0,y0+t,x0+t,y1-t),(x1-t,y0+t,x1,y1-t)): m.box((a[0]+a[2])/2,(a[1]+a[3])/2,z,a[2]-a[0],a[3]-a[1],h,c,bottom=False)
def sides(m,w,h,wall,n=3,d=900,z0=110,wh=(130,150),lits=(1,),fr="white",band="white",pil=None):
    # Seiten und Rueckwand eines Hauses: Sockel, Pfeiler, Fenster, Rohre, Luefter
    for yaw,x,y,L in((180,-w/2,d/2,d),(0,w/2,d/2,d),(90,0,d,w)):
        F=Wa(m,x,y,0,yaw); F.b(-L/2,4,L/2,46,"dark",9); F.b(-L/2,h*.60+70,L/2,h*.60+86,band,8) if h>400 else None
        for k in range(n+1): a=-L/2+16+(L-32)*k/n; F.b(a-15,46,a+15,h,pil or band,13)
        for k in range(n):
            a=-L/2+16+(L-32)*(k+.5)/n
            if yaw==90 and k==n//2: F.door(a,4,110,220,"dark",fr,False); F.lamp(a,262)
            else: F.win(a,z0,*wh,fr,k in lits and yaw!=90,2,2)
        a=-L/2+16+(L-32)/n; F.pipe(a+30,46,h); F.vent(L/2-90,h-90,90,52)
def boxes(m,x,y,z=4,k=0):
    # Kisten und Fass neben dem Haus
    C=("wood","brown","sand"); m.box(x,y,z,70,70,62,C[k%3]); m.box(x,y,z+24,73,73,8,"dark",bottom=False); m.box(x+8,y+4,z+62,50,50,44,C[(k+1)%3],12); barrel(m,x+72,y+6,z,("red","blue","green")[k%3])
def barrel(m,x,y,z=0,c="red",r=30,h=88): m.lathe(x,y,z,[(r,0),(r,h*.3),(r*1.07,h*.32),(r,h*.34),(r,h*.64),(r*1.07,h*.66),(r,h*.68),(r,h),(r*.9,h),(r*.9,h-5)],c,12,top="ink"); m.lathe(x+r*.45,y,z+h-5,[(6,0),(6,7)],"steel",6)
def pallet(m,x,y,z=0,w=120,d=100,yaw=0):
    o=M()
    for k in range(5): o.box(0,-d/2+d*(k+.5)/5,12,w,d/5-6,5,"wood",bottom=False)
    for k in(-1,0,1): o.box(k*(w/2-8),0,0,14,d,12,"brown",bottom=False)
    m.add(o,x,y,z,yaw)
def flowers(m,x,y,z,w,yaw=0):
    # Blumenkasten
    o=M(); o.box(0,0,0,w,30,26,"wood"); o.box(0,0,26,w-8,22,5,"moss",bottom=False)
    for k in range(max(3,int(w/26))): a=-w/2+15+k*(w-30)/max(2,int(w/26)-1); o.lathe(a,(k%2)*8-4,29,[(9,0),(11,9),(3,18)],("red","yellow","pink","white")[k%4],6)
    m.add(o,x,y,z,yaw)
# ---- Stadt an der Rennstrecke. Vorderseite -y, hoechstens 1500 breit, ein grosses Zeichen je Haus
def awning(m,x0,x1,z,a="white",b="red",d=140,n=6,y=-8):
    for j in range(n):
        p,q=x0+j*(x1-x0)/n,x0+(j+1)*(x1-x0)/n; A=[(p,y,z),(q,y,z),(q,y-d,z-55),(p,y-d,z-55)]; B=[(x,yy,zz-14) for x,yy,zz in A]
        m.hull([A,B]+[[A[i],A[(i+1)%4],B[(i+1)%4],B[i]] for i in range(4)],a if j%2 else b)
def win(m,x,z,w,h,y=0,frame="white"): m.box(x,y-3,z-8,w+18,10,h+16,frame); m.box(x,y-7,z,w,10,h,"glass")
def base(m,w,d=900,c="concrete"): m.box(0,(d-28)/2,-60,w+40,d+68,64,c)
def sign(F,t,a,z,w,h,bg="navy",fg="white",rim="gold",d=26):
    # Leuchtschild mit Rahmen und Gluehbirnen
    F.b(a-w/2-10,z-10,a+w/2+10,z+h+10,rim,d); F.q(a-w/2,z,a+w/2,z+h,bg,d+2); F.text(t,a,z+h/2,h*.6,fg,d+5,.27,w-36)
    n=max(4,int(w/70)); [F.q(a-w/2+w*(k+.5)/n-6,z+e,a-w/2+w*(k+.5)/n+6,z+e+5,"Lyellow",d+3.4) for k in range(n) for e in(5,h-10)]
def shop(i):
    m=M(150); F=Wa(m,0,0,0,-90)
    def box(w,h,c,trim,cap=40): m.box(0,450,4,w,900,h,c); m.box(0,450,4+h,w+44,944,cap*.6,trim,bottom=False); m.box(0,450,4+h+cap*.6,w+20,920,cap*.4,trim,bottom=False); return 4+h+cap
    if i==0: # Reifendienst
        base(m,1400); z=box(1400,430,"navy2","yellow"); sides(m,1400,434,"navy2",band="yellow"); parapet(m,-690,10,690,890,z,"white",26)
        for a in(-440,30): # zwei Rolltore
            F.b(a-196,4,a+196,300,"yellow",10); F.q(a-178,4,a+178,284,"steel",11.5); [F.b(a-178,20+k*33,a+178,34+k*33,"concrete",16,d0=11) for k in range(8)]; F.q(a-60,150,a+60,190,"glass",17.5); F.b(a-26,12,a+26,20,"ink",22)
            for k in range(6): F.q(a-178+k*60,288,a-158+k*60,298,"ink",11.8,14)
            F.lamp(a,352)
        F.win(465,90,300,200,"white",True,3,2); sign(F,"TIRE TOWN",-205,350,760,66,"red"); F.b(-700,4,700,22,"dark",6) if 0 else None
        m.cyl(0,340,790,320,220,"rubber","y",30); [m.box(320*math.cos(t)*1.0,450,790+320*math.sin(t)-9,26,206,18,"ink",0,bottom=False) if 0 else m.beam((323*math.cos(t),344,790+323*math.sin(t)),(323*math.cos(t),556,790+323*math.sin(t)),26,12,"tread") for t in(2*math.pi*k/20 for k in range(20))]
        for y,sg in((332,-1),(568,1)):
            W=Wa(m,0,340 if sg<0 else 560,790,90*sg); W.disc(0,0,262,"concrete",3,24,250); W.disc(0,0,206,"white",5,24); W.disc(0,0,186,"dark",8,24)
            for k in range(5): a=2*math.pi*k/5+math.pi/2; m.face([W.p(d*math.cos(a+e),d*math.sin(a+e),13) for d,e in((40,-.8),(192,-.2),(192,.2),(40,.8))],"red",W.n); q=a+math.pi/5; W.disc(34*math.cos(q),34*math.sin(q),7,"ink",20,6)
            W.disc(0,0,50,"gold",17,14)
        m.box(0,450,z,560,320,34,"white"); aircon(m,-520,620,z); aircon(m,-520,460,z); chimney(m,540,700,z); chimney(m,600,640,z,60,11)
        for x in(-655,655): tyres(m,x,-60,3,40)
        tyres(m,560,-75,2,40); boxes(m,250,-60,4,0)
    if i==1: # Hotel mit Balkonen
        base(m,1100); z=box(1100,420,"cream","white"); sides(m,1100,424,"cream",fr="white",pil="sand"); m.box(0,470,460,1000,820,1300,"sky"); m.box(0,470,1760,1060,880,24,"white"); m.box(0,470,1784,1030,850,16,"orange"); parapet(m,-515,46,515,894,1800,"white",40)
        F.door(0,4,220,250,"teal","gold"); [F.win(a,90,230,220,"white",a<0,3,1) for a in(-350,350)]; [awning(m,x-150,x+150,392,"white","orange",110,5) for x in(-350,350)]
        F.b(-190,300,190,322,"gold",170,top="red"); [m.lathe(x,-150,4,[(16,0),(16,8),(7,14),(7,300)],"gold",8) for x in(-170,170)]; m.rect(-90,-175,90,-6,5.5,"red"); sign(F,"HOTEL VROOM",0,356,470,64,"purple","Lyellow",d=60)
        G=Wa(m,0,60,0,-90)
        for f in range(5):
            z=520+f*245; m.box(0,20,z-30,1010,150,18,"white"); c="orange" if f%2 else "yellow"
            for a in(-330,0,330):
                G.b(a-116,z-8,a+116,z+184,"white",5); G.q(a-106,z-8,a+106,z+174,"yellow" if (f*3+a//330)%4==1 else "glass",6.5); G.q(a-3,z-8,a+3,z+174,"white",8.5); G.q(a-80,z+20,a-50,z+150,"plate2",8,26); G.q(a+38,z+76,a+62,z+92,"gold",8.5) if 0 else None
            for k in range(26): m.box(-490+k*39.2,-50,z-12,6,6,54,c,bottom=False)
            m.box(0,-50,z+42,1008,16,10,c); [m.box(sx*501,-16,z+42,10,60,10,c) for sx in(-1,1)]; [m.box(sx*165,24,z-12,8,130,120,"white",bottom=False) for sx in(-1,1)]
            flowers(m,-330+330*(f%3),-34,z-12,120)
            for yaw,x,y,L,n in((180,-500,470,820,3),(0,500,470,820,3),(90,0,880,1000,4)):
                W=Wa(m,x,y,0,yaw); W.b(-L/2,z-40,L/2,z-28,"white",8)
                for k in range(n): a=-L/2+L*(k+.5)/n; W.b(a-74,z+2,a+74,z+158,"white",5); W.q(a-66,z+10,a+66,z+150,"yellow" if (f+k*2)%5==0 else "glass",6.5); W.q(a-3,z+10,a+3,z+150,"white",9); W.q(a-50,z+26,a-30,z+126,"plate2",8,16)
        tank(m,200,470,1800,110,170,"red"); aircon(m,-250,560,1800); aircon(m,-250,400,1800); dish(m,-60,300,1800); m.box(420,690,1800,150,190,120,"cream"); Wa(m,420,595,1800,-90).door(0,0,70,100,"red",steps=False)
        for x in(-1,1): m.lathe(x*500,-70,4,[(34,0),(42,40),(46,54),(38,54)],"royal",10,top="brown"); bush(m,x*500,-70,44,"moss",54)
    if i==2: # Cafe mit Riesentasse
        base(m,1200); z=box(1200,440,"teal","white"); sides(m,1200,444,"teal"); parapet(m,-590,10,590,890,z,"white",24)
        for a in(-390,-190,190,390): F.win(a,96,170,220,"white",a in(-390,190),2,2)
        F.door(0,4,170,270,"red"); awning(m,-580,580,410,"white","teal",150,13); sign(F,"MUG STOP",0,424,520,66,"red","white",d=40)
        for a in(-290,290): flowers(m,a,-26,70,150)
        for x in(-420,420): # Tische mit Schirm
            m.lathe(x,-150 if 0 else -120,4,[(26,0),(26,6),(5,10),(5,74),(52,74),(52,80)],"white",12); [m.lathe(x+q*76,-120,4,[(20,0),(16,42),(22,42),(22,50)],"red",9) for q in(-1,1)]
        # Tasse
        Z=z+4; m.cyl(0,430,Z,330,14,"white",n=28); m.lathe(0,430,Z+14,[(300,0),(330,14),(322,22),(190,12)],"white",28); [m.lathe(0,430,Z,[(334,0),(334,13)],"red",28,top=False)]
        m.lathe(0,430,Z+26,[(140,0),(150,22),(205,60),(240,130),(247,170,"white"),(253,240,"red"),(262,320,"white"),(266,330,"white"),(250,330,"white"),(246,306,"white")],"white",28,top="brown")
        m.lathe(0,430,Z+331,[(120,3),(90,16),(20,20)],"cream",14); C=Wa(m,0,430-255,Z+230,-90); C.disc(0,0,46,"white",3,16); C.text("G",0,0,56,"red",5.5,.3)
        A=[(232,Z+290),(330,Z+296),(392,Z+250),(396,Z+180),(350,Z+124),(222,Z+110)]; [m.beam((a[0],430,a[1]),(b[0],430,b[1]),54,44,"white") for a,b in zip(A,A[1:])]
        for x,h in((-80,150),(60,210)):
            q=[(x+math.sin(k*1.3)*26,430,Z+356+k*h/5) for k in range(6)]; [m.beam(a,b,34-3*k,30-3*k,"concrete") for k,(a,b) in enumerate(zip(q,q[1:]))]
        aircon(m,-480,760,z); chimney(m,480,780,z)
    if i==3: # Tankstelle mit Riesenkanister
        base(m,1450); m.box(0,740,4,1400,320,360,"white"); m.box(0,740,364,1444,364,30,"red"); parapet(m,-715,565,715,915,394,"white",22)
        G=Wa(m,0,580,0,-90); [G.win(a,80,270,200,"red",a==-480,3,2) for a in(-480,480)]; G.door(0,4,220,260,"red"); G.win(230,110,110,150,"red"); G.win(-230,110,110,150,"red"); G.b(-700,4,700,40,"ink",8); sign(G,"GAS GAS GAS",0,296,640,56,"navy","Lyellow",d=16)
        for yaw,x,y,L in((180,-700,740,320),(0,700,740,320),(90,0,900,1400)): W=Wa(m,x,y,0,yaw); W.b(-L/2,4,L/2,40,"ink",8); W.b(-L/2,250,L/2,280,"red",7); [W.win(-L/2+L*(k+.5)/(1 if L<500 else 4),100,130,110,"white") for k in range(1 if L<500 else 4)]
        m.box(0,180,440,1450,560,22,"white"); m.box(0,180,462,1462,572,30,"red"); m.box(0,180,492,1450,560,18,"white"); 
        for g,x,y,L in((-90,0,-106,1462),(90,0,466,1462),(180,-731,180,572),(0,731,180,572)):
            W=Wa(m,x,y,0,g); n=int(L/90); [W.q(-L/2+L*(k+.2)/n,468,-L/2+L*(k+.55)/n,486,"white",1.5,14) for k in range(n)]
        for x in(-400,0,400): m.box(x,180,434,240,100,6,"Lwhite")
        for x in(-560,560):
            m.box(x,180,4,60,60,440,"steel"); m.box(x,180,4,84,84,60,"yellow"); [Wa(m,x,180+42*q,4,90*q).q(-34+k*28,8,-20+k*28,52,"ink",1.5,14) for q in(-1,1) for k in range(2)]; m.box(x,180,200,68,68,14,"red"); m.box(x,180,300,68,68,14,"red")
        for x in(-250,250): # Zapfsaeulen
            m.box(x,180,4,280,130,14,"concrete"); m.box(x,180,18,280,130,3,"yellow",bottom=False) if 0 else None; m.box(x,180,18,110,70,170,"red"); m.box(x,180,188,122,82,44,"white"); [barrel(m,x+q*118,180,18,"yellow",10,70) for q in(-1,1)]
            for q in(-1,1):
                W=Wa(m,x,180+35*q,18,90*q); W.b(-42,100,42,150,"ink",4); W.q(-36,122,36,144,"Lgreen",5.5); W.text("13",-1,133,15,"ink",7); W.b(-20,60,20,88,"white",4)
                for e in(-1,1): W.b(e*46-7,50,e*46+7,96,"ink",14); q_=[(e*46,60,14),(e*58,20,30),(e*50,6,24),(e*40,40,8)]; [m.beam(W.p(*a),W.p(*b),5,5,"black") for a,b in zip(q_,q_[1:])]
                Wa(m,x,180+41*q,188,90*q).text("GUS",0,22,26,"red",2)
        Z=394; m.box(0,700,Z,460,220,470,"red"); K=[Wa(m,0,590,Z,-90),Wa(m,0,810,Z,90)]
        for W in K: W.b(-176,50,176,410,"rust",6); W.b(-160,66,160,394,"red",10); [m.beam(W.p(-a,76,12),W.p(a,384,12),14,34,"yellow") for a in(-140,140)]; W.disc(0,230,74,"white",22,20); W.text("G",0,230,86,"red",25,.3)
        m.box(0,700,Z+470,360,180,36,"red"); [m.box(x,700,Z+500,26,54,70,"ink") for x in(-110,0,110)]; m.box(0,700,Z+566,260,62,28,"ink"); m.beam((190,700,Z+490),(330,700,Z+610),66,66,"yellow"); m.beam((322,700,Z+602),(346,700,Z+624),84,84,"ink")
        aircon(m,-520,760,394); aircon(m,520,760,394); m.lathe(-660,-40,4,[(20,0),(20,10),(9,14),(9,380)],"steel",8); m.box(-660,-40,330,180,20,130,"navy"); P_=Wa(m,-660,-50,330,-90); P_.text("GAS 1",0,92,34,"white",2); P_.text("OIL 3",0,38,34,"Lyellow",2)
    if i==4: # Hafenhalle mit Saegezahndach und Kranarm
        base(m,1500); m.box(0,450,4,1500,900,480,"rust"); m.box(0,450,484,1530,930,24,"white"); sides(m,1500,484,"rust",4,band="orange",wh=(120,130))
        for f,(L,yy) in enumerate(((1500,0),)): [F.q(-742+k*50,4,-738+k*50,430,"brown",1.6) for k in range(30) if not(-660<-742+k*50<0) and not(90<-742+k*50<610)]
        for k in(-1,0,1):
            f=[(k*500-245,508),(k*500-245,760),(k*500+245,560),(k*500+245,508)]; a=[(x,10,z) for x,z in f]; b=[(x,890,z) for x,z in f]; m.hull([a,b]+[[a[j],a[(j+1)%4],b[(j+1)%4],b[j]] for j in range(4)],"rust",cols={2:"glass",3:"white",0:"rust"})
            for y in range(6): m.beam((k*500-240,70+y*152,766),(k*500+243,70+y*152,566),12,10,"steel"); m.box(k*500-248,70+y*152,508,8,12,250,"white",bottom=False)
            W=Wa(m,k*500,10,0,-90); W.disc(-110,620,56,"white",3,16); W.disc(-110,620,46,"glass",5,16); W.q(-113,574,-107,666,"white",7); W.q(-156,617,-64,623,"white",7.4)
        F.b(-645,4,-15,404,"white",8); F.q(-625,4,-35,384,"navy2",9.5)
        for k in range(4):
            a=-625+k*147.5; F.b(a+6,14,a+141,376,"blue",16); F.q(a+20,230,a+127,350,"glass",17.5); F.q(a+36,240,a+56,340,"plate2",19,24); [m.beam(F.p(a+16+u*0,30+v*0,17),F.p(a+131,210,17),6,12,"royal") for u,v in((0,0),)]; F.b(a+16,30,a+131,42,"royal",20,d0=16)
        F.win(350,120,460,180,"white",True,4,2); sign(F,"DOCK 13",350,350,380,70,"navy","Lyellow",d=18); [F.lamp(a,452) for a in(-520,-330,-140)]
        for k in range(24): F.q(-744+k*62,442,-713+k*62,468,"yellow" if k%2 else "ink",7,16)
        m.box(560,300,500,90,90,768,"yellow"); [m.box(560,300,560+k*170,98,98,44,"ink") for k in range(4)]
        for y in(270,330): m.beam((620,y,1210),(-330,y,1270),14,14,"yellow"); m.beam((620,y,1270),(-330,y,1310),14,14,"yellow"); [m.beam((580-k*95,y,1214+k*6),(533-k*95,y,1272+k*4.4),8,8,"yellow") for k in range(9)]
        m.beam((560,300,1390),(-250,300,1310),12,12,"ink"); m.box(560,300,1268,60,60,130,"yellow"); m.box(660,300,1190,130,110,110,"red"); m.box(480,300,1090,110,100,110,"white"); [Wa(m,480,300+50*q,1090,90*q).q(-44,30,44,90,"glass",1.5) for q in(-1,1)]; Wa(m,425,300,1090,180).q(-40,30,40,90,"glass",1.5)
        m.box(-250,300,1030,10,10,240,"ink"); crate(m,-250,300,800,0,"teal"); o=M(); conends(o,front=211); corners(o); m.add(o,-250,300,800); boxes(m,120,-60,4,1); barrel(m,-700,-60,4,"blue")
        pallet(m,640,-70,4); m.box(640,-70,21,90,80,70,"wood"); m.box(640,-70,50,94,84,8,"dark",bottom=False)
    if i==5: # Lackiererei mit umgekippter Dose
        base(m,1250); z=box(1250,520,"purple","white"); sides(m,1250,524,"purple",band="pink"); parapet(m,-615,10,615,890,z,"white",22)
        F.b(-560,4,-40,380,"white",9); F.q(-538,4,-62,360,"ink",10.5); [F.b(-538,16+k*43,-62,34+k*43,"steel",16,d0=10) for k in range(8)]; F.q(-400,180,-200,232,"glass",17.5); [F.lamp(a,412) for a in(-420,-180)]
        F.win(330,120,390,220,"white",True,3,2); F.door(60,4,130,250,"pink"); sign(F,"SPLASH PAINT",0,446,700,64,"navy","white",d=20)
        for k,c in enumerate(("red","orange","yellow","green","sky","pink")): a=-575+k*230; F.disc(a,418,17,c,4,12); F.q(a-6,340+k%3*14,a+6,418,c,4.4); F.disc(a+20,424,9,c,4.8,9)
        Z=z+176; m.cyl(-60,560,Z,170,120,"white","x",24); m.cyl(60,560,Z,171,230,"pink","x",24); m.cyl(290,560,Z,170,130,"white","x",24); [m.cyl(x,560,Z,184,20,"steel","x",24) for x in(-70,420)]; m.cyl(438,560,Z,150,6,"pink","x",24)
        W=Wa(m,175,560-172,Z,-90); W.disc(0,0,62,"white",4,18); W.text("G",0,0,74,"purple",7,.3); A=[(440*0+330-110*math.cos(t)*1.0,560-186,Z+0+150*math.sin(t)) for t in(math.pi*k/8 for k in range(9))]; [m.beam(a,b,8,8,"ink") for a,b in zip(A,A[1:])]
        for x in(-20,360): m.box(x,560,z,40,300,26,"ink")
        # Farbe laeuft ueber die Kante
        m.box(515,470,z,150,420,10,"pink",bottom=False); O=[(440,z+4),(590,z+4)]; W=Wa(m,632,560,0,0) if 0 else None
        for k,(y,w_,l) in enumerate(((330,60,130),(400,50,210),(470,70,160),(545,44,250),(610,60,110))): E=Wa(m,648,y,0,0); E.b(-w_/2,z-l,w_/2,z+9,"pink",6,d0=-60); E.disc(0,z-l,w_/2,"pink",6,10)
        aircon(m,-480,700,z); aircon(m,-480,540,z); chimney(m,-330,760,z,120,18)
        for k,c in enumerate(("red","sky","yellow")): barrel(m,480+k*62,-60,4,c); m.lathe(480+k*62,-60,92,[(31,0),(29,5)],c,12,top="white")
    return m
def plotdetail():
    # Feine Teile fuer jedes Grundstueck. Liegt genau auf SM_PlotBuild (gleicher Ursprung), weil das Grundstueck selbst nur in UEFN stimmt
    m=M()
    for i,g in enumerate(GAR): # Garagen
        c=GCOL[i]; F=Wa(m,g,2306,0,-90)
        F.disc(-128,566,42,"white",3,16); F.disc(-128,566,34,"yellow" if i%2 else "glass",5,16); F.q(-131,532,-125,600,"white",7); F.q(-162,563,-94,569,"white",7.4); F.vent(60,512,70,34)
        for k in range(7): y=2340+k*98; m.beam((g-146,y,644),(g+210,y,510),9,8,"white")   # Falze auf dem Dach
        aircon(m,g-30,2700,598,0,.8); m.box(g-30,2700,575,120,96,30,"dark",bottom=False); chimney(m,g+110,2840,540,70,12)
        W=Wa(m,g-226,2626,0,180); [W.b(-300+k*120-5,498,-300+k*120+5,616,"white",5) for k in range(6)]; W.b(-318,494,318,504,"white",6); W.b(-318,555,318,563,"white",6)
        for s in(-1,1):
            P=Wa(m,g+s*215,2259,0,-90); [m.face([P.p(-17,8+k*20,1.5),P.p(17,20+k*20,1.5),P.p(17,30+k*20,1.5),P.p(-17,18+k*20,1.5)],"yellow",P.n) for k in range(2)]
            m.beam((g+s*120,2262,552),(g+s*120,2214,574),7,7,"ink"); m.lathe(g+s*120,2210,552,[(24,0),(18,14),(6,24)],"ink",10,top="ink"); m.disc(g+s*120,2210,551,20,"Lyellow",10); m.t[-10:]=[(a,c_,b,(0,0,-1),q,sl) for a,b,c_,n,q,sl in m.t[-10:]]
            S=Wa(m,g+s*202,2620,0,180 if s>0 else 0); S.b(-300,206,300,216,"steel",5); S.b(-300,8,300,30,"dark",4)
            # Werkzeugwand
            S.b(60,226,250,312,"wood",5); [S.b(80+k*30,240,86+k*30,296-(k%3)*12,"steel",8,d0=5) for k in range(6)]; [S.b(75+k*30,288-(k%3)*12,91+k*30,300-(k%3)*12,("red","yellow","steel")[k%3],9,d0=5) for k in range(6)]
        # Werkzeugwagen, Fass und Reifen vor der Rueckwand
        x=g-150; m.box(x,2888,14,76,44,82,"red"); T=Wa(m,x,2866,14,-90); [T.b(-34,8+k*18,34,22+k*18,"white" if k==3 else "red",3) for k in range(4)]; [T.b(-14,14+k*18,14,17+k*18,"steel",7,d0=3) for k in range(4)]; m.box(x,2888,96,80,48,6,"ink"); [m.lathe(x+q*28,2888,4,[(9,0),(9,10)],"ink",8) for q in(-1,1)]
        barrel(m,g+166,2892,2,("sky","green","red")[i%3],27,80); m.lathe(g+104,2896,2,[(24,0),(32,8),(32,18),(24,26)],"rubber",12,top="ink"); m.lathe(g+104,2896,28,[(24,0),(32,8),(32,18),(24,26)],"rubber",12,top="ink")
    for x,s in((GAR[0]-228,-1),(GAR[-1]+228,1)): W=Wa(m,x,2620,0,0 if s>0 else 180); W.pipe(-290,8,340); W.vent(220,250,100,60)
    # Laster: Schrift, Lampen, Tueren, Tank, Kuehlergrill
    L=Wa(m,1400,-2524,0,90)
    for a0,a1 in((-930,-230),(430,930)): L.b(a0,196,a1,206,"navy",3); L.b(a0,214,a1,240,"red",3); L.b(a0,248,a1,258,"navy",3)   # Streifen statt Schrift: die Schilder davor schneiden jede Schrift ab
    for k in range(20): a=-920+k*97; L.b(a-9,362,a+9,374,"Lyellow",14,d0=2) if not -210<a<410 else None
    for x in(610,2300): m.box(x+(-90 if x<1000 else 40),-2536,20,8,60,60,"ink")
    m.lathe(880,-2570,56,[(30,0),(36,4),(36,186),(30,190)],"steel",12,"x",bot=True); [m.lathe(880+q,-2570,56,[(38,0),(38,10)],"ink",12,"x",top=False) for q in(40,140)]; m.box(1880,-2570,28,130,80,56,"dark"); Wa(m,1880,-2530,28,90).b(-24,24,24,32,"steel",4)
    B=M(); conends(B,False); m.add(B,450+220-6,-2680,92,180,1); K=Wa(m,450,-2680,0,180); [K.b(s*118-16,112,s*118+16,126,"Lred",8) for s in(-1,1)]
    C=Wa(m,2790,-2680,0,0); [C.b(-100,86+k*13,100,92+k*13,"steel",4) for k in range(4)]; C.text("GUS",0,176,40,"gold",4,.28); [m.lathe(2500+q*0,-2680+q*44,378,[(9,0),(9,16),(5,20)],"Lyellow",8) for q in(-2,-1,0,1,2)]
    D=Wa(m,2560,-2534,0,90); D.q(-62,70,-59,300,"ink",1.5) if 0 else None; D.b(20,190,48,197,"steel",5); [m.lathe(2590,-2680+s*70,424,[(5,0),(5,60),(13,84)],"gold",9,"x") for s in(-1,1)] if 0 else None
    for s in(-1,1): m.beam((2700,-2680+s*140,268),(2716,-2680+s*176,276),6,6,"ink"); m.box(2716,-2680+s*182,232,10,30,62,"ink"); Wa(m,2711,-2680+s*182,232,180).q(-12,6,12,56,"plate2",1.5)
    # Containerstapel
    N=("GUS CARGO","FAST STUFF","OOPS INC","BOLTS","SLOW BOAT","WHEELS","NOT CARS")
    for (x,y,z),t in zip(((126,-2720,0),(126,-2720,232),(126,-2240,0),(3060,-2740,0),(3060,-2740,232),(3060,-2740,464),(3305,-2740,0)),N):
        o=M(); conends(o,front=212); corners(o)
        for s in(-1,1): W=Wa(o,0,s*113,0,90*s); W.b(-150,84,150,152,"white",3); W.text(t,0,118,42,"ink",5.5,.24,272); W.b(120,174,180,196,"yellow",3); W.text("13",150,185,15,"ink",5.5)
        for k in range(5): o.box(-160+k*80,0,226,14,190,6,"steel",bottom=False)
        m.add(o,x,y,z,90)
    # Kran: Leiter, Seilscheiben, Warnlampen
    for y in(-1760,-2912):
        for q in(-14,14): m.beam((1863,y+q,60),(1863,y+q,850),4,4,"ink")
        [m.box(1863,y,80+k*42,5,28,4,"ink") for k in range(18)]
        for x in(1110,1890): m.lathe(x,y,946 if 0 else 930,[(12,0),(12,16),(7,24)],"Lred",8); W=Wa(m,x,y+21,50,90); [W.q(-18+k*0,6+k*22,18,14+k*22,"ink",1.5) for k in range(3)]
    for q in(-1,1):
        W=Wa(m,1500,-1980+115*q,1010,90*q); W.b(-80,14,80,54,"white",3); W.text("13 TONS",0,34,26,"navy",5.5)
        W=Wa(m,1780,-1980+61*q,778,90*q); W.q(-4,0,4,134,"white",2); W.b(-55,40,55,46,"white",3)
    # Rennleitung: Schild, Fenster, Tuer
    x,y=3350,2620; W=Wa(m,x,y-128,0,-90); sign(W,"RACE CONTROL",0,462,430,78,"navy","Lyellow",d=22); W=Wa(m,x,y-140,0,-90)
    for z in(250,): [m.add((lambda o:(Wa(o,138,0,0,0).win(0,z,50,80,"white",a%2==0,1,2),o)[1])(M()),x,y,0,a*45+22.5) for a in range(8)]
    D=Wa(m,x-153,y,60,180); D.b(-46,0,46,188,"white",3) if 0 else None; D.q(-32,100,32,164,"glass",1.5); D.b(28,80,36,96,"gold",7); D.lamp(0,206)
    for k in range(20): a=2*math.pi*k/20; m.box(x+240*math.cos(a),y+240*math.sin(a),692,6,6,46,"yellow",bottom=False)
    dish(m,x+90,y+20,880)
    # Kleinkram in den Ecken, wo niemand laeuft
    barrel(m,3040,2900,0,"red"); barrel(m,3106,2922,0,"blue"); barrel(m,3072,2850,0,"yellow"); pallet(m,300,-2880); m.box(300,-2880,17,96,84,70,"wood"); m.box(300,-2880,46,100,88,8,"dark",bottom=False); m.box(306,-2876,87,64,60,46,"sand",14); barrel(m,390,-2890,0,"green"); tyres(m,2900,-2890,3,40)
    return m
def tree(): # Palme; der Stamm reicht unter den Boden, weil manche Orte tiefer liegen
    m=M(); palm(m,0,0,0,430,1.25,1,8,True); m.lathe(0,0,-60,[(68,0),(58,40),(26,64)],"grass2",10); return m
def ground():
    # Wiese und weiche, runde Huegelkette; Schnee auf den hoechsten Gipfeln
    import random; r=random.Random(2); m=M(); m.rect(-45000,-43000,45000,47000,-44,"grass")
    for k in range(30):
        a=2*math.pi*k/30+r.uniform(-.05,.05); far=k%2; R=r.uniform(39500,42500) if far else r.uniform(32500,35500); h=r.uniform(6200,9500) if far else r.uniform(2300,4300); q=r.uniform(7000,9000) if far else r.uniform(5200,7400)
        X,Y=R*math.cos(a),2000+R*math.sin(a); N=14; ph=[r.uniform(0,6.28) for _ in range(3)]; f=lambda t:1+.1*math.sin(2*t+ph[0])+.07*math.sin(3*t+ph[1])+.04*math.sin(5*t+ph[2])
        lo,mid,hi=("rock","rock","white") if far else r.choice([("moss","grass2","grass"),("palm","moss","grass2"),("grass2","grass","lime")])
        P=[(1,0),(.86,.12),(.68,.36),(.46,.64),(.24,.87),(.09,.975)] if far else [(1,0),(.88,.12),(.69,.44),(.45,.76),(.2,.95)]; C=["moss","palm",lo,hi,hi] if far else [lo,lo,mid,hi]; L=[]
        for i,(u,z) in enumerate(P): L.append([(X+q*u*f(t)*math.cos(t),Y+q*u*f(t)*math.sin(t),-60-k*3+h*z*(1+(.05*math.sin(4*t+ph[1]) if 0<i<len(P)-1 else 0))) for t in(2*math.pi*(j+.25*(i%2))/N for j in range(N))])
        m.rings(L,lo,cols=C,top=C[-1])
    return m
def coin():
    m=M(); m.cyl(0,-8,60,60,16,"gold","y",16); m.cyl(0,-11,60,42,22,"yellow","y",16); return m
ALL=dict(PlotDetail=plotdetail,PlotFloor=floor,PlotBuild=build,Parking=parking,Stand=stand,Container=container,Lock=lock,Lever=lever,Convoy=convoy,Light=light,Plaza=plaza,Strip=strip,Lobby=lobby,Tree=tree,Ground=ground,**{f"Shop{i}":(lambda i=i:shop(i)) for i in range(6)})
def main(out):
    import os; from cars import CARS
    os.makedirs(out,exist_ok=True); inf={}
    for n,f in ALL.items(): inf[n]=f().write(f"{out}/SM_{n}.obj","SM_"+n)
    for i,c in enumerate(CARS): inf[f"Car{i}"]=c.write(f"{out}/SM_Car{i}.obj",f"SM_Car{i}")
    palette(out+"/T_Palette.png")
    P=oval(RAD); pts=[]
    for i in range(24): # gleichmaessig verteilte Punkte
        L=[math.dist(P[k],P[(k+1)%len(P)]) for k in range(len(P))]; t=sum(L)*i/24
        for k,l in enumerate(L):
            if t<=l: f=t/l; a,b=P[k],P[(k+1)%len(P)]; pts.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)); break
            t-=l
    json.dump(dict(gar=GAR,btn=BTN,bay=BAY,cash=CASH,drop=DROP,offer=OFFER,track=pts,slots={k:v[0] for k,v in inf.items()},Stalls=STALLS,BestButton=[*BEST,100],BestSign=list(BESTSIGN),ParkButton=[*PARKBTN,100],ParkSign=list(PARKSIGN),ParkingSign=list(PARKING)),open(out+"/layout.json","w"))
    print(inf)
if __name__=="__main__": main("out")
