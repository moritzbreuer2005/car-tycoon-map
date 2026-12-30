# Kleine Geometrie-Bibliothek: flache Low-Poly-Flaechen, Farben aus einer Palette, Ausgabe als OBJ.
# Achsen wie UEFN: X vorn, Y rechts, Z oben, cm.
import math
PAL=[("asphalt","3E4658",0),("asphalt2","495268",0),("plate","7483A8",0),("plate2","61709A",0),("white","F4F6FF",0),("red","E8343F",0),("navy","16235C",0),("blue","2F7BFF",0),
("sky","52C8FF",0),("yellow","FFCB2E",0),("orange","FF8A1F",0),("green","47C94D",0),("lime","8BE04A",0),("black","14161E",0),("dark","272C3A",0),("steel","A9B4C9",0),
("concrete","CBD2DE",0),("grass","62BE48",0),("grass2","55AD3F",0),("brown","8A5A35",0),("pink","FF6FC8",0),("purple","8B4DFF",0),("teal","25C2A8",0),("cream","FFE9C2",0),
("glass","1B2A4A",0),("gold","FFC93A",.15),("Lwhite","FFFFFF",1),("Lred","FF2F3A",1),("Lgreen","4BFF5C",1),("Lyellow","FFD23A",1),("Lblue","3FA9FF",1),("Lgold","FFC62A",.6),
("quay","B4AEA6",0),("quay2","A8A29B",0),("navy2","24378F",0),("rust","C2512C",0),("palm","2FA84F",0),("palm2","4CC85A",0),("wood","A9713F",0),("sand","E6CF9C",0),("rubber","20222B",0),("ink","0E1530",0)]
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
class M:
    # Dreiecke: (a,b,c, Normale, Farbe, Slot). Slot 0 = Lack (wird im Spiel getauscht), sonst Palette
    def __init__(s): s.t=[]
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
    def write(s,path,name):
        sl=[]; [sl.append(t[5]) for t in s.t if t[5] not in sl]; sl.sort(key=lambda a:(a=="Pal",a))
        V={};N={};U={};o=[f"o {name}"];F=[]
        def ix(d,k): return d.setdefault(k,len(d)+1)
        for g in sl:
            F.append("usemtl "+g)
            for a,b,c,n,col,q in s.t:
                if q!=g: continue
                i=IDX[col]; u=((i%8+.5)/8,1-(i//8+.5)/8)
                F.append("f "+" ".join(f"{ix(V,(round(p[0],3),round(-p[1],3),round(p[2],3)))}/{ix(U,u)}/{ix(N,(round(n[0],4),round(-n[1],4),round(n[2],4)))}" for p in (a,c,b)))  # UEFN spiegelt Y beim Import
        o+=["v %g %g %g"%v for v in V]+["vt %g %g"%u for u in U]+["vn %g %g %g"%n for n in N]+F
        open(path,"w").write("\n".join(o)+"\n"); return sl,len(s.t)
def palette(path):
    from PIL import Image,ImageDraw
    im=Image.new("RGBA",(256,256)); d=ImageDraw.Draw(im)
    for i in range(64):
        n,h,g=PAL[i] if i<len(PAL) else ("","FF00FF",0)
        d.rectangle([i%8*32,i//8*32,i%8*32+31,i//8*32+31],fill=tuple(int(h[k:k+2],16) for k in(0,2,4))+(int(255*g),))
    im.save(path)
