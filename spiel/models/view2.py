# Vorschau mit echtem Tiefenpuffer und Perspektive, Rueckseiten werden wie im Spiel weggelassen (Loecher = falsche Normale).
# render(m,cam,ziel,...) in Koordinaten des Modells (x vorn, y rechts, z oben, cm). Augenhoehe eines Spielers: z=170, Kamera im Spiel etwa z=260.
import math
from array import array
from PIL import Image
from geo import *
COL={n:tuple(int(h[k:k+2],16) for k in(0,2,4)) for n,h,_ in PAL}; GLOW={n:g for n,_,g in PAL}
SUN=unit((-.45,-.35,.82)); SKY=((86,176,240),(205,235,250))
def lum(n,g,v,gl):
    # Helligkeit einer Ecke (0..255) aus ihrer weichen Normale; gl = Glanz (Lack, Glas), v = Blickrichtung
    d=max(0,dot(n,SUN)); s=.5+.12*n[2]+.07*abs(n[0])+.52*d; s=s+(1.08-s)*min(1,g)
    if gl:
        k=2*dot(n,v); r=(v[0]-k*n[0],v[1]-k*n[1],v[2]-k*n[2]); s+=gl*max(0,dot(r,SUN))**18+gl*.25*max(0,r[2])
    return min(254.9,max(0,s*150))
LUT={}
def lut(col,g,f):
    # Farbe je Helligkeitsstufe, f = Dunst in 16 Stufen
    k=(col,round(g*100),f)
    if k not in LUT:
        e=f/16*.55; L=[]
        for i in range(256):
            s=i/150; w=max(0,s-1)*110
            L.append(bytes(int(min(255,c*min(s,1.08)+w)*(1-e)+q*e) for c,q in zip(col,SKY[1])))
        LUT[k]=L
    return LUT[k]
def render(m,cam,to,W=900,H=600,fov=80,ss=1,paint=(240,240,245),trim=(95,191,63),fog=60000):
    tris=m.t if hasattr(m,"t") else m
    w,h=int(W*ss),int(H*ss); f=unit(sub(to,cam)); r=unit(cross((0,0,1),f)) or (0,1,0); u=cross(f,r); k=w/2/math.tan(math.radians(fov/2))
    img=[]
    for y in range(h):
        t=y/h; img.append(bytearray(bytes(int(a+(b-a)*t) for a,b in zip(*SKY))*w))
    Z=[array("f",[0])*w for _ in range(h)]; NEAR=10
    SN=getattr(m,"sn",None)
    if not SN or len(SN)!=len(tris):
        SN=smooth(tris)
        if hasattr(m,"t"): m.sn=SN
    for (a,b,c,n,col,sl,*_),nn in zip(tris,SN):
        v0=sub(a,cam)
        if dot(n,v0)>=0: continue
        g=GLOW[col] if sl in("Pal","Wheel") else 0; gl=.45 if sl=="Paint" or col=="glass" else .12 if col in("gold","steel","tread") else 0; P=[]
        for v,q in((v0,nn[0]),(sub(b,cam),nn[1]),(sub(c,cam),nn[2])):
            P.append((dot(v,r),dot(v,u),dot(v,f),lum(q,g,unit(v) or f if gl else f,gl)))
        if P[0][2]<NEAR and P[1][2]<NEAR and P[2][2]<NEAR: continue
        if min(p[2] for p in P)<NEAR:
            Q=[]
            for i in range(3):
                p,q=P[i],P[(i+1)%3]
                if p[2]>=NEAR: Q.append(p)
                if (p[2]>=NEAR)!=(q[2]>=NEAR): t=(NEAR-p[2])/(q[2]-p[2]); Q.append(tuple(x+(y-x)*t for x,y in zip(p,q)))
            P=Q
        S=[(w/2+p[0]*k/p[2],h/2-p[1]*k/p[2]) for p in P]
        y0=max(0,math.ceil(min(s[1] for s in S)-.5)); y1=min(h-1,math.floor(max(s[1] for s in S)-.5))
        if y0>y1 or max(s[0] for s in S)<0 or min(s[0] for s in S)>w: continue
        # 1/Tiefe ist im Bild linear: aus der Ebenengleichung
        N=(dot(n,r),dot(n,u),dot(n,f)); D=dot(n,v0)
        if abs(D)<1e-6: continue
        zx=N[0]/k/D; zy=-N[1]/k/D; zc=N[2]/D-zx*w/2-zy*h/2
        base=paint if sl=="Paint" else trim if sl=="Trim" else COL[col]
        px=lut(tuple(base),g,int(min(1,sum(p[2] for p in P)/len(P)/fog/.55)*16) if fog else 0); E=len(S)
        # Helligkeit linear ueber das Bild (reicht fuer die Vorschau)
        (ax_,ay_),(bx_,by_),(cx_,cy_)=S[0],S[1],S[2]; de=(bx_-ax_)*(cy_-ay_)-(cx_-ax_)*(by_-ay_); l0,l1,l2=P[0][3],P[1][3],P[2][3]
        if abs(de)<1e-6: lx=ly=0
        else: lx=((l1-l0)*(cy_-ay_)-(l2-l0)*(by_-ay_))/de; ly=((l2-l0)*(bx_-ax_)-(l1-l0)*(cx_-ax_))/de
        lmin,lmax=min(p[3] for p in P),max(p[3] for p in P); const=lmax-lmin<1
        for y in range(y0,y1+1):
            yy=y+.5; X=[]
            for i in range(E):
                (ax,ay),(bx,by)=S[i],S[(i+1)%E]
                if (ay<=yy)!=(by<=yy): X.append(ax+(bx-ax)*(yy-ay)/(by-ay))
            if len(X)<2: continue
            xa=max(0,math.ceil(min(X)-.5)); xb=min(w-1,math.floor(max(X)-.5))
            if xa>xb: continue
            row=Z[y]; im=img[y]; z=zc+zy*yy+zx*(xa+.5)
            if const:
                c1=px[int(l0)]
                for x in range(xa,xb+1):
                    if z>row[x]: row[x]=z; im[3*x:3*x+3]=c1
                    z+=zx
            else:
                l=l0+lx*(xa+.5-ax_)+ly*(yy-ay_)
                for x in range(xa,xb+1):
                    if z>row[x]: row[x]=z; im[3*x:3*x+3]=px[int(lmin if l<lmin else lmax if l>lmax else l)]
                    z+=zx; l+=lx
    I=Image.frombytes("RGB",(w,h),b"".join(img)); return I.resize((W,H),Image.LANCZOS) if ss!=1 else I
def around(m,yaw,pitch,dist=2.0,fov=35,**k):
    # Kamera um das Modell, yaw = Seite, von der aus geschaut wird (0 = von vorn, +x)
    V=[v for t in m.t for v in t[:3]]; lo=[min(v[i] for v in V) for i in range(3)]; hi=[max(v[i] for v in V) for i in range(3)]
    c=[(a+b)/2 for a,b in zip(lo,hi)]; R=math.dist(lo,hi)/2*dist/math.tan(math.radians(fov/2))/1.6; y,p=math.radians(yaw),math.radians(pitch)
    return render(m,(c[0]+R*math.cos(y)*math.cos(p),c[1]+R*math.sin(y)*math.cos(p),c[2]+R*math.sin(p)),c,fov=fov,fog=0,**k)
def tile(I,path,cols=3):
    w,h=I[0].size; S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)))
    for i,x in enumerate(I): S.paste(x,(i%cols*w,i//cols*h))
    S.save(path); return S
def figure(m,x,y,yaw=0):
    # Spielfigur 180 cm als Massstab
    m.box(x,y,0,30,46,85,"blue",yaw); m.box(x,y,85,32,56,62,"steel",yaw); m.cyl(x,y,147,15,33,"cream",n=8)
def plot(cars=True):
    import world as w; from cars import CARS
    p=w.floor().add(w.build()).add(w.parking())
    for i in range(8): p.add(w.stand(),7260,-2310+i*660,0)
    for i,g in enumerate(w.GAR): p.add(w.container() if i<3 else w.lock(),g,2620 if i<3 else 2330,0,90 if i<3 else 0)
    p.add(w.container(),*w.OFFER,0,0)
    if cars:
        T=w.oval(w.RAD); pc=["white","blue","purple","yellow","red"]
        for i,(x,y,z,yaw) in enumerate(w.STALLS): p.add(CARS[i%10],x,y,z,yaw,1,["white","sky","purple","yellow","red"][i%5])
        for i in range(0,30,3):
            a,b=T[i],T[(i+1)%30]; p.add(CARS[(i//3)%10],(a[0]+b[0])/2,(a[1]+b[1])/2,0,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),1,pc[i//3%5])
    figure(p,900,150); return p
VIEWS=dict(eingang=((-900,-150,330),(3000,100,180),85),garagen=((1500,300,260),(1500,2600,220),95),laster=((1500,-300,260),(1500,-2600,300),95),strecke=((2650,500,260),(5350,-200,200),85),
 kurve=((3050,1350,260),(6500,-300,150),85),tribuene=((5000,-300,350),(7600,900,250),85),rampe=((2150,-1450,260),(1350,-2600,200),85),knopf=((950,-900,260),(500,-1800,250),80),
 zurueck=((3000,300,300),(0,-200,200),90),turm=((2100,1100,260),(3400,2500,350),85),oben=((-1500,-3600,3600),(3900,300,0),75),oben2=((8300,4200,3300),(3300,-300,0),75))
PARK=dict(ausgabe=((2600,350,330),(3500,330,20),85),einfahrt=((3650,310,260),(5000,310,130),85),beste=((2650,760,280),(3300,890,170),85),gasse=((5350,1150,260),(5350,-900,110),85),naechste=((5330,20,260),(4700,5,190),80),platznah=((5350,-420,170),(4860,-760,40),75),reihe=((5250,250,240),(5900,-500,60),90),oben=((3300,-2300,1700),(5400,0,0),75))
def plots(path="view_plot.png",names=None,W=900,H=560,views=None,**k):
    p=plot(); return tile([render(p,c,t,W,H,f,**k) for n,(c,t,f) in (views or VIEWS).items() if not names or n in names],path,2)
if __name__=="__main__":
    import sys,time; t=time.time(); park=sys.argv[2:3]==["parken"]; plots(sys.argv[1] if len(sys.argv)>1 else "view_plot.png",None if park else sys.argv[2:] or None,views=PARK if park else None); print(round(time.time()-t,1),"s")
