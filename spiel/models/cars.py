# Zehn eigene Autos. Nur die Namen sind Witze; Formen allgemein gehalten, ohne Logos und Erkennungszeichen.
# Karosserie: runde Querschnitte entlang x mit echten Radausschnitten, abgerundete Enden, gewoelbte Kabine. Weiche Normalen macht geo.smooth.
from geo import *
P="Paint"; INS=11.5; ZB=24; US=(0,.24,.55,.6,1)
def mono(S,x):
    # glatte Kurve durch die Stuetzstellen ohne Ueberschwingen (monoton kubisch)
    n=len(S)
    if x<=S[0][0]: return S[0]
    if x>=S[-1][0]: return S[-1]
    i=next(k for k in range(n-1) if x<=S[k+1][0]+1e-9); h=S[i+1][0]-S[i][0]; t=(x-S[i][0])/h; o=[x]
    for c in range(1,len(S[0])):
        d=lambda k:(S[k+1][c]-S[k][c])/(S[k+1][0]-S[k][0])
        def m(k):
            if k==0: return d(0)
            if k==n-1: return d(n-2)
            a,b=d(k-1),d(k); return 0 if a*b<=0 else 2*a*b/(a+b)
        o.append(S[i][c]*(2*t**3-3*t*t+1)+m(i)*h*(t**3-2*t*t+t)+S[i+1][c]*(3*t*t-2*t**3)+m(i+1)*h*(t**3-t*t))
    return tuple(o)
SH=[(-.5,.885),(0,.89),(.24,.925),(.55,1.0),(.6,1.0),(1,.935),(2,.935)]
smax=lambda a,b,k=5:max(a,b)+k*math.log(1+math.exp(-abs(a-b)/k))-0
class Body:
    # Masse der Karosserie: Y(x,z) = halbe Breite, Z(x,y) = Hoehe der Oberseite, E(...) = Rundung der Enden
    def __init__(s,L,W,st,wb,r,taper,crown,swell,nose,tail):
        s.h=L/2; s.w=W/2; s.S=[(x*s.h,a,b,k) for x,a,b,k in st]; s.r=r; s.R=r+6; s.c=wb/2; s.taper=taper; s.crown=crown; s.sw=swell; s.nose=nose; s.tail=tail; s.y0=s.w-swell
    def base(s,x):
        _,zs,zt,k=mono(s.S,x)
        for c in(-s.c,s.c):
            d=abs(x-c); q=s.R+9
            if d<q+12: zs=smax(zs,s.r+math.sqrt(max(0,q*q-d*d)),4)
        return zs,max(zt,zs+1.5),zt,k
    def swell(s,x): return sum(s.sw*math.exp(-((x-c)/(s.R*1.1))**2) for c in(-s.c,s.c))
    def Y(s,x,z):
        zs,_,_,k=s.base(x); return s.y0*k*mono(SH,(z-ZB)/(zs-ZB))[1]+s.swell(x)
    def sec(s,x,zb=ZB,inset=0):
        # halber Querschnitt von unten nach oben, 8 Punkte
        zs,ze,zt,k=s.base(x); o=[]
        for u in US: z=max(zb,ZB+(zs-ZB)*u); o.append((s.Y(x,z),z))
        yt=s.y0*k*s.taper+s.swell(x)*.6; a=o[-1]; yt=min(yt,a[0]-7); [o.append((yt+(a[0]-yt)*math.cos(q),zs+(ze-zs)*math.sin(q))) for q in(.52,1.05)]; o.append((yt,ze)); zc=min(ze,zt)+s.crown+1; o.append((yt*.6,ze+(zc-ze)*.22)); o.append((yt*.5,ze+(zc-ze)*.92)); o.append((0,zc))
        if inset:
            lim=.16*(zs-zb)
            f=(.55,.2,0,-.05,-.4,-.5,-.57,-.62,-.62,-.62,-.62); o=[(max(0,y-inset*min(1,y/18)),z+min(lim,inset*q)) for (y,z),q in zip(o,f)]
        return o
    def Z(s,x,y):
        p=s.sec(x)[4:]; y=abs(y)
        for a,b in zip(p,p[1:]):
            if b[0]<=y<=a[0]: return a[1]+(b[1]-a[1])*(a[0]-y)/max(1e-6,a[0]-b[0])
        return p[0][1]
    def E(s,x,y,z):
        g=1 if x>0 else -1; x0=s.c+s.R+1; t=(abs(x)-x0)/(s.h-x0)
        if t<=0: return (x,y,z)
        e=t*t*(3-2*t); bow,lean=s.nose if g>0 else s.tail; q=max(0,min(1,(z-ZB)/45))
        return (x-g*e*(bow*(y/s.w)**2+lean*q*q),y,z)
    def ends(s,g):
        # Stationen eines Endes von innen nach aussen: (x, Einzug)
        a=s.c+s.R; n=max(1,round((s.h-17-a)/30)); return [(g*(a+(s.h-17-a)*i/n),0) for i in range(n)]+[(g*(s.h-d),i) for d,i in((17,0),(9,1.3),(3.2,5),(0,INS))]
    def xf(s,g,y,z,off=0):
        # Punkt der Vorder- (g=1) oder Rueckseite an der Stelle y,z
        prev=None
        for x,i in reversed(s.ends(g)):
            q=s.sec(x,ZB,i); zz=max(q[0][1],min(q[4][1],z))
            for a,b in zip(q[:4],q[1:5]):
                if a[1]<=zz<=b[1]+1e-6: ys=a[0]+(b[0]-a[0])*(zz-a[1])/max(1e-6,b[1]-a[1]); break
            if abs(y)<=ys:
                if prev: t=(abs(y)-prev[1])/max(1e-6,ys-prev[1]); x=prev[0]+(x-prev[0])*t
                p=s.E(x,y,z); return (p[0]+g*off,y,z)
            prev=(x,ys)
        p=s.E(x,y,z); return (p[0],y+math.copysign(off,y),z)
def wheel(m,x,s,y,r,rim,n,kind="i",N=20):
    # y = Aussenseite des Reifens, s = Seite. Reifen mit runder Schulter, vertiefte Felge, plastische Speichen
    Y=lambda d:y+s*d; A=[2*math.pi*i/N for i in range(N)]; pt=lambda a,q,d:(x+q*math.cos(a),Y(d),r+q*math.sin(a)); q0=r*.77
    prof=[(q0-3,-10,None),(q0-2,-1.2,"dark"),(q0+1.4,.5,rim),(r-2.4,.2,"tread"),(r,-3,"black"),(r,-25,"black")]
    for (ra,da,_),(rb,db,c) in zip(prof,prof[1:]):
        for i in range(N):
            a,b=A[i],A[(i+1)%N]; e=a+math.pi/N; o=(math.cos(e)*(da-db),s*(rb-ra),math.sin(e)*(da-db)); m.quad(pt(a,ra,da),pt(b,ra,da),pt(b,rb,db),pt(a,rb,db),c,o)
    m.face([pt(a,q0-2.8,-10) for a in A[::2]],"black",(0,s,0)); m.face([pt(a,r*.52,-9) for a in A[::2]],"concrete",(0,s,0))
    m.face([pt(math.radians(q),k*r,-6.5) for k,L in((.68,(20,45,70,95)),(.36,(95,70,45,20))) for q in L],"red",(0,s,0))
    for k in range(n):
        a=2*math.pi*k/n+.3; U=(math.cos(a),math.sin(a)); V=(-U[1],U[0]); g=lambda u,v,d:(x+U[0]*u+V[0]*v,Y(d),r+U[1]*u+V[1]*v)
        wi=r*(.13 if kind=="i" else .1)*min(1,6/n+.15); wo=r*(.1 if kind=="i" else .065)*min(1.3,7/n)
        for v0,v1 in(((0,0),) if kind=="i" else ((-.6,-2.1),(.6,2.1))):
            c0,c1=v0*wi,v1*wo; T=[(r*.1,c0-wi),(r*.1,c0+wi),(q0-1.5,c1+wo),(q0-1.5,c1-wo)]; P_=[g(u,v,(1.6,1.6,-.4,-.4)[q]) for q,(u,v) in enumerate(T)]; K=[g(u,v,-6) for u,v in T]; m.quad(*P_,rim,(0,s,0))
            for p,q,sg in((0,3,-1),(1,2,1)): m.quad(P_[p],P_[q],K[q],K[p],"steel" if rim=="white" else "dark",(V[0]*sg,0,V[1]*sg))
    # Scheibe vor den Speichen: nur beim Fahren sichtbar, das Material malt darauf die drehenden Speichen (geht auch im Performance-Modus)
    i0=len(m.t); m.face([pt(a,q0+.3,2.2) for a in A],rim,(0,s,0)); m.t[i0:]=[t[:5]+("Disc",(q0+.3,1 if n==5 else 2 if n<8 else 3)) for t in m.t[i0:]]
    for i in range(6): a,b=2*math.pi*i/6,2*math.pi*(i+1)/6; m.quad(pt(a,r*.21,1.8),pt(b,r*.21,1.8),pt(b,r*.1,4),pt(a,r*.1,4),"dark",(0,s,0))
    m.face([pt(2*math.pi*i/6,r*.1,4) for i in range(6)],rim,(0,s,0))
KY,KZ,Z0=1.07,.91,1.9  # Haltung: breiter und flacher, die Raeder bleiben rund
def car(L,W,st,cab,wb,r=35,rim="steel",spokes=5,flare=None,skirt="dark",extra=(),taper=.84,crown=3.5,nose=(13,5),tail=(9,4),kind="i",cp=-.8,bow=5,trim="black",roof=None,no=None):
    # st: [(x -1..1, Schulterhoehe, Hoehe Mitte, Breitenfaktor)] von hinten nach vorn
    m=M(); WH=[]; B=Body(L,W,st,wb,r,taper,crown,8 if flare=="paint" else 4,nose,tail); R=B.R; c=B.c
    NA=10; ar=lambda c0:[(c0-R,ZB,0)]+[(c0-R*math.cos(math.pi*k/NA),r+R*math.sin(math.pi*k/NA),0) for k in range(NA+1)]+[(c0+R,ZB,0)]
    nm=max(3,round((2*c-2*R)/50)); mid=[(-c+R+(2*c-2*R)*i/nm,ZB,0) for i in range(nm+1)]
    parts=[[(x,ZB,i) for x,i in reversed(B.ends(-1))],ar(-c),mid,ar(c),[(x,ZB,i) for x,i in B.ends(1)]]
    for pi,pa in enumerate(parts):
        G=[]
        for x,zb,i in pa: G.append([(x,y,z) for y,z in B.sec(x,zb,i)])
        for A,D in zip(G,G[1:]):
            for j in range(10):
                for s in(1,-1):
                    q=[B.E(p[0],s*p[1],p[2]) for p in(A[j],D[j],D[j+1],A[j+1])]; dx=D[j][0]-A[j][0]; o=((A[j][2]-D[j][2])*(j>4)+(A[j][1]-D[j][1])*(j<=4),dx*s*(1 if j<5 else .7 if j<6 else .35 if j<7 else .05),0 if j<4 else dx); m.quad(*q,"white",o,P)
            a,b=[B.E(p[0],p[1],p[2]) for p in(A[0],D[0])]
            if pi%2==0: m.quad(a,b,(b[0],-b[1],b[2]),(a[0],-a[1],a[2]),"black",(0,0,-1))
        if pi in(0,4):
            # Abschluss vorn und hinten, gewoelbt
            g=1 if pi==4 else -1; F=G[-1] if g>0 else G[0]; f=(-1,-.5,.5,1)
            for j in range(10):
                for a,b in zip(f,f[1:]): p,q=F[j],F[j+1]; m.quad(*[B.E(v[0],v[1]*t,v[2]) for v,t in((p,a),(p,b),(q,b),(q,a))],"white",(g,0,.05),P)
        if pi%2:
            c0=c if pi==3 else -c
            for s in(1,-1):
                yi=s*(B.w*.73)
                for A,D in zip(G,G[1:]):
                    a,b=A[0],D[0]; e=((a[0]+b[0])/2-c0,0,(a[2]+b[2])/2-r); m.quad((a[0],s*a[1],a[2]),(b[0],s*b[1],b[2]),(b[0],yi,b[2]),(a[0],yi,a[2]),"black",(-e[0],0,-e[2]))
                m.face([(q[0][0],yi,q[0][2]) for q in G],"black",(0,s,0))
                yw=max(B.Y(x,r+R*.7) for x in(c0-R*.7,c0,c0+R*.7)); i0=len(m.t); wheel(m,c0,s,s*(yw-2),r,rim,spokes,kind); WH.append((i0,len(m.t),s*(yw-2)*(KY-1)))
                if flare and flare!="paint":
                    # angesetzte Kotfluegelverbreiterung
                    O=[]
                    for k in range(NA+1):
                        t=math.pi*k/NA; u=lambda q,y:(c0-q*math.cos(t),s*y,r+q*math.sin(t)); y=B.Y(c0-R*math.cos(t),r+R*math.sin(t)); O.append((u(R-1,y-6),u(R-.5,y+4.5),u(R+4,y+4.5),u(R+10,y-1),(-math.cos(t),math.sin(t))))
                    for A,D in zip(O,O[1:]):
                        n=A[4]; m.quad(A[1],D[1],D[2],A[2],flare,(0,s,0)); m.quad(A[2],D[2],D[3],A[3],flare,(n[0],s,n[1]))
    # Kabine als gewoelbte Haube: Glas, Holme und Dach in einer Flaeche
    x0,x1,x2,x3=[v*B.h for v in cab[:4]]; z1=cab[4]; a,b=B.w*taper*.975,B.w*.665; bm=.02
    col=[(-1.05,0),(-1.03,.42),(-1,.74),(-.96,.9),(-.88,.98),(cp,1),(bm-.045,1.015),(bm+.045,1.015),(.88,.99),(.955,.93),(1,.8),(1.045,.43),(1.06,0)]
    gl=lambda j:"glass" if j in(0,1,5,7,10,11) else "black" if j==6 else None
    def pt(j,v,dz=0,ins=0):
        px,q=col[j]; t=(px+1)/2; X0=x0+(x3-x0)*t; X1=x1+(x2-x1)*t; k=4*v*(1-v)*bow; y0,y1=a*q,b*q; x=X0+(X1-X0)*v+k*px*(1-.5*q); y=y0+(y1-y0)*v+k*.75*q
        cx=(x1+x2)/2; zb=B.Z(max(-B.h+2,min(B.h-2,X0)),y0)-3; z=zb+(z1-zb)*v+dz
        if ins: ix=min(ins,(x2-x1)*.3); x=x+(ix if x<cx else -ix)*min(1,abs(x-cx)/20)*(.5+.5*min(1,abs(px))); y=max(0,y-ins*(q>0)) if q else 0
        return (x,y,z)
    LV=[(0,0,0),(.32,0,0),(.64,0,0),(.92,0,0),(1,.4,.7),(1,2.7,3.2),(1,5.2,9),(1,7,25)]
    G=[[pt(j,*l) for j in range(13)] for l in LV]; mc=((x0+x3)/2,0,z1-60)
    for k,(A,D) in enumerate(zip(G,G[1:])):
        for j in range(12):
            for s in(1,-1):
                q=[(p[0],s*p[1],p[2]) for p in(A[j],A[j+1],D[j+1],D[j])]; mm=[sum(p[i] for p in q)/4 for i in range(3)]; o=(mm[0]-(x1+x2)/2,mm[1]*2,mm[2]-z1+(20 if k<4 else 120)); g=gl(j) if k<3 else None
                m.quad(*q,g or "white",o,"Pal" if g else P)
    T=G[-1]
    for j in range(12): m.quad(T[j],T[j+1],(T[j+1][0],-T[j+1][1],T[j+1][2]),(T[j][0],-T[j][1],T[j][2]),roof or "white",(0,0,1),"Pal" if roof else P)
    def on(j,k,u,v,s,d): # Punkt auf der Scheibe zwischen den Spalten j und k, d = Abstand davor
        a_,b_=pt(j,v),pt(k,v); e=pt(j,v+.05); p=[x+(y-x)*u for x,y in zip(a_,b_)]; n=unit(cross(sub(b_,a_),sub(e,a_))) or (0,0,1); w=(p[0]-(x1+x2)/2,p[1]*2,20); n=n if dot(n,w)>0 else tuple(-q for q in n); return (p[0]+n[0]*d,s*(p[1]+n[1]*d),p[2]+n[2]*d)
    for s in(1,-1):
        for j in range(12): # Leiste am Fuss der Scheiben
            q=[on(j,j+1,u,v,s,1.1) for u,v in((0,.02),(1,.02),(1,.1),(0,.1))]; m.quad(*q,trim,(q[0][0]-(x1+x2)/2,q[0][1]*2,20))
        for j,k,us in((5,6,((.32,.52),(.6,.68))),(7,8,((.22,.42),(.5,.58)))): # Seitenscheiben
            for u0,u1 in us: [m.quad(*[on(j,k,u+(v-.1)*.26,v,s,.8) for u,v in((u0,va),(u1,va),(u1,vb),(u0,vb))],"plate2",(0,s,.2)) for va,vb in((.14,.32),(.32,.64),(.64,.86))]
    def ws(f,v,d=.7,J=(12,11,10)): f_=abs(f); return on(J[0],J[1],f_*2,v,1 if f>=0 else -1,d) if f_<=.5 else on(J[1],J[2],f_*2-1,v,1 if f>=0 else -1,d)
    for f0,f1 in((.05,.24),(.3,.36)): # Frontscheibe: schraege Spiegelung, bleibt auf einer Haelfte
        [m.quad(ws(f0+va*.2,va),ws(f1+va*.2,va),ws(f1+vb*.2,vb),ws(f0+vb*.2,vb),"plate2",(1,0,.6)) for va,vb in((.13,.32),(.32,.64))]
    X=dict(m=m,S0=B.sec(B.h,ZB,INS)[4][1]-3,B=B,h=B.h,w=B.w,z1=z1+7,cab=(x0,x1,x2,x3,z1),T=T,pt=pt)
    for s in(-1,1):
        # Spiegel, Tuerfugen, Griff, Schweller
        xm=x3-20; ym=B.Y(xm,B.base(xm)[0]); zm=B.base(xm)[0]+4; L_=[[(xm+dx,s*(ym+7+dy*k*8.5),zm+7+dz*k*6.5) for dy,dz in((-1,-.45),(-1,.45),(-.5,1),(.55,1),(1,.35),(1,-.35),(.5,-1),(-.5,-1))] for dx,k in((-6,.92),(1,1),(7,.5))]; m.rings(L_,"white",P,top="white",bot="white")
        for xd in((x0+x3)/2-8+(x3-x0)*bm,x3-14):
            zs=B.base(xd)[0]; Zs=[32]+[ZB+(zs-ZB)*u for u in(.4,.55,.6,.8,.95)]+[zs+1]
            for p,q in zip(Zs,Zs[1:]): m.quad(*[(xd+e,s*(B.Y(xd,min(z,zs))+1),z) for e,z in((-.9,p),(.9,p),(.9,q),(-.9,q))],"ink",(0,s,0))
        xg=(x0+x3)/2+8; zs=B.base(xg)[0]-12; m.box(xg,s*(B.Y(xg,zs)+.6),zs,17,3,3.4,"ink",bottom=False)
        if skirt:
            xa,xb=-c+R+3,c-R-3; xs=[xa+(xb-xa)*i/3 for i in range(4)]; K=[[(x,s*(B.Y(x,26)-5),14),(x,s*(B.Y(x,26)+2.5),15),(x,s*(B.Y(x,26)+3.5),26),(x,s*(B.Y(x,34)-.5),32)] for x in xs]
            for A,D in zip(K,K[1:]):
                for j,o in((0,(0,.2*s,-1)),(1,(0,s,0)),(2,(0,s,.8))): m.quad(A[j],D[j],D[j+1],A[j+1],skirt,o)
            for A,o in((K[0],-1),(K[-1],1)): m.face(A,skirt,(o,0,0))
    for f in extra: f(X)
    # Fugen von Haube und Kofferraum
    lo=max(cab[3]+.05,(x3+10)/B.h)
    for a_,b_ in((lo,.86),(-.9,cab[0]-.04)):
        if (b_-a_)*B.h>24:
            stripes(a_,b_,B.w*.6,.9,"ink")(X); xx=(b_ if a_>0 else a_)*B.h; q=[(lambda y:B.E(xx+e,y,B.Z(xx,y)+1.2))(B.w*.6*t) for e in(-.9,.9) for t in(-1,-.5,.5,1)]
            for i in range(3): m.quad(q[i],q[i+1],q[i+5],q[i+4],"ink",(0,0,1))
    if no is not None: # Startnummer auf der Tuer
        for s in(-1,1):
            xn=(x0+x3)/2+17; yn=max(B.Y(xn+dx,50+dz) for dx in(-11,11) for dz in(-11,0,11)); m.lathe(xn,s*(yn-3),50,[(14.5,0),(14.5,3.6)],"ink",14,"y" ,top=False) if 0 else None
            for q,d,c_ in((15,.5,"ink"),(13,1.0,"white")): m.face([(xn+q*math.cos(t),s*(yn+d),50+q*math.sin(t)) for t in(2*math.pi*i/16 for i in range(16))],c_,(0,s,0))
            m.text(str(no),(xn,s*(yn+1.6),50),(s,0,0),(0,0,1),15,"ink",3.4,(0,s,0))
    # Haltung: Karosserie breiter und flacher, Raeder nur nach aussen schieben
    o=[]
    for i,(a,b,c_,n,cc,sl,*ex_) in enumerate(m.t):
        w=next((d for i0,i1,d in WH if i0<=i<i1),None)
        if w is not None:
            k=lambda p:(p[0],p[1]+w,p[2])
            if sl=="Disc": x_=min((-c,c),key=lambda v:abs(sum(p[0] for p in(a,b,c_))/3-v)); q_,f_=ex_[0]; o.append((k(a),k(b),k(c_),n,cc,"Wheel",tuple(((p[0]-x_)*46/q_,(p[2]-r)*46/q_,f_) for p in(a,b,c_)))); continue
            if sl=="Pal" and not(cc in("concrete","red") or (cc=="black" and abs(n[1])>.99)): x_=min((-c,c),key=lambda v:abs(a[0]-v)); o.append((k(a),k(b),k(c_),n,cc,"Wheel",tuple((p[0]-x_,p[2]-r) for p in(a,b,c_)))); continue
        else: k=lambda p:(p[0],p[1]*KY,p[2]*KZ+Z0); n=unit((n[0],n[1]/KY,n[2]/KZ))
        o.append((k(a),k(b),k(c_),n,cc,sl))
    m.t=o; return m
# ---- Anbauteile. Alle bekommen dieselben Masse (X)
def path(X,g,z,wrap):
    # Umriss der Stossstange in der Hoehe z: von einer Seite um das Ende herum zur anderen, dazu die Aussenrichtung
    B=X["B"]; q=[]
    for x,i in B.ends(g):
        if abs(x)<B.c+B.R+wrap[0]: continue
        s=B.sec(x,ZB,i); zz=max(s[0][1],z); y=s[0][0]
        for a,b in zip(s[:4],s[1:5]):
            if a[1]<=zz<=b[1]: y=a[0]+(b[0]-a[0])*(zz-a[1])/(b[1]-a[1])
        q.append(B.E(x,y,z)[:2])
    ye=q[-1][1]; q+=[B.E(g*B.h,ye*t,z)[:2] for t in(.6,.25)]
    q=q+[(x,-y) for x,y in q[::-1]]; N=[]
    for i in range(len(q)):
        a,b=q[max(0,i-1)],q[min(len(q)-1,i+1)]; d=unit((b[0]-a[0],b[1]-a[1],0)); n=(d[1],-d[0]) if (d[1]*g>0 or (abs(d[1])<1e-3 and d[0]*q[i][1]<0)) else (-d[1],d[0]); N.append(n if n[0]*g+n[1]*q[i][1]/B.w>=0 else (-n[0],-n[1]))
    return q,N
def sweep(X,g,prof,c,slot="Pal",wrap=(2,)):
    # Profil [(Abstand nach aussen, z)] entlang des Umrisses
    m=X["m"]; zm=sum(p[1] for p in prof)/len(prof); q,N=path(X,g,zm,wrap); R=[[(p[0]+n[0]*o,p[1]+n[1]*o,z) for o,z in prof] for p,n in zip(q,N)]
    for A,D,n in zip(R,R[1:],N):
        for j in range(len(prof)-1):
            (o0,z0),(o1,z1)=prof[j],prof[j+1]; m.quad(A[j],D[j],D[j+1],A[j+1],c,(n[0]*(z1-z0),n[1]*(z1-z0),o0-o1),slot)
    for A,s in((R[0],1),(R[-1],-1)): m.face(A,c,(-g,s*.01,0),slot)
def bump(c="dark",z=18,h=17,out=6,back=True,slot="Pal"):
    return lambda X:[sweep(X,g,[(-4,z),(out-.5,z+1.5),(out,z+h-3),(-4,z+h)],c,slot) for g in((1,-1) if back else (1,))]
def lip(c="dark",out=12,top=27): return lambda X:sweep(X,1,[(-6,14),(out*.7,12.5),(out*.7,15.5),(-3,19),(-6,top)] if top>20 else [(-6,13),(out*.7,11.5),(out*.7,14.5),(-6,top)],c,wrap=(6,))
def patch(X,g,pts,off,c,rim=0,dome=0):
    # Umriss [(y,z)] auf die Vorder- oder Rueckseite gelegt, off = Abstand, rim = sichtbare Dicke
    B,m=X["B"],X["m"]; F=[B.xf(g,y,z,off) for y,z in pts]; n=len(F); y0,z0=sum(p[0] for p in pts)/n,sum(p[1] for p in pts)/n; C=B.xf(g,y0,z0,off+dome); C=(C[0],C[1],C[2])
    if g*C[0]<g*sum(f[0] for f in F)/n: C=(sum(f[0] for f in F)/n+g*dome,y0,z0)
    for i in range(n):
        a,b=F[i],F[(i+1)%n]; m.quad(a,b,C,C,c,(g,0,0))
        if rim: k=lambda p:(p[0]-g*rim,p[1],p[2]); m.quad(a,b,k(b),k(a),c,(0,(a[1]+b[1])/2-y0,(a[2]+b[2])/2-z0))
def panel(X,g,b,z,h,off,c,rim=4,nc=4,r=3):
    # breites Feld ueber die Mitte (Grill, Heckblende), folgt der Woelbung
    B,m=X["B"],X["m"]; ys=[-b+2*b*i/nc for i in range(nc+1)]; T=[]
    for i,y in enumerate(ys): e=r if i in(0,nc) else 0; T.append((B.xf(g,y,z+e,off),B.xf(g,y,z+h-e,off)))
    k=lambda p:(p[0]-g*rim,p[1],p[2])
    if not rim: [m.quad(A[0],D[0],D[1],A[1],c,(g,0,0)) for A,D in zip(T,T[1:])]; return
    for A,D in zip(T,T[1:]): m.quad(A[0],D[0],D[1],A[1],c,(g,0,0)); m.quad(A[1],D[1],k(D[1]),k(A[1]),c,(0,0,1)); m.quad(A[0],D[0],k(D[0]),k(A[0]),c,(0,0,-1))
    for A,s in((T[0],-1),(T[-1],1)): m.quad(A[0],A[1],k(A[1]),k(A[0]),c,(0,s,0))
def grille(z,h,k,c="black",bars=0,bc="steel"):
    def f(X):
        b=X["w"]*k; panel(X,1,b+2.5,z-2.5,h+5,1.7,"dark" if c=="black" else c); panel(X,1,b,z,h,2.7,c,0)
        for i in range(bars): panel(X,1,b-1,z+h*(i+1)/(bars+1)-1,2,3.8,bc,0,4,0)
    return f
def shape(kind,y,z,a,b,s):
    if kind=="round": return [(y+a/2*math.cos(t),z+a/2*math.sin(t)) for t in(2*math.pi*i/12 for i in range(12))]
    return [(y+u,z+v) for u,v in rr(a,b,min(a,b)*.27,1)]
def skin(X,x,y):
    # Hoehe der fertigen Karosserie an der Stelle x,y (senkrecht von oben)
    z=0
    for a,b,c,n,_,sl,*e_ in X["m"].t:
        if sl!=P or n[2]<.05 or not(min(a[0],b[0],c[0])<=x<=max(a[0],b[0],c[0])) or not(min(a[1],b[1],c[1])<=y<=max(a[1],b[1],c[1])): continue
        d=[(q[0]-p[0])*(y-p[1])-(q[1]-p[1])*(x-p[0]) for p,q in((a,b),(b,c),(c,a))]
        if min(d)>=-1e-6 or max(d)<=1e-6: z=max(z,a[2]-(n[0]*(x-a[0])+n[1]*(y-a[1]))/n[2])
    return z
def lights(kind,z,k=.62,a=16,b=12,n=1,rim="dark",c="Lwhite"):
    # kind rect | round | hood (liegt auf der Haube) | pop (aufgeklappt)
    def f(X):
        m,B=X["m"],X["B"]; w=X["w"]
        for s in(-1,1):
            for i in range(n):
                y=s*(w*k-i*(a+7))
                if kind=="round": [patch(X,1,shape(kind,y,z,a+u,b+u,s),d,cc,t,.6) for u,d,cc,t in((7,3.3,"steel",5),(2,4.7,"black",0),(-3,6.1,c,0))]
                if kind=="rect":
                    # schraeger Blick: innen tief, aussen hoch; schwarzes Gehaeuse, Lichtbraue und zwei Linsen
                    e=lambda f,d:[(y+s*u*f,z+v*f) for u,v in((-a*.56,-b*.62),(a*.3,-b*.42),(a*.52,b*.02),(a*.5,b*.72),(-a*.1,b*.4),(-a*.56,b*.02))]
                    patch(X,1,e(1.2,0),1.8,"black",4); patch(X,1,e(1.0,0),3.0,"plate",0)
                    patch(X,1,[(y+s*u,z+v) for u,v in((-a*.52,-b*.12),(a*.49,b*.4),(a*.48,b*.68),(-a*.1,b*.36),(-a*.54,0))],4.4,c,0)
                    for u,v in((-.27,-.27),(.12,-.12)): patch(X,1,shape("round",y+s*a*u,z+b*v-1,b*.42,b*.42,s),4.4,c,0,.6)
                if kind=="hood":
                    # Tropfenform auf der Schraege, dunkler Rand darunter; in Streifen, damit sie der Woelbung folgt
                    x1=B.xf(1,abs(y)+a*.35,X["S0"])[0]-9; x0=x1-b*1.15; NL=8; sh=[math.sin(math.pi*(.04+.9*j/NL))**.62 for j in range(NL+1)]; lo=[-.6*q-.08*j/NL for j,q in enumerate(sh)]; hi=[.6*q-.08*j/NL for j,q in enumerate(sh)]
                    for g_,up,cc in((1.2,1.6,"black"),(1,3.2,c)):
                        def q(j,v):
                            xx=x1-((1-j/NL-.5)*g_+.5)*(x1-x0); e=(lo[j]+(hi[j]-lo[j])*v-0)*g_*a*.8; yy=min(abs(y)+e,B.sec(xx)[5][0]); return (xx-4,s*yy,skin(X,xx-4,s*yy)+up)
                        for j in range(NL):
                            for v in(0,.34,.67): m.quad(q(j,v),q(j+1,v),q(j+1,v+.33),q(j,v+.33),cc,(0,0,1))
                if kind=="pop":
                    x=X["h"]-31; zb=B.Z(x,y)-5; m.rbox(x,y,zb,25,a+7,b+9,"white",4,slot=P,tb=5,bottom=False); m.box(x+12,y,zb+4.5,3,a+1,b+1.5,"black",bottom=False); m.box(x+13.4,y,zb+6,3,a-3,b-1.5,c,bottom=False)
    return f
def tail(kind,z,k=.6,a=26,b=12,n=1,pl=False):
    def f(X):
        w=X["w"]; kk=min(k,(X["B"].sec(-X["h"],ZB,INS)[3][0]+3-a/2)/w)
        panel(X,-1,w*kk+a/2+3,z-b/2-3,b+6,1.1,"black",3,5)
        if kind=="bar": panel(X,-1,w*kk+a/2-1,z-b/2,b,2.4,"Lred",0,5,2)
        else:
            for s in(-1,1):
                for i in range(n): y=s*(w*kk-i*(a+5)); patch(X,-1,shape(kind,y,z,b+2 if kind=="round" else a,b,s),2.4,"Lred",0,.8); patch(X,-1,shape(kind,y-s*(0 if kind=="round" else a*.25),z,b*.42,b*.42,s),3.9,"Lwhite" if kind=="round" else "white",0)
        if kind=="rect" and pl: panel(X,-1,17,z-5,10,3.6,"cream",0,1,1)
    return f
def plate(z): return lambda X:(panel(X,-1,22,z-2,14,1.4,"black",0,1,1),panel(X,-1,19,z,10,2.9,"cream",0,1,1))
def foil(m,x,z,d,y0,y1,c,slot,t=5.5):
    # Fluegelprofil: vorn rund, hinten duenn und etwas hoch
    pr=[(.5,.1),(.46,.62),(.2,1),(-.2,1.0),(-.5,1.25),(-.5,.95),(-.1,.25),(.3,-.15)]; A,B=[[(x+u*d,y,z+v*t) for u,v in pr] for y in(y0,y1)]
    m.rings([A,B],c,slot,top=c,bot=c)
def wing(h,x=-.9,span=.92,c="dark",slot="Pal",depth=30,ends=True):
    def f(X):
        m,w,B=X["m"],X["w"],X["B"]; xx=x*X["h"]
        for s in(-1,1):
            y=s*w*.56; zt=B.Z(xx+4,y)-3; m.frus(xx+6,y,zt,20,4,14,4,h-zt+1,"dark",dx=-6,bottom=False)
            if ends: m.frus(xx,s*w*span,h-9,depth+5,4.4,depth+11,4.4,25,c,slot=slot)
        foil(m,xx,h,depth,-w*span+2,w*span-2,c,slot)
    return f
def duck(c="white",slot=P,h=14,x=-.93):
    # Buerzel ueber die ganze Breite
    def f(X):
        m,w,B=X["m"],X["w"],X["B"]; xx=x*X["h"]; ys=[-w*.78+w*1.56*i/6 for i in range(7)]; L=[]
        for i,y in enumerate(ys):
            q=1-(abs(i-3)/3)**3*.75; a=B.Z(xx+18,y)-1.5; b=B.Z(xx-6,y)-3; t=B.Z(xx,0)+h*q; L.append([(xx+18,y,a),(xx+4,y,a+(t-a)*.55),(xx-8,y,t),(xx-11,y,t-2.5),(xx-6,y,b)])
        m.rings(L,c,slot,top=c,bot=c)
    return f
def scoop(x,h=9,s=46,l=52,c="dark"):
    def f(X):
        B,m=X["B"],X["m"]; xx=x*X["h"]; z=B.Z(xx,0)-6; L=[]
        for u,k in((-.5,.12),(-.3,.62),(0,.95),(.3,1),(.44,.94)):
            zz=B.Z(xx+u*l,0)-3; q=s/2*(1 if u>-.3 else .8); H=h*k+3; L.append([(xx+u*l,-q,zz),(xx+u*l,-q*.92,zz+H*.6),(xx+u*l,-q*.7,zz+H),(xx+u*l,q*.7,zz+H),(xx+u*l,q*.92,zz+H*.6),(xx+u*l,q,zz)])
        m.rings(L,c,"Pal" if c!="white" else P,bot=c,top="black")
    return f
def stripes(x0,x1,off=17,t=11,c="navy"):
    # liegt auf der Karosserie und folgt ihr
    def f(X):
        h,B,m=X["h"],X["B"],X["m"]; n=max(3,round((x1-x0)*h/18)); xs=[(x0+(x1-x0)*i/n)*h for i in range(n+1)]
        for s in((-1,1) if off else (1,)):
            for a,b in zip(xs,xs[1:]):
                pt=lambda x,y:(lambda p:(p[0],p[1],p[2]+1.3))(B.E(x,y,B.Z(x,y))); m.quad(pt(a,s*off-t),pt(b,s*off-t),pt(b,s*off+t),pt(a,s*off+t),c,(0,0,1))
    return f
def roofstripe(cab,off=17,t=11,c="navy"):
    def f(X):
        T=[p for p in X["T"]]; xa,xb=T[0][0]+2,T[-1][0]-2; z=T[0][2]+1.3
        for s in((-1,1) if off else (1,)): X["m"].rect(xa,s*off-t,xb,s*off+t,z,c)
    return f
def band(z0,z1,c="dark",xa=-.45,xb=.45):
    # Farbstreifen an der Seite zwischen den Raedern
    def f(X):
        B,m,h=X["B"],X["m"],X["h"]; xa_,xb_=max(xa*h,-B.c+B.R+3),min(xb*h,B.c-B.R-3); xs=[xa_+(xb_-xa_)*i/5 for i in range(6)]
        for s in(-1,1):
            for a,b in zip(xs,xs[1:]): m.quad(*[(x,s*(B.Y(x,z)+2.0),z) for x,z in((a,z0),(b,z0),(b,z1),(a,z1))],c,(0,s,0)); m.quad(*[(x,s*(B.Y(x,z1)+o),z1) for x,o in((a,-1),(b,-1),(b,2.0),(a,2.0))],c,(0,0,1))
    return f
def rack(X):
    m,w,h,z=X["m"],X["w"],X["h"],X["z1"]; x=X["T"][0][0]/2+X["T"][-1][0]/2
    for s in(-1,1): m.beam((x-.3*h,s*w*.5,z+3),(x+.3*h,s*w*.5,z+3),5,4,"dark"); [m.box(x+k*h,s*w*.5,z-4,9,5,7,"dark") for k in(-.24,.24)]
    for k in(-.2,.16): m.box(x+k*h,0,z+5,7,w*1.06,3.5,"steel")
    m.rbox(x-.1*h,-9,z+8,80,w*.66,29,"brown",6); m.box(x-.1*h,-9,z+8,13,w*.66+2,30.4,"yellow",bottom=False); m.rbox(x+.12*h,w*.33,z+8,58,24,19,"red",7); m.lathe(x+.13*h-29,-w*.22,z+17,[(6,0),(9,3),(9,46),(6,49)],"blue",10,"x",bot=True)
def rust(X):
    # Rostflecken mit unregelmaessigem Rand
    m,w,h,B=X["m"],X["w"],X["h"],X["B"]; import random; r=random.Random(5)
    for s,x,z,a,b in((1,-.1,44,44,17),(-1,.08,40,52,15),(1,.12,34,20,9),(-1,-.16,62,18,9)):
        O=[(x*h+a/2*math.cos(t)*r.uniform(.7,1.1),z+b/2*math.sin(t)*r.uniform(.7,1.1)) for t in(2*math.pi*i/9 for i in range(9))]
        for (p,q),(u,v) in zip(O,O[1:]+O[:1]): m.quad((p,s*(B.Y(p,q)+1.2),q),(u,s*(B.Y(u,v)+1.2),v),(x*h,s*(B.Y(x*h,z)+1.2),z),(x*h,s*(B.Y(x*h,z)+1.2),z),"brown",(0,s,0))
    O=[(.7*h+17*math.cos(t)*r.uniform(.7,1.1),30+17*math.sin(t)*r.uniform(.7,1.1)) for t in(2*math.pi*i/9 for i in range(9))]; q=lambda x,y:B.E(x,y,B.Z(x,y)+1.4)
    for a,b in zip(O,O[1:]+O[:1]): m.quad(q(*a),q(*b),q(.7*h,30),q(.7*h,30),"brown",(0,0,1))
def fog(X):
    for s in(-1,1): x=X["B"].xf(1,s*24,50)[0]; m=X["m"]; m.lathe(x,s*24,50,[(8,0),(8,5)],"dark",10,"x"); m.lathe(x+5,s*24,50,[(6.8,0),(5,2)],"Lyellow",10,"x")
def intakes(x=-.16,z=46,l=46,b=20):
    # Lufteinlass hinter der Tuer, vorn schmal; in Streifen, damit er der Lichtkante folgt
    def f(X):
        h,B,m=X["h"],X["B"],X["m"]; O=[(-.5,-.5),(-.42,.5),(0,.42),(.5,.1),(.5,-.12),(0,-.42),(-.5,-.5)]
        def span(v):
            xs=[]
            for (a,c),(d,e) in zip(O,O[1:]):
                if (c<=v<=e or e<=v<=c) and abs(e-c)>1e-6: xs.append(a+(d-a)*(v-c)/(e-c))
            return min(xs),max(xs)
        for s in(-1,1):
            for k,o,c in((1.18,1.4,"dark"),(1,2.3,"black")):
                zz=lambda v:z+b/2+v*b*k; V=sorted({-.499,-.42,-.2,0,.1,.3,.42,.499}|{(ZB+(B.base(x*h)[0]-ZB)*u-z-b/2)/b/k for u in(.55,.6) if abs((ZB+(B.base(x*h)[0]-ZB)*u-z-b/2)/b/k)<.49})
                for v0,v1 in zip(V,V[1:]):
                    a0,a1=span(v0); b0,b1=span(v1); q=lambda u,v:(x*h+u*l*k,s*(B.Y(x*h+u*l*k,zz(v))+o),zz(v))
                    for t in range(3): m.quad(q(a0+(a1-a0)*t/3,v0),q(a0+(a1-a0)*(t+1)/3,v0),q(b0+(b1-b0)*(t+1)/3,v1),q(b0+(b1-b0)*t/3,v1),c,(0,s,0))
            for t in(-.22,.02,.24): # Lamellen
                xx=x*h+t*l; m.quad(*[(xx+dx+dz*.25,s*(B.Y(xx+dx,z+b/2+dz)+3.1),z+b/2+dz) for dx,dz in((-1.3,-b*.24),(1.3,-b*.24),(1.3,b*.24),(-1.3,b*.24))],"steel",(0,s,0))
    return f
def slats(x0,x1,n=4,k=.5):
    def f(X):
        h,w,B,m=X["h"],X["w"],X["B"],X["m"]
        for i in range(n):
            x=(x0+(x1-x0)*(i+.5)/n)*h; z=B.Z(x,0)
            for a,b in((-1,0),(0,1)):
                q=lambda y,e,up:(x+e,y*w*k,B.Z(x+e,y*w*k)+up); m.quad(q(a,-6,.8),q(b,-6,.8),q(b,3,4),q(a,3,4),"black",(-.3,0,1)); m.quad(q(a,3,4),q(b,3,4),q(b,6,.5),q(a,6,.5),"black",(1,0,.3))
    return f
def pipes(y=.45,n=1,z=20):
    def f(X):
        m=X["m"]
        for s in(-1,1):
            for i in range(n): yy=s*(X["w"]*y-i*14); x=X["B"].xf(-1,yy,26)[0]; m.cyl(x-9,yy,z,5.8,16,"steel","x",7); m.face([(x-10,yy+4.3*math.cos(t),z+4.3*math.sin(t)) for t in(2*math.pi*i/8 for i in range(8))],"black",(-1,0,0))
    return f
# ---- Eigene Zeichen der Spassmarken (nicht an echte Logos angelehnt) und Schrift
_c=lambda r,a=0,b=360,n=10,x=0,y=0:arc(x,y,r,a,b,n)
MARK=dict(
 folks=("blue","white",[_c(.62),[(0,-.62),(0,.62)],[(-.62,0),(.62,0)]]),                                  # Wagenrad
 nitsu=("red","white",[[(0,-.62),(0,.55)],[(-.4,.12),(0,.62),(.4,.12)]]),                                # Lanzenspitze
 folfo=("brown","cream",[[(-.6,.3),(.6,.3)],[(-.6,-.3),(.6,-.3)],[(0,.3),(0,-.3)],[(-.3,.3),(-.3,.62)],[(.3,.3),(.3,.62)],[(-.3,-.3),(-.3,-.62)],[(.3,-.3),(.3,-.62)]]), # Ziegel
 fjord=("navy","yellow",[[(-.68,-.35),(-.25,.5),(.02,-.02),(.27,.3),(.68,-.35)],[(-.4,-.58),(.4,-.58)]]), # Berge am Wasser
 hondo=("orange","black",[[(-.6,-.45),(-.2,-.45),(.2,.45),(.6,.45)],[(-.6,-.1),(-.38,-.1),(0,.62)]]),    # Bremsspuren
 mazduh=("purple","white",[_c(.27,-90,270,8,0,.33),_c(.33,90,450,8,0,-.3)]),                              # die Acht
 nizzan=("green","white",[_c(.66,180,360,8,0,.2)+[(-.66,.2)],[(0,.2),(0,-.4)],[(0,.2),(-.42,-.22)],[(0,.2),(.42,-.22)]]), # Limettenscheibe
 porsh=("teal","white",[[(-.65,.02),(0,.58),(.65,.02)],[(-.42,0),(-.42,-.55)],[(.42,0),(.42,-.55)],[(-.6,-.55),(.6,-.55)]]), # Veranda
 greeny=("lime","navy",[[(.62*q*math.cos(9*q),.62*q*math.sin(9*q)) for q in(i/12+.08 for i in range(12))]]), # Wirbelsturm
 rooni=("cream","red",[_c(.45,200,-20,8,0,-.12),[(-.12,-.45),(.12,-.45)]]),                               # Nudel
 gus=("navy","gold",[[(-.6,-.42),(-.62,.38),(-.28,-.02),(0,.55),(.28,-.02),(.62,.38),(.6,-.42),(-.6,-.42)]]))
AB=dict(B=[[(0,0),(0,1.6),(.65,1.6),(.95,1.4),(.95,1.05),(.65,.82),(0,.82)],[(.6,.82),(1,.6),(1,.25),(.7,0),(0,0)]],W=[[(0,1.6),(.22,0),(.5,1.0),(.78,0),(1,1.6)]],A=[[(0,0),(.5,1.6),(1,0)],[(.2,.55),(.8,.55)]],D=[[(0,0),(0,1.6),(.5,1.6),(1,1.1),(1,.5),(.5,0),(0,0)]],E=[[(1,1.6),(0,1.6),(0,0),(1,0)],[(0,.8),(.8,.8)]],F=[[(1,1.6),(0,1.6),(0,0)],[(0,.8),(.8,.8)]],
 G=[[(1,1.35),(.7,1.6),(.3,1.6),(0,1.2),(0,.4),(.3,0),(.75,0),(1,.3),(1,.75),(.55,.75)]],H=[[(0,0),(0,1.6)],[(1,0),(1,1.6)],[(0,.8),(1,.8)]],I=[[(.5,0),(.5,1.6)]],J=[[(1,1.6),(1,.4),(.7,0),(.3,0),(0,.35)]],K=[[(0,0),(0,1.6)],[(1,1.6),(.05,.75),(1,0)]],L=[[(0,1.6),(0,0),(1,0)]],
 M=[[(0,0),(0,1.6),(.5,.7),(1,1.6),(1,0)]],N=[[(0,0),(0,1.6),(1,0),(1,1.6)]],O=[[(.3,0),(0,.4),(0,1.2),(.3,1.6),(.7,1.6),(1,1.2),(1,.4),(.7,0),(.3,0)]],P=[[(0,0),(0,1.6),(.65,1.6),(1,1.3),(1,1),(.65,.7),(0,.7)]],
 R=[[(0,0),(0,1.6),(.65,1.6),(1,1.3),(1,1),(.65,.75),(0,.75)],[(.5,.75),(1,0)]],S=[[(1,1.3),(.7,1.6),(.3,1.6),(0,1.3),(.1,.95),(.9,.65),(1,.3),(.7,0),(.3,0),(0,.3)]],T=[[(0,1.6),(1,1.6)],[(.5,1.6),(.5,0)]],U=[[(0,1.6),(0,.4),(.3,0),(.7,0),(1,.4),(1,1.6)]],Y=[[(0,1.6),(.5,.8),(1,1.6)],[(.5,.8),(.5,0)]],Z=[[(0,1.6),(1,1.6),(0,0),(1,0)]])
AB.update(C=[[(1,1.3),(.7,1.6),(.3,1.6),(0,1.2),(0,.4),(.3,0),(.7,0),(1,.3)]],V=[[(0,1.6),(.5,0),(1,1.6)]],X=[[(0,0),(1,1.6)],[(0,1.6),(1,0)]],Q=[[(.3,0),(0,.4),(0,1.2),(.3,1.6),(.7,1.6),(1,1.2),(1,.4),(.7,0),(.3,0)],[(.6,.45),(1,0)]],**{k:v for k,v in GL.items() if k.isdigit()})
AB["?"]=[arc(.5,1.15,.45,165,-55,7)+[(.5,.62),(.5,.42)],[(.5,.2),(.5,0)]]; AB["-"]=[[(.15,.8),(.85,.8)]]; AB[" "]=[]
def word(m,t,o,u,v,h,c,n,w=.24):
    k=h/1.6; L=[.55 if q in"I " else 1 for q in t]; g=.42 if w==.24 and h<30 else max(.42,w*1.28+.2); x=-(sum(L)+g*(len(t)-1))/2
    for q,l in zip(t,L):
        for p in AB[q]: m.stroke([((a+x-(.22 if q=="I" else 0))*k,b*k-h/2) for a,b in p],h*w*.8,o,u,v,c,1,n)
        x+=l+g
def brand(name,zf,zr=None,a=8.5,plate_=None,banner=None):
    # Plakette vorn (und hinten), Kennzeichen mit dem Markennamen, Streifen mit Namen oben auf der Frontscheibe
    bg,fg,L=MARK[name]
    def f(X):
        m,B=X["m"],X["B"]
        for g,z in((1,zf),(-1,zr)):
            if z is None: continue
            o=[B.xf(g,y,z+d,0) for y,d in((0,0),(a,0),(0,a),(0,-a))]; t=unit(sub(o[2],o[3])); n=unit((g*abs(t[2]),0,-t[0]*g*(1 if t[2]>0 else -1))); c=o[0]; u=(0,-g,0)
            q=lambda r,d:[tuple(c[k]+n[k]*d+u[k]*r*math.cos(w)+t[k]*r*math.sin(w) for k in range(3)) for w in(2*math.pi*(i+.5)/16 for i in range(16))]
            m.rings([q(a+1.6,-3),q(a+1.6,1.6),q(a+.6,2.6)],"steel",top=bg)
            for l in L: m.stroke(l,.2,tuple(c[k]+n[k]*3.4 for k in range(3)),u,t,fg,a,n)
        if plate_:
            w=len(name)*7.4+9; c=B.xf(-1,0,plate_+6,0); panel(X,-1,w/2+2.5,plate_-3,18,1.2,"black",0,1,1); panel(X,-1,w/2,plate_-1,14,2.4,"cream",0,1,1); word(m,name.upper(),(c[0]-3.4,0,plate_+6),(0,1,0),(0,0,1),9,"ink",(-1,0,0))
        if banner:
            pt=X["pt"]; J=(12,11,10); F=[[pt(j,v) for v in(.7,.9)] for j in J]; up=unit(sub(F[0][1],F[0][0])); n=(up[2],0,-up[0]); T=lambda p,s,d=1.2:(p[0]+n[0]*d,s*p[1],p[2]+n[2]*d)
            for s in(1,-1):
                for A,D in zip(F,F[1:]): m.quad(T(A[0],s),T(D[0],s),T(D[1],s),T(A[1],s),banner,n)
            c=tuple((x+y)/2+k*2.4 for x,y,k in zip(*F[0],n)); h=math.dist(*F[0])*.62; word(m,name.upper(),c,(0,-1,0),up,h,"white" if banner!="yellow" else "ink",n)
    return f
def drl(z,k=.62,l=30,t=3.2,c="Lwhite"):
    # schmaler Lichtstrich
    return lambda X:[patch(X,1,shape("rect",s*X["w"]*k,z,l,t,s),2.6,c) for s in(-1,1)]
def diff(n=4,c="black"):
    # Diffusor unter dem Heck
    def f(X):
        m,w,x=X["m"],X["w"],X["B"].xf(-1,0,28)[0]; panel(X,-1,w*.6,14,15,1.2,c,4,3,2)
        for i in range(n): y=w*.95*(i/(n-1)-.5); m.frus(x+5,y,11,24,2.6,16,2.6,15,"dark",dx=4,bottom=False)
    return f
def air(off=1.8,z=30,k=.66,a=30,b=15,back=True,bars=2):
    def f(X):
        w=X["w"]
        for g in((1,-1) if back else (1,)):
            for s in(-1,1):
                y=s*w*k; e=lambda q:[(y+s*u*q,z+v*q) for u,v in((-a/2,-b/2),(a*.42,-b/2),(a/2,b*.5),(-a*.2,b/2))]
                patch(X,g,e(1.16),off,"dark",3); patch(X,g,e(1),off+1.2,"black")
                for i in range(bars): v=-b/2+b*(i+1)/(bars+1); patch(X,g,[(y-s*a*.3,z+v-1),(y+s*a*.38,z+v-1),(y+s*a*.38,z+v+1),(y-s*a*.3,z+v+1)],off+2.4,"steel")
    return f
def split(c="black",out=15):
    # Frontspoiler mit zwei Streben
    def f(X):
        sweep(X,1,[(-8,9),(out,8.6),(out,11.6),(-8,12.5)],c,wrap=(4,)); m,B=X["m"],X["B"]
        for s in(-1,1): y=s*X["w"]*.45; x=B.xf(1,y,24)[0]; m.beam((x-1,y,25),(x+out-4,y,12),2.4,2.4,"steel")
    return f
def fin(X): x=(X["T"][0][0]*.8+X["T"][-1][0]*.2); X["m"].frus(x,0,X["z1"]-1,22,3.4,9,1.2,10,"black",dx=-6,bottom=False)
def sunroof(X):
    T=X["T"]; xa,xb=T[0][0],T[-1][0]; d=xb-xa; z=T[0][2]
    for q,e,cc in((0,.9,"black"),(4,1.7,"glass")): X["m"].rect(xa+d*.22+q,-34+q,xa+d*.78-q,34-q,z+e,cc)
    X["m"].face([(xa+d*.4,-28,z+2.3),(xa+d*.5,-28,z+2.3),(xa+d*.62,28,z+2.3),(xa+d*.52,28,z+2.3)],"plate2",(0,0,1))
def vents(x=.6,off=26,n=3):
    # Schlitze in der Haube
    def f(X):
        B,m=X["B"],X["m"]; h=X["h"]
        for s in(-1,1):
            for i in range(n):
                u=x*h-i*9; q=[B.E(u+dx,s*(off+dy),B.Z(u+dx,off+dy)+1.5) for dx,dy in((0,-9),(-4,9),(-8,9),(-4,-9))]; m.quad(*q,"black",(0,0,1))
    return f
C3=(-.62,-.3,.04,.32,139); C6=(-.62,-.36,.1,.4,137)
CARS=[
 # 0 kleiner Alltagswagen mit Rost
 car(380,172,[(-1,74,84,.93),(-.93,84,93,.97),(.4,85,95,1),(.85,78,87,.98),(1,67,75,.94)],(-.93,-.74,.14,.46,148),236,32,"steel",6,extra=[bump("dark"),grille(47,11,.4,bars=1),brand("folks",68,91,8.8,46),lights("round",58,.7,21),tail("rect",66,.62,20,15),air(7,27,.62,24,9,bars=1),fin,rust],trim="steel",nose=(12,7),tail=(8,6),cp=-.78,bow=6),
 # 1 Rallye-Limousine
 car(440,178,[(-1,78,88,.94),(-.62,88,96,.98),(.42,87,96,1),(.88,77,85,.98),(1,67,73,.94)],(-.68,-.42,.12,.44,142),262,35,"gold",7,"paint",extra=[bump("white"),grille(42,12,.46),brand("nitsu",65,86,8.3,42,"red"),diff(),lights("rect",60,.63,30,12),drl(50,.63,24),tail("rect",72,.68,30,12),wing(126,-.87,.82,"white",P),scoop(.6,8,44,46),fog,band(29,35,"red",-.34,.34),pipes(.5),air(7,28,.68,28,11),split("black"),vents(.72,40,3),fin],no=13,cp=-.62),
 # 2 Kombi, kantig, mit Dachgepaeck
 car(470,176,[(-1,90,100,.96),(-.9,90,100,.99),(.42,90,99,1),(.92,86,95,.98),(1,79,89,.95)],(-.965,-.86,.18,.42,154),272,35,"steel",8,extra=[bump("dark",20,20),grille(50,17,.4,"black",3),brand("folfo",76.5,None,7.7,49),lights("rect",66,.64,30,16),tail("rect",72,.74,17,34),band(47,54,"dark"),rack,air(7,29,.64,26,12)],trim="steel",nose=(9,3),tail=(6,3),crown=3,cp=-.84),
 # 3 Muscle-Car mit langer Haube
 car(480,192,[(-1,82,90,.92),(-.8,91,99,.97),(-.45,94,101,1),(.3,88,97,.98),(.9,82,91,.96),(1,76,84,.92)],C3,286,38,"steel",5,None,"dark",[bump("steel",22,12,6),grille(48,20,.62,"black",2,"dark"),brand("fjord",58,None,10.6,46),lights("round",58,.7,20),tail("rect",73,.68,14,14,2),stripes(.36,.95,15,9,"white"),stripes(-.95,-.66,15,9,"white"),roofstripe(C3,15,9,"white"),scoop(.55,9,56,56),pipes(.55),air(7,28,.7,26,11),split("black",13),vents(.78,44,2)],trim="steel",nose=(14,-3),tail=(8,6),kind="y",cp=-.55),
 # 4 leichtes Coupe mit Klappscheinwerfern, zweifarbig
 car(405,170,[(-1,76,86,.92),(-.72,86,93,.97),(.4,83,90,1),(.85,70,77,.97),(1,59,65,.93)],(-.74,-.4,.08,.42,135),250,33,"white",8,None,"black",[bump("dark",18,17,6),lights("pop",0,.66,28,13),grille(38,10,.55,bars=1),brand("hondo",54,None,7.1,44,"orange"),drl(43,.66,18,4,"Lyellow"),diff(3),tail("rect",70,.68,30,12),band(33,46,"black"),duck("dark","Pal",13),lip("dark",8,17),air(7,27,.68,24,10),vents(.62,24,3)],roof="black",no=27,nose=(12,6),cp=-.68),
 # 5 runder Sportwagen mit breiten Kotfluegeln
 car(430,182,[(-1,70,78,.86),(-.86,82,90,.95),(-.55,90,95,1),(-.2,81,89,.95),(.35,80,87,.96),(.8,68,76,.94),(1,50,57,.84)],(-.72,-.3,.04,.4,128),254,35,"gold",5,"paint","dark",[lip("dark",12),lights("hood",0,.68,27,42),grille(26,13,.5,bars=1),brand("mazduh",48,None,8.3,42,"purple"),diff(),tail("round",68,.64,16,16,2),wing(114,-.86,.8,"dark"),scoop(.55,7,38,50),pipes(.4),air(2,26,.72,24,12),split("black",13),fin],nose=(22,6),tail=(16,5),crown=4.5,cp=-.45,bow=6),
 # 6 Turbo-Coupe, breit und kantig
 car(458,186,[(-1,82,90,.95),(-.6,90,97,.99),(.38,87,95,1),(.9,79,87,.97),(1,69,77,.94)],C6,270,37,"white",6,"dark","dark",[bump("dark",16,19,7),lip("black",16,17),grille(38,14,.5,bars=1),brand("nizzan",62,None,8.8,45,"green"),diff(),lights("rect",61,.62,34,10),drl(52,.62,30),tail("bar",73,.6,22,10),wing(134,-.88,.96,"dark",depth=38),stripes(.42,.95,0,20),roofstripe(C6,0,20),stripes(-.95,-.65,0,20),pipes(.5),air(8,27,.7,34,12),split("black",16),vents(.7,40,3),fin],nose=(11,5),cp=-.6),
 # 7 Heckmotor-Sportwagen, runde Lichter, Entenbuerzel
 car(438,188,[(-1,58,64,.89),(-.9,70,78,.94),(-.6,86,92,1),(-.3,82,92,.98),(.35,79,86,.95),(.7,78,82,.95),(.9,67,72,.92),(1,55,63,.84)],(-.78,-.22,.1,.42,132),248,37,"white",5,"paint","dark",[lights("round",60,.68,25),brand("porsh",52,None,8.8,33,"teal"),diff(),drl(38,.62,20),grille(27,10,.5),tail("bar",54,.64,20,8),duck("white",P,17,-.76),slats(-.72,-.52,3,.36),band(29,38,"red",-.4,.4),pipes(.3),air(3.6,28,.72,26,11),split("black",11),sunroof],nose=(20,8),tail=(17,9),crown=4,cp=-.4,bow=7),
 # 8 Keil mit Mittelmotor
 car(455,204,[(-1,78,84,.96),(-.6,88,95,1),(-.2,80,92,.98),(.3,74,83,.97),(.78,58,63,.94),(1,40,45,.86)],(-.58,-.16,.02,.5,118),272,38,"steel",7,None,"black",[lip("black",12),lights("hood",0,.68,40,34),grille(24,9,.72),brand("greeny",41,None,6.5,42,"green"),diff(5),tail("rect",66,.7,28,9,2,False),wing(122,-.88,.94,"dark",depth=40),slats(-.9,-.58,5,.46),intakes(-.2,44,60,26),pipes(.42,1),split("lime",15),air(2,40,.5,30,10,False,0) if 0 else fin],roof="black",nose=(17,2),cp=-.5),
 # 9 flacher Breitbau mit Seitenrippen und hohem Fluegel
 car(468,210,[(-1,80,86,.98),(-.45,86,94,1),(-.1,76,88,.96),(.4,70,79,.93),(.8,60,66,.91),(1,45,50,.86)],(-.5,-.16,.08,.46,120),276,38,"gold",5,None,"white",[lip("white",13),lights("pop",0,.64,36,11),grille(26,11,.62,"black",1),brand("rooni",44,None,7.1,42,"red"),diff(5),drl(39,.64,24),tail("rect",68,.62,46,12,1,False),wing(140,-.86,.96,"white",P,44),intakes(-.2,42,84,28),band(27,35,"white",-.38,.38),slats(-.88,-.56,4,.5),pipes(.4,2),split("black",15),fin],roof="black",nose=(16,2),kind="y",cp=-.5),
]
