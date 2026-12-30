# Alle Bauteile der Welt. Platz-Koordinaten: x = weg von der Mitte (0..7600), y = rechts (-3000..3000), z = 0 Boden.
# Look: sonnige Rennstrecke am Hafen (Kran, Container, Palmen, Wimpel). Ebenen am Boden: Platten -2, Asphalt 0, Farbe 2, nie naeher als 2 cm.
from geo import *
import json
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
def container():
    # 440 x 230 x 230, Ursprung unten Mitte. Lack = Seltenheit, Streifen = Serie
    m=M(); P="Paint"; T="Trim"; m.frus(0,0,8,424,212,424,212,216,"white",slot=P)
    for s in(-1,1):
        wave(m,0,s*106,22,396,190,s,"white",0,8,7,P); m.box(0,s*113,84,300,8,64,"white",slot=T)
        for e in(-1,1): m.box(e*209,s*104,0,22,22,230,"ink")
        m.box(0,s*106,2,396,16,18,"ink"); m.box(0,s*106,210,396,16,16,"ink")
    for e in(-1,1): m.box(e*211,0,3,14,186,16,"ink"); m.box(e*211,0,209,14,186,16,"ink")
    wave(m,-212,0,20,186,188,1,"white",90,4,6,P)
    for y in(-48,48): m.rbox(216,y,22,8,88,184,"white",4,slot=P); [m.lathe(222,y+q*20,26,[(4,0),(4,176)],"steel",6) for q in(-1,1)]; m.box(224,y,100,8,54,10,"steel")
    m.rbox(0,0,222,240,190,6,"white",3,slot=T,bottom=False); return m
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
    m.box(0,284,575,620,50,96,"ink")
    for k in range(5): m.cyl(-240+k*120,254,623,38,6,"Lred","y",12)
    return m
# ---- Stadt an der Rennstrecke. Vorderseite -y, hoechstens 1500 breit, ein grosses Zeichen je Haus
def awning(m,x0,x1,z,a="white",b="red",d=140,n=6,y=-8):
    for j in range(n):
        p,q=x0+j*(x1-x0)/n,x0+(j+1)*(x1-x0)/n; A=[(p,y,z),(q,y,z),(q,y-d,z-55),(p,y-d,z-55)]; B=[(x,yy,zz-14) for x,yy,zz in A]
        m.hull([A,B]+[[A[i],A[(i+1)%4],B[(i+1)%4],B[i]] for i in range(4)],a if j%2 else b)
def win(m,x,z,w,h,y=0,frame="white"): m.box(x,y-3,z-8,w+18,10,h+16,frame); m.box(x,y-7,z,w,10,h,"glass")
def base(m,w,d=900,c="concrete"): m.box(0,(d-28)/2,-60,w+40,d+68,64,c)
def shop(i):
    m=M(150); R=lambda x,z,w,h,c:m.box(x,-5,z,w,12,h,c)
    if i==0: # Reifendienst
        base(m,1400); m.box(0,450,4,1400,900,430,"navy2"); m.box(0,450,434,1440,940,40,"yellow"); m.box(0,-8,330,1394,20,70,"white")
        for x in(-440,30):
            R(x,4,380,290,"ink"); m.box(x,-10,4,350,14,276,"steel"); [m.box(x,-16,40+k*60,340,8,10,"concrete") for k in range(4)]
        win(m,460,90,320,200); m.cyl(0,340,780,320,220,"rubber","y",28); m.cyl(0,332,780,205,8,"white","y",24); m.cyl(0,320,780,60,14,"gold","y",16); m.box(0,450,474,520,300,40,"white")
        for k in range(5): a=2*math.pi*k/5+math.pi/2; m.face([(d*math.cos(a+e),326,780+d*math.sin(a+e)) for d,e in((40,-.8),(190,-.2),(190,.2),(40,.8))],"red",(0,-1,0))
        m.cyl(0,560,780,205,8,"white","y",24)
        for x in(-660,660): m.cyl(x*.97,-10,4,42,120,"rubber",n=10)
    if i==1: # Hochhaus mit Balkonen
        base(m,1100); m.box(0,450,3,1100,900,420,"cream"); m.box(0,450,424,1140,940,36,"white"); m.box(0,470,460,1000,820,1300,"sky"); m.box(0,470,1760,1060,880,40,"white")
        for x in(-350,0,350): win(m,x,80,250,230); awning(m,x-150,x+150,392,"white","orange",110,4)
        for f in range(5):
            z=520+f*245; m.box(0,20,z-30,1010,150,18,"white"); m.box(0,-52,z-12,1010,8,62,"orange" if f%2 else "yellow")
            for x in(-330,0,330): m.box(x,57,z,210,10,170,"glass")
        m.cyl(200,470,1800,30,60,"steel",n=6); m.cyl(200,470,1860,170,220,"red",n=18); m.cyl(200,470,2080,190,120,"white",n=18,r2=20); m.box(-250,520,1800,240,200,110,"steel")
    if i==2: # Cafe mit Riesentasse
        base(m,1200); m.box(0,450,4,1200,900,440,"teal"); m.box(0,450,444,1240,940,40,"white"); m.box(0,-6,4,1196,14,60,"white")
        win(m,-360,90,360,210); win(m,360,90,360,210); R(0,4,220,300,"white"); m.box(0,-11,4,170,12,270,"glass"); awning(m,-580,580,410,"white","teal",150,9)
        m.cyl(0,430,484,330,26,"white",n=24); m.cyl(0,430,510,150,60,"white",n=22,r2=230); m.cyl(0,430,570,230,240,"white",n=22,r2=260); m.cyl(0,430,650,243,70,"red",n=22,r2=252.5); m.disc(0,430,814,225,"brown",14)
        for a,b in(((225,430,760),(390,430,730)),((390,430,740),(390,430,600)),((390,430,610),(230,430,590))): m.beam(a,b,50,46,"white")
        for x,h in((-80,150),(60,210)): m.beam((x,430,850),(x+50,430,850+h*.5),34,34,"concrete"); m.beam((x+50,430,850+h*.5),(x,430,850+h),30,30,"concrete")
    if i==3: # Tankstelle mit Riesenkanister
        base(m,1450); m.box(0,740,4,1400,320,360,"white"); m.box(0,740,364,1430,350,30,"red")
        for x in(-440,0,440): win(m,x,80,330,200,580)
        m.box(0,180,440,1450,560,70,"white"); m.box(0,180,456,1462,572,34,"red")
        for x in(-560,560): m.box(x,180,4,60,60,440,"steel"); m.box(x,180,4,80,80,60,"yellow")
        for x in(-250,250): m.box(x,180,4,260,120,14,"concrete"); m.box(x,180,18,110,70,180,"red"); m.box(x,180,198,120,80,24,"white"); [m.box(x,180+s*36,130,80,6,44,"glass") for s in(-1,1)]
        m.box(0,700,394,460,220,470,"red"); m.box(0,700,864,340,180,40,"red"); m.box(0,588,460,330,12,330,"rust"); m.beam((-150,580,480),(150,580,770),12,40,"yellow"); m.beam((150,579,480),(-150,579,770),10,40,"yellow")
        for x in(-110,110): m.box(x,700,904,30,60,70,"ink")
        m.box(0,700,960,260,62,30,"ink"); m.beam((190,700,890),(330,700,1010),70,70,"yellow")
    if i==4: # Hafenhalle mit Saegezahndach und Kranarm
        base(m,1500); m.box(0,450,4,1500,900,480,"rust"); m.box(0,450,484,1530,930,24,"white")
        for k in(-1,0,1):
            F=[(k*500-245,508),(k*500-245,760),(k*500+245,560),(k*500+245,508)]; a=[(x,10,z) for x,z in F]; b=[(x,890,z) for x,z in F]; m.hull([a,b]+[[a[j],a[(j+1)%4],b[(j+1)%4],b[j]] for j in range(4)],"rust",cols={2:"glass",3:"white",0:"rust"}); m.box(k*500-60,4,560,150,14,70,"glass")
        R(-330,4,620,400,"white"); m.box(-330,-10,4,580,14,380,"navy2")
        for k in range(4): m.box(-330-218+k*145,-16,10,60,8,360,"blue")
        win(m,350,120,480,180); [m.box(350+x,-14,123,10,6,174,"white") for x in(-120,0,120)]
        for k in range(12): m.box(-720+k*131,-8,440,131,16,30,"yellow" if k%2 else "ink")
        m.box(560,300,500,90,90,768,"yellow"); m.beam((620,300,1230),(-330,300,1290),60,60,"yellow"); m.beam((560,300,1390),(-250,300,1300),16,16,"ink"); m.box(560,300,1268,60,60,130,"yellow"); m.box(660,300,1190,130,110,110,"red"); m.box(-250,300,1030,10,10,240,"ink")
        crate(m,-250,300,800,0,"teal")
    if i==5: # Lackiererei mit umgekippter Dose
        base(m,1250); m.box(0,450,4,1250,900,520,"purple"); m.box(0,450,524,1290,940,40,"white")
        R(-300,4,480,360,"white"); m.box(-300,-10,4,440,14,340,"ink"); [m.box(-300,-16,50+k*70,430,8,14,"steel") for k in range(4)]
        win(m,330,110,420,220)
        for k,c in enumerate(("red","orange","yellow","green","sky")): m.box(-520+k*260,-6,430,200,14,70,c)
        m.cyl(-60,560,740,170,480,"white","x",22); m.cyl(-10,560,740,178,300,"pink","x",22); m.cyl(420,560,740,184,20,"steel","x",22); m.cyl(-70,560,740,184,20,"steel","x",22); m.cyl(438,560,740,150,6,"pink","x",22)
        m.box(130,560,558,420,200,32,"ink")
        # Farbe laeuft ueber die Fassade
        m.box(520,280,564,190,600,16,"pink")
        for x,w,h in((460,70,250),(525,60,330),(590,60,180)): m.box(x,-23,580-h,w,12,h,"pink"); 
        m.box(525,-14,560,190,30,20,"pink")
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
ALL=dict(PlotFloor=floor,PlotBuild=build,Parking=parking,Stand=stand,Container=container,Lock=lock,Lever=lever,Convoy=convoy,Light=light,Plaza=plaza,Strip=strip,Lobby=lobby,Tree=tree,Ground=ground,**{f"Shop{i}":(lambda i=i:shop(i)) for i in range(6)})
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
