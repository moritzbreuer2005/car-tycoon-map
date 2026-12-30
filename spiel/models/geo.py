# Kleine Geometrie-Bibliothek: Low-Poly-Flaechen mit weichen Normalen (smooth), Farben aus einer Palette, Ausgabe als OBJ.
# Achsen wie UEFN: X vorn, Y rechts, Z oben, cm.
import math
PAL=[("asphalt","3E4658",0),("asphalt2","495268",0),("plate","7483A8",0),("plate2","61709A",0),("white","F4F6FF",0),("red","E8343F",0),("navy","16235C",0),("blue","2F7BFF",0),
("sky","52C8FF",0),("yellow","FFCB2E",0),("orange","FF8A1F",0),("green","47C94D",0),("lime","8BE04A",0),("black","14161E",0),("dark","272C3A",0),("steel","A9B4C9",0),
("concrete","CBD2DE",0),("grass","62BE48",0),("grass2","55AD3F",0),("brown","8A5A35",0),("pink","FF6FC8",0),("purple","8B4DFF",0),("teal","25C2A8",0),("cream","FFE9C2",0),
("glass","1B2A4A",0),("gold","FFC93A",.15),("Lwhite","FFFFFF",1),("Lred","FF2F3A",1),("Lgreen","4BFF5C",1),("Lyellow","FFD23A",1),("Lblue","3FA9FF",1),("Lgold","FFC62A",.6),
("quay","B4AEA6",0),("quay2","A8A29B",0),("navy2","24378F",0),("rust","C2512C",0),("palm","2FA84F",0),("palm2","4CC85A",0),("wood","A9713F",0),("sand","E6CF9C",0),("rubber","20222B",0),("ink","0E1530",0),("pave","9DA8BA",0),("pave2","929DB0",0),("tread","2B2E39",0),("moss","3F9E46",0),("rock","8E9AA8",0),("mint","B6F5B0",0),("dgreen","1E8A3A",0),("royal","1F5BE0",0)]
IDX={p[0]:i for i,p in enumerate(PAL)}
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def unit(a):
    l=math.sqrt(dot(a,a)); return tuple(x/l for x in a) if l>1e-9 else None
def newell(p):
    n=[0,0,0]
    for i in range(len(p)):
        a,b=p[i],p[(i+1)%len(p)]
        n[0]+=(a[1]-b[1])*(a[2]+b[2]); n[1]+=(a[2]-b[2])*(a[0]+b[0]); n[2]+=(a[0]-b[0])*(a[1]+b[1])
    return unit(n)
def ears(p,n):
    ax=max(range(3),key=lambda i:abs(n[i])); q=[tuple(v for i,v in enumerate(x) if i!=ax) for x in p]
    area=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    tot=sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q))); s=1 if tot>0 else -1
    ix=list(range(len(p))); out=[]; guard=0
    while len(ix)>3 and guard<500:
        guard+=1
        for k in range(len(ix)):
            a,b,c=ix[k-1],ix[k],ix[(k+1)%len(ix)]
            if s*area(q[a],q[b],q[c])<=1e-9: continue
            if any(s*area(q[a],q[b],q[d])>=0 and s*area(q[b],q[c],q[d])>=0 and s*area(q[c],q[a],q[d])>=0 for d in ix if d not in(a,b,c)): continue
            out.append((a,b,c)); ix.pop(k); break
        else: ix.pop(0)
    out.append(tuple(ix)); return out
COSW=math.cos(math.radians(50))
def smooth(T,lim=COSW):
    # Normalen je Ecke: Flaechen, die sich an einer Ecke mit weniger als 50 Grad treffen, werden weich verbunden (gewichtet nach Flaeche x Winkel).
    # Dadurch wirken schmale Fasen wie runde Kanten, 90-Grad-Kanten bleiben hart.
    K={}; R=[]
    for t in T:
        a,b,c=t[:3]; x=cross(sub(b,a),sub(c,a)); A=math.sqrt(dot(x,x))
        for p,q,r in((a,b,c),(b,c,a),(c,a,b)):
            u,v=sub(q,p),sub(r,p); l=math.sqrt(dot(u,u)*dot(v,v)); g=math.acos(max(-1,min(1,dot(u,v)/l))) if l>1e-9 else 0
            K.setdefault((round(p[0],1),round(p[1],1),round(p[2],1)),[]).append((t[3],A*g))
    for t in T:
        n=t[3]; o=[]
        for p in t[:3]:
            L=K[(round(p[0],1),round(p[1],1),round(p[2],1))]
            if len(L)==1: o.append(n); continue
            x=y=z=0.0
            for m,w in L:
                if m is n or m[0]*n[0]+m[1]*n[1]+m[2]*n[2]>lim: x+=m[0]*w; y+=m[1]*w; z+=m[2]*w
            l=math.sqrt(x*x+y*y+z*z); o.append((x/l,y/l,z/l) if l>1e-9 else n)
        R.append(o)
    return R
def arc(cx,cy,r,a0,a1,n): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rr(w,h,r,n=4):
    # Rechteck mit runden Ecken um 0, gegen den Uhrzeigersinn
    a,b=w/2-r,h/2-r; return arc(a,b,r,0,90,n)+arc(-a,b,r,90,180,n)+arc(-a,-b,r,180,270,n)+arc(a,-b,r,270,360,n)
# Ziffern und Buchstaben als Linienzuege in einem Feld von 1 x 1.6 (x nach rechts, y nach oben)
GL={"0":[arc(.5,1.1,.5,0,180,6)+arc(.5,.5,.5,180,360,6)+[(1,1.1)]],"1":[[(.12,1.25),(.6,1.6),(.6,0)]],"2":[arc(.5,1.12,.48,165,-28,7)+[(0,0),(1,0)]],
 "3":[arc(.5,1.17,.43,160,-80,7)+[(.45,.84)],[(.45,.84)]+arc(.5,.45,.45,80,-155,8)],"4":[[(.75,0),(.75,1.6),(0,.45),(1.02,.45)]],"5":[[(.92,1.6),(.18,1.6),(.12,.8)],arc(.47,.5,.5,128,-150,8)],
 "6":[[(.8,1.6)]+arc(.5,.5,.5,150,510,13)],"7":[[(0,1.6),(1,1.6),(.38,0)]],"8":[arc(.5,1.2,.4,-90,270,12),arc(.5,.4,.45,90,450,12)],"9":[[(.2,0)]+arc(.5,1.1,.5,-30,330,13)],
 "P":[[(.08,0),(.08,1.6),(.55,1.6)]+arc(.55,1.17,.43,80,-80,6)+[(.55,.74),(.08,.74)]],"$":[arc(.5,1.12,.4,35,250,7)+arc(.5,.48,.4,80,-145,7),[(.5,1.85),(.5,-.25)]]}
class M:
    # Dreiecke: (a,b,c, Normale, Farbe, Slot). Slot 0 = Lack (wird im Spiel getauscht), sonst Palette
    # bv: Quader ab dieser Kantenlaenge bekommen von selbst runde Kanten (0 = nie)
    def __init__(s,bv=0): s.t=[]; s.bv=bv
    def face(s,p,c,out=None,slot="Pal"):
        n=newell(p)
        if not n: return
        if out and dot(n,out)<0: p=p[::-1]; n=tuple(-x for x in n)
        for a,b,d in (ears(p,n) if len(p)>3 else [(0,1,2)]):
            q=(p[a],p[b],p[d]); m=unit(cross(sub(q[1],q[0]),sub(q[2],q[0])))
            if not m: continue
            if dot(m,n)<0: q=(q[0],q[2],q[1]); m=tuple(-x for x in m)
            s.t.append((*q,m,c,slot))
    def hull(s,faces,c,slot="Pal",cols=None):
        pts=[v for f in faces for v in f]; m=tuple(sum(v[i] for v in pts)/len(pts) for i in range(3))
        for i,f in enumerate(faces):
            o=tuple(sum(v[k] for v in f)/len(f)-m[k] for k in range(3)); s.face(f,(cols or {}).get(i,c),o,slot)
    def box(s,x,y,z,sx,sy,sz,c,yaw=0,top=None,slot="Pal",bottom=True):
        # z = Unterkante
        q=min(sx,sy,sz)
        if s.bv and q>=s.bv: return s.rbox(x,y,z,sx,sy,sz,c,min(9,q*.17),yaw,top,slot,bottom)
        return s.frus(x,y,z,sx,sy,sx,sy,sz,c,yaw,top,slot,bottom)
    def frus(s,x,y,z,sx,sy,tx,ty,h,c,yaw=0,top=None,slot="Pal",bottom=True,dx=0,dy=0):
        r=math.radians(yaw); C,Sn=math.cos(r),math.sin(r)
        R=lambda a,b,zz:(x+a*C-b*Sn,y+a*Sn+b*C,zz)
        b=[R(-sx/2,-sy/2,z),R(sx/2,-sy/2,z),R(sx/2,sy/2,z),R(-sx/2,sy/2,z)]
        t=[R(dx-tx/2,dy-ty/2,z+h),R(dx+tx/2,dy-ty/2,z+h),R(dx+tx/2,dy+ty/2,z+h),R(dx-tx/2,dy+ty/2,z+h)]
        F=[t]+[[b[i],b[(i+1)%4],t[(i+1)%4],t[i]] for i in range(4)]+([b] if bottom else [])
        s.hull(F,c,slot,{0:top} if top else None); return s
    def cyl(s,x,y,z,r,h,c,axis="z",n=14,r2=None,cap=None,slot="Pal",base=True):
        # von der Mitte der Grundflaeche in Richtung der Achse
        r2=r if r2 is None else r2
        def P(a,rr,d):
            u,v=rr*math.cos(a),rr*math.sin(a)
            return {"z":(x+u,y+v,z+d),"y":(x+u,y+d,z+v),"x":(x+d,y+u,z+v)}[axis]
        A=[2*math.pi*(i+.5)/n for i in range(n)]; lo=[P(a,r,0) for a in A]; hi=[P(a,r2,h) for a in A]
        F=[hi]+[[lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]] for i in range(n)]+([lo] if base else [])
        s.hull(F,c,slot,{0:cap,n+1:cap} if cap else None); return s
    def disc(s,x,y,z,r,c,n=24,r0=0,a0=0,a1=360):
        A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
        for i in range(n):
            p=[(x+r*math.cos(a),y+r*math.sin(a),z) for a in A[i:i+2]]
            q=[(x+r0*math.cos(a),y+r0*math.sin(a),z) for a in (A[i+1],A[i])] if r0 else [(x,y,z)]
            s.face(p+q,c,(0,0,1))
    def rect(s,x0,y0,x1,y1,z,c): s.face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],c,(0,0,1))
    def loft(s,prof,c,slot="Pal"):
        # Seitenansicht [(x,z,halbe Breite)] im Umlauf; links und rechts geschlossen
        L=[(x,-w,z) for x,z,w in prof]; R=[(x,w,z) for x,z,w in prof]
        s.face(L,c,(0,-1,0),slot); s.face(R,c,(0,1,0),slot)
        a=sum(prof[i][0]*prof[(i+1)%len(prof)][1]-prof[(i+1)%len(prof)][0]*prof[i][1] for i in range(len(prof)))
        for i in range(len(prof)):
            j=(i+1)%len(prof); dx,dz=prof[j][0]-prof[i][0],prof[j][1]-prof[i][1]
            s.face([L[i],L[j],R[j],R[i]],c,(dz,0,-dx) if a>0 else (-dz,0,dx),slot)
    def prism(s,poly,z,h,c,top=None):
        # Grundriss [(x,y)]
        lo=[(x,y,z) for x,y in poly]; hi=[(x,y,z+h) for x,y in poly]; s.face(hi,top or c,(0,0,1))
        a=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
        for i in range(len(poly)):
            j=(i+1)%len(poly); dx,dy=poly[j][0]-poly[i][0],poly[j][1]-poly[i][1]
            s.face([lo[i],lo[j],hi[j],hi[i]],c,(dy,-dx,0) if a>0 else (-dy,dx,0))
    def add(s,o,x=0,y=0,z=0,yaw=0,k=1,paint=None):
        r=math.radians(yaw); C,Sn=math.cos(r),math.sin(r)
        R=lambda p:(x+k*(p[0]*C-p[1]*Sn),y+k*(p[0]*Sn+p[1]*C),z+k*p[2])
        for a,b,d,n,c,sl in o.t:
            if paint and sl!="Pal": c,sl=paint,"Pal"
            s.t.append((R(a),R(b),R(d),(n[0]*C-n[1]*Sn,n[0]*Sn+n[1]*C,n[2]),c,sl))
        return s
    def two(s,p,c,c2=None):
        # duenne Flaeche, von beiden Seiten sichtbar
        n=newell(p)
        if n: s.face(p,c,n); s.face(p,c2 or c,tuple(-x for x in n))
    def skirt(s,x0,y0,x1,y1,z0,z1,c):
        # nur die Seiten einer Bodenplatte
        s.face([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],c,(0,-1,0)); s.face([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],c,(0,1,0))
        s.face([(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)],c,(-1,0,0)); s.face([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],c,(1,0,0))
    def frame(s,x0,y0,x1,y1,w,z,c):
        s.rect(x0,y0,x1,y0+w,z,c); s.rect(x0,y1-w,x1,y1,z,c); s.rect(x0,y0+w,x0+w,y1-w,z,c); s.rect(x1-w,y0+w,x1,y1-w,z,c)
    def beam(s,a,b,w,h,c):
        # Balken zwischen zwei Punkten, h = Dicke nach oben
        f=unit(sub(b,a)); r=unit(cross((0,0,1),f)) or (0,1,0); u=cross(f,r)
        P=lambda p,i,j:tuple(p[k]+r[k]*w/2*i+u[k]*h/2*j for k in range(3)); A=[P(a,i,j) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; B=[P(b,i,j) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
        s.hull([A,B]+[[A[i],A[(i+1)%4],B[(i+1)%4],B[i]] for i in range(4)],c); return s
    def quad(s,a,b,c,d,col,out,slot="Pal"):
        # Viereck aus einer gekruemmten Flaeche (darf windschief oder dreieckig sein), out = grobe Aussenrichtung
        for q in((a,b,c),(a,c,d)):
            x=cross(sub(q[1],q[0]),sub(q[2],q[0]))
            if dot(x,x)<4e-3: continue
            n=unit(x)
            if dot(n,out)<0: q=(q[0],q[2],q[1]); n=tuple(-v for v in n)
            s.t.append((*q,n,col,slot))
    def rbox(s,x,y,z,sx,sy,sz,c,b=6,yaw=0,top=None,slot="Pal",bottom=True,tb=None):
        # Quader mit Fasen, die durch weiche Normalen rund aussehen. b = Fase der senkrechten Kanten, tb = Fase oben (und unten, wenn bottom)
        tb=b if tb is None else tb; b=min(b,sx*.45,sy*.45); tb=min(tb,sz*.45); r=math.radians(yaw); C,Sn=math.cos(r),math.sin(r)
        def ring(i,zz):
            i=min(i,sx*.4,sy*.4); X,Y=sx/2-i,sy/2-i; e=min(max(.3,b-i*.6),X*.85,Y*.85)
            return [(x+u*C-v*Sn,y+u*Sn+v*C,zz) for u,v in((X,-Y+e),(X,Y-e),(X-e,Y),(-X+e,Y),(-X,Y-e),(-X,-Y+e),(-X+e,-Y),(X-e,-Y))]
        L=([ring(tb,z),ring(0,z+tb)] if bottom else [ring(0,z)])+[ring(0,z+sz-tb),ring(tb,z+sz)]
        s.rings(L,c,slot,(x,y,None),top=top or c,bot=c if bottom else None); return s
    def rings(s,L,c,slot="Pal",mid=None,top=None,bot=None,cols=None):
        # Ringe gleicher Punktzahl verbinden; cols = Farbe je Band
        n=len(L[0]); G=[tuple(sum(v[i] for v in R)/n for i in range(3)) for R in L]
        ax=unit(sub(G[-1],G[0])) or (0,0,1)
        for k,(A,B) in enumerate(zip(L,L[1:])):
            cc=cols[k] if cols else c; f0=0
            for i in range(n):
                j=(i+1)%n; q=(A[i],A[j],B[j],B[i]); f=newell(q)
                if not f: continue
                o=tuple(sum(v[a] for v in q)/4-(G[k][a]+G[k+1][a])/2 for a in range(3)); d=dot(o,f); f0+=(1 if d>0 else -1)*abs(d)
            for i in range(n):
                j=(i+1)%n; q=(A[i],A[j],B[j],B[i]); f=newell(q)
                if f: s.quad(*q,cc,f if f0>0 else tuple(-v for v in f),slot)
        def lid(R,cc,z):
            m=[v for i,v in enumerate(R) if math.dist(v,R[i-1])>.05]
            if len(m)>2: s.face(m,cc,z,slot)
        if top: lid(L[-1],top,ax)
        if bot: lid(L[0],bot,tuple(-v for v in ax))
    def lathe(s,x,y,z,prof,c="white",n=20,axis="z",slot="Pal",top=True,bot=False,a0=0):
        # Drehkoerper: prof = [(Radius, Hoehe[, Farbe des Bandes darunter])] von unten nach oben
        def P(a,r,d):
            u,v=r*math.cos(a),r*math.sin(a); return {"z":(x+u,y+v,z+d),"y":(x+u,y+d,z+v),"x":(x+d,y+u,z+v)}[axis]
        A=[a0+2*math.pi*(i+.5)/n for i in range(n)]; ax={"z":(0,0,1),"y":(0,1,0),"x":(1,0,0)}[axis]; O=P(0,0,0); sg=1 if prof[-1][1]>=prof[0][1] else -1
        for p,q in zip(prof,prof[1:]):
            cc=q[2] if len(q)>2 else c; dr,dz=q[0]-p[0],q[1]-p[1]
            for i in range(n):
                a,b=A[i],A[(i+1)%n]; e=sub(P(A[i]+math.pi/n,1,0),O); o=tuple(sg*(e[k]*dz-ax[k]*dr) for k in range(3))
                s.quad(P(a,p[0],p[1]),P(b,p[0],p[1]),P(b,q[0],q[1]),P(a,q[0],q[1]),cc,o,slot)
        l=prof[-1]
        if top and l[0]>.1: s.face([P(a,l[0],l[1]) for a in A],top if isinstance(top,str) else (l[2] if len(l)>2 else c),tuple(sg*v for v in ax),slot)
        if bot: s.face([P(a,prof[0][0],prof[0][1]) for a in A],c,tuple(-sg*v for v in ax),slot)
        return s
    def flat(s,pts,z,c,x=0,y=0,yaw=0,hole=None):
        # ebene Flaeche aus Grundrisspunkten; hole = gleich viele Punkte innen (Rahmen)
        r=math.radians(yaw); C,Sn=math.cos(r),math.sin(r); T=lambda p:(x+p[0]*C-p[1]*Sn,y+p[0]*Sn+p[1]*C,z)
        if not hole: s.face([T(p) for p in pts],c,(0,0,1)); return
        for i in range(len(pts)):
            j=(i+1)%len(pts); s.quad(T(pts[i]),T(pts[j]),T(hole[j]),T(hole[i]),c,(0,0,1))
    def rim(s,pts,z0,z1,c,x=0,y=0,yaw=0):
        # senkrechter Rand um einen Grundriss
        r=math.radians(yaw); C,Sn=math.cos(r),math.sin(r); T=lambda p,z:(x+p[0]*C-p[1]*Sn,y+p[0]*Sn+p[1]*C,z)
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]; m=((a[0]+b[0])/2,(a[1]+b[1])/2)
            s.quad(T(a,z0),T(b,z0),T(b,z1),T(a,z1),c,(m[0]*C-m[1]*Sn,m[0]*Sn+m[1]*C,0))
    def stroke(s,pts,w,o,u,v,c,k=1,n=None):
        # Linienzug der Breite w auf einer Ebene (o + u*x + v*y), Ecken auf Gehrung
        P=[p for i,p in enumerate(pts) if i==0 or math.dist(p,pts[i-1])>1e-6]; P=[(a*k,b*k) for a,b in P]; closed=math.dist(P[0],P[-1])<1e-3
        if closed: P=P[:-1]
        N=len(P); L=[];R=[]
        for i in range(N):
            p=P[i]; a=P[i-1] if i or closed else None; b=P[(i+1)%N] if i<N-1 or closed else None
            d0=unit((p[0]-a[0],p[1]-a[1],0)) if a else None; d1=unit((b[0]-p[0],b[1]-p[1],0)) if b else None
            d0=d0 or d1; d1=d1 or d0; t=unit((d0[0]+d1[0],d0[1]+d1[1],0)) or d0; m=(-t[1],t[0]); q=w/2/max(.5,m[0]*-d0[1]+m[1]*d0[0])
            L.append((p[0]+m[0]*q,p[1]+m[1]*q)); R.append((p[0]-m[0]*q,p[1]-m[1]*q))
        E=lambda p:tuple(o[i]+u[i]*p[0]+v[i]*p[1] for i in range(3)); n=n or cross(u,v)
        for i in range(N if closed else N-1): j=(i+1)%N; s.quad(E(L[i]),E(R[i]),E(R[j]),E(L[j]),c,n)
    def text(s,t,o,u,v,h,c,w=None,n=None):
        # Text mittig um o, h = Hoehe eines Zeichens
        k=h/1.6; w=w or h*.2; adv=[(.95 if q=="1" else 1.42) for q in t]; x=-(sum(adv)-.42)/2
        for q,a in zip(t,adv):
            for l in GL[q]: s.stroke([(p[0]*k+x*k-(.12*k if q=="1" else 0),p[1]*k-h/2) for p in l],w,o,u,v,c,1,n)
            x+=a
    def write(s,path,name):
        sl=[]; [sl.append(t[5]) for t in s.t if t[5] not in sl]; sl.sort(key=lambda a:(a=="Wheel",a=="Pal",a))
        SN=smooth(s.t); V={};N={};U={};o=[f"o {name}"];F=[]
        def ix(d,k): return d.setdefault(k,len(d)+1)
        for g in sl:
            F.append("usemtl "+g)
            for (a,b,c,_,col,q,*e),(na,nb,nc) in zip(s.t,SN):
                if q!=g: continue
                i=IDX[col]; u=[((i%8+.5+.44*x/46)/8+(f[0] if f else 0),1-(i//8+.5+.44*z/46)/8) for x,z,*f in(e[0] if q=="Wheel" else ((0,0),)*3)]
                F.append("f "+" ".join(f"{ix(V,(round(p[0],2),round(-p[1],2),round(p[2],2)))}/{ix(U,w)}/{ix(N,(round(n[0],3),round(-n[1],3),round(n[2],3)))}" for p,n,w in ((a,na,u[0]),(c,nc,u[2]),(b,nb,u[1]))))  # UEFN spiegelt Y beim Import
        o+=["v %g %g %g"%v for v in V]+["vt %.6f %.6f"%u for u in U]+["vn %g %g %g"%n for n in N]+F
        open(path,"w").write("\n".join(o)+"\n"); return sl,len(s.t)
def palette(path):
    from PIL import Image,ImageDraw
    im=Image.new("RGBA",(256,256)); d=ImageDraw.Draw(im)
    for i in range(64):
        n,h,g=PAL[i] if i<len(PAL) else ("","FF00FF",0)
        d.rectangle([i%8*32,i//8*32,i%8*32+31,i//8*32+31],fill=tuple(int(h[k:k+2],16) for k in(0,2,4))+(int(255*g),))
    im.save(path)
