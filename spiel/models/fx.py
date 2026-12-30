# Sonderautos: 5 Neon, 6 Chrom, 7 Lava, 8 Galaxie. Grundauto + Anbauteile + Effekte als Modell. Bewegt wird alles im Material (scripts/55_fx.py).
# Slots: Paint, Pal, Fx (leuchtet, undurchsichtig), Aura (durchsichtig am Boden).
# Fx-UV: Feld der Palette T_FxPal, darin a = Phase oder Abstand von der Flammenwurzel, b = Art der Bewegung
import math,random,os,sys
import cars; from geo import *
FXP=dict(white="FFFFFF",red="FF2A2A",orange="FF7A1A",yellow="FFD83A",gold="FFB81F",lime="9CFF3A",green="2BFF7A",mint="4DFFD0",cyan="2FE6FF",blue="3A7BFF",violet="8A3DFF",purple="C04DFF",pink="FF5FD0",magenta="FF2FA0",rose="FFA8D8",ice="BFF3FF")
FIX=list(FXP); STEADY,FLAME,ORBIT,BOLT,SLOW=.1,.3,.5,.7,.9; GLOW,RING=.25,.75
# je Auto zwei Leitfarben (Wuensche des Besitzers fuer die Farbthemen) und eine Glanzfarbe
THEME=[("cyan","pink","yellow"),("red","orange","gold"),("blue","orange","ice"),("yellow","orange","red"),("purple","rose","pink"),("magenta","mint","cyan"),("green","lime","gold"),("magenta","gold","white"),("violet","cyan","purple"),("magenta","orange","cyan")]
class F(M):
    def fx(s,p,c,a,b=STEADY,slot="Fx",out=None):
        # Dreieck oder Viereck; a = Zahl oder Liste je Ecke
        A=a if isinstance(a,(list,tuple)) else [a]*len(p); n=newell(p)
        if not n: return
        if out and dot(n,out)<0: p=p[::-1]; A=A[::-1]; n=tuple(-x for x in n)
        for i in range(1,len(p)-1): s.t.append((p[0],p[i],p[i+1],n,c,slot,((A[0],b),(A[i],b),(A[i+1],b))))
    def tube(s,P,R,c,A,b,n=6,cap=True):
        # Schlauch durch die Punkte P mit den Radien R
        Q=[]
        for i,p in enumerate(P):
            d=unit(sub(P[min(i+1,len(P)-1)],P[max(i-1,0)])); u=unit(cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))); v=cross(u,d); Q.append([tuple(p[k]+R[i]*(u[k]*math.cos(t)+v[k]*math.sin(t)) for k in range(3)) for t in(2*math.pi*j/n for j in range(n))])
        for i in range(len(P)-1):
            for j in range(n):
                q=[Q[i][j],Q[i][(j+1)%n],Q[i+1][(j+1)%n],Q[i+1][j]]; m=tuple(sum(v[k] for v in q)/4-(P[i][k]+P[i+1][k])/2 for k in range(3)); s.fx(q,c,[A[i],A[i],A[i+1],A[i+1]],b,out=m)
    def write2(s,path,name):
        sl=[x for x in("Paint","Pal","Fx","Aura","Wheel") if any(t[5]==x for t in s.t)]; N_=smooth(s.t); V={};N={};U={};o=["o "+name];G=[]; ix=lambda d,k:d.setdefault(k,len(d)+1)
        for g in sl:
            G.append("usemtl "+g)
            for t,(na,nb,nc) in zip(s.t,N_):
                if t[5]!=g: continue
                if g=="Wheel": i=IDX[t[4]]; uv=[((i%8+.5+.44*x/46)/8+(f[0] if f else 0),1-(i//8+.5+.44*z/46)/8) for x,z,*f in t[6]]
                elif len(t)>6: i=FIX.index(t[4]); uv=[((i%8+.06+.88*a)/8,1-(i//8+b)/8) for a,b in t[6]]
                else: i=IDX[t[4]]; uv=[((i%8+.5)/8,1-(i//8+.5)/8)]*3
                a,b,c=t[:3]
                G.append("f "+" ".join(f"{ix(V,(round(p[0],2),round(-p[1],2),round(p[2],2)))}/{ix(U,(round(u[0],5),round(u[1],5)))}/{ix(N,(round(n[0],3),round(-n[1],3),round(n[2],3)))}" for p,u,n in((a,uv[0],na),(c,uv[2],nc),(b,uv[1],nb))))
        o+=["v %g %g %g"%v for v in V]+["vt %.5f %.5f"%u for u in U]+["vn %g %g %g"%n for n in N]+G; open(path,"w").write("\n".join(o)+"\n"); return sl,len(s.t)
def dims(m):
    V=[v for t in m.t for v in t[:3]]; lo=[min(v[k] for v in V) for k in range(3)]; hi=[max(v[k] for v in V) for k in range(3)]
    return dict(back=lo[0],front=hi[0],w=max(abs(v[1]) for v in V if v[2]<90),top=hi[2])
WB=[(118,32),(131,35),(136,35),(143,38),(125,33),(127,35),(135,37),(124,37),(136,38),(138,38),(142,40)]
def flame(m,x,y,z,l,r,c1,c2,c3="yellow",up=0,n=6):
    # Flammenstoss nach hinten (oder schraeg hoch): aussen, Mitte, heller Kern
    for k,c,rr,ll in((0,c1,1,1),(1,c2,.68,.74),(2,c3,.38,.5)):
        P=[(x-l*ll*t+(k*2.5),y,z+up*l*ll*t) for t in(0,.18,.5,1)]; m.tube(P,[r*rr*q for q in(.55,1,.62,.02)],c,[.02,.18*ll,.5*ll,ll],FLAME,n)
def star(m,x,y,z,r,c,ph,b=ORBIT,yaw=0):
    # flacher Fuenfzack mit Dicke, steht hochkant und zeigt nach aussen
    ca,sa=math.cos(yaw),math.sin(yaw); P=[(r*(1 if i%2==0 else .43)*math.sin(math.pi*i/5),r*(1 if i%2==0 else .43)*math.cos(math.pi*i/5)) for i in range(10)]; W=lambda u,v,d:(x-sa*u+ca*d,y+ca*u+sa*d,z+v)
    for s in(-1,1):
        for i in range(10): m.fx([W(0,0,s*r*.32),W(*P[i],0),W(*P[(i+1)%10],0)],c,ph,b,out=(ca*s,sa*s,0))
def gem(m,x,y,z,r,h,c,ph,b=SLOW,n=4):
    R=[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for i in range(n):
        a,q=R[i],R[(i+1)%n]; o=((a[0]+q[0])/2-x,(a[1]+q[1])/2-y,0); m.fx([a,q,(x,y,z+h)],c,ph,b,out=o); m.fx([a,q,(x,y,z-h*.7)],c,ph,b,out=o)
def bolt(m,P,c,ph,w=3.2):
    # Zickzack
    r=random.Random(int(ph*1000)+7); Q=[P[0]]
    for a,b in zip(P,P[1:]):
        for t in(.33,.66): Q.append(tuple(a[k]+(b[k]-a[k])*t+r.uniform(-15,15) for k in range(3)))
        Q.append(b)
    m.tube(Q,[w*(1-.75*i/(len(Q)-1)) for i in range(len(Q))],c,[ph]*len(Q),BOLT,3)
def aura(m,D,c,grow=62,ring=None,n=24):
    # Schein am Boden, dazu auslaufende Ringe
    rx,ry=(D["front"]-D["back"])/2,D["w"]; cx=(D["front"]+D["back"])/2
    def oval(z,g0,c,b,k0):
        for i in range(n):
            t,u=2*math.pi*i/n,2*math.pi*(i+1)/n; p=lambda q,k:(cx+(rx+g0)*k*math.copysign(abs(math.cos(q))**.7,math.cos(q)),(ry+g0)*k*math.copysign(abs(math.sin(q))**.7,math.sin(q)),z)
            m.fx([p(t,k0),p(u,k0),p(u,1),p(t,1)],c,[0,0,1,1],b,"Aura",(0,0,1))
    oval(3,grow,c,GLOW,.45)
    if ring: oval(5,grow+110,ring,RING,.35)
def hoop(m,x,y,z,r,w,c,s,ph=.5,n=16):
    # Leuchtring auf der Felge
    for i in range(n):
        t,u=2*math.pi*i/n,2*math.pi*(i+1)/n; p=lambda q,rr:(x+rr*math.cos(q),y,z+rr*math.sin(q)); m.fx([p(t,r),p(u,r),p(u,r-w),p(t,r-w)],c,ph,STEADY,out=(0,s,0))
def bar(m,x,y,z,sx,sy,sz,c,ph=.5,b=STEADY):
    X=[x-sx/2,x+sx/2]; Y_=[y-sy/2,y+sy/2]; Z=[z,z+sz]
    for k,(A,B_) in enumerate(((Y_,Z),(X,Z),(X,Y_))):
        for s in(0,1):
            f=[(0,0),(1,0),(1,1),(0,1)]; v=[X,Y_,Z][k][s]
            q=[(v,A[i],B_[j]) if k==0 else (A[i],v,B_[j]) if k==1 else (A[i],B_[j],v) for i,j in f]; m.fx(q,c,ph,b,out=tuple((2*s-1) if i==k else 0 for i in range(3)))
def helix(m,D,c,ph,turns=1.35,r=3.4,rise=.95,a0=0,n=34):
    # Energieband, das sich ums Auto windet
    rx=(D["front"]-D["back"])/2+38; ry=rx*.86; P=[(rx*math.cos(a0+turns*2*math.pi*i/n),ry*math.sin(a0+turns*2*math.pi*i/n),12+rise*150*i/n) for i in range(n+1)]
    m.tube(P,[r*math.sin(math.pi*min(1,max(.03,i/n)))+.3 for i in range(n+1)],c,[ph]*(n+1),ORBIT,4)
def reach(T,x,s,z):
    # wie weit die Karosserie an der Stelle x, z zur Seite s reicht (Strahl quer durch alle Dreiecke)
    best=0
    for a,b,c in(t[:3] for t in T):
        if min(a[0],b[0],c[0])>x or max(a[0],b[0],c[0])<x or min(a[2],b[2],c[2])>z or max(a[2],b[2],c[2])<z: continue
        d=(b[0]-a[0])*(c[2]-a[2])-(c[0]-a[0])*(b[2]-a[2])
        if abs(d)<1e-6: continue
        u=((x-a[0])*(c[2]-a[2])-(c[0]-a[0])*(z-a[2]))/d; v=((b[0]-a[0])*(z-a[2])-(x-a[0])*(b[2]-a[2]))/d
        if u>=-.001 and v>=-.001 and u+v<=1.001: best=max(best,s*(a[1]+(b[1]-a[1])*u+(c[1]-a[1])*v))
    return best
def fin(m,D,h=26,c="dark",glow=None):
    # Heckfinne und Diffusor
    b=D["back"]
    for y in(-.42,-.14,.14,.42): m.box(b+16,y*D["w"]*1.25,11,34,3.5,17,c)
    if glow: bar(m,b-1,0,15,3,D["w"]*1.1,3.5,glow)
def spikes(m,D,c1,c2,k=1,n=5):
    # gluehende Zacken auf Dach und Kotfluegeln
    for s in(-1,1):
        for i in range(n):
            x=D["back"]+40+i*17; r=6.5*k; h=(30-3.5*i)*k; y=s*(D["w"]-13); z=80
            Q=[(x+r,y,z-6),(x-r,y+4*s,z-6),(x-r,y-6*s,z-6)]; T=(x-13*k,y+7*s,z+h)
            for a,b in zip(Q,Q[1:]+Q[:1]): m.fx([a,b,T],c1 if i%2 else c2,[.2,.2,.9],STEADY,out=((a[0]+b[0])/2-x,(a[1]+b[1])/2-y,.2))
def build(i,st,base=None,theme=None):
    A,B_,C=theme or THEME[i]; g=base or cars.CARS[i]; m=F(); m.t=list(g.t); D=dims(m); c,r=WB[i]; w=D["w"]; b=D["back"]; boss=i==10; rnd=random.Random(i*10+st)
    wy=[max(abs(p[1]) for t in g.t if t[5]=="Wheel" and len(t[6][0])>2 for p in t[:3] if (p[0]>0)==v)-1.7 for v in(0,1)]   # Reifenflanke hinten, vorn
    hull=[t for t in g.t if t[5]!="Wheel"]
    def side(col,h=4,z=19,x0=-c*.52,x1=c*.52,n=8,d=2.2):
        # Leuchtstreifen, der genau auf der Karosserie liegt
        for s in(-1,1):
            P=[]
            for i in range(n+1): x=x0+(x1-x0)*i/n; P.append([(x,s*(reach(hull,x,s,q)+d),q) for q in(z,z+h)])
            for a,b in zip(P,P[1:]):
                m.fx([a[0],b[0],b[1],a[1]],col,.3,out=(0,s,0))
                for k,o in((0,-1),(1,1)): m.fx([a[k],b[k],(b[k][0],b[k][1]-s*(d+1),b[k][2]),(a[k][0],a[k][1]-s*(d+1),a[k][2])],col,.3,out=(0,0,o))
    wheels=lambda col,q=0:[hoop(m,x,s*(wy[x>0]+1+q),r,r*.95,r*.15,col,s,n=24) for x in(-c,c) for s in(-1,1)]
    ex=[(b+6,s*w*.45,22) for s in(-1,1)]
    if st==3:
        # leichte Fassung: Episch bis Mythisch ueberall, die Sonderfarben auf Strecke und Parkplatz. Das Material blendet Blitze und Sterne aus
        aura(m,D,A,48); side(A); wheels(B_)
        for p in ex: flame(m,*p,58,9,A,B_,"white",n=5)
        for v in(1,-1): bolt(m,[(c,v*(w+5),72),(0,v*(w+13),94),(-c,v*(w+5),78)],C,.2 if v>0 else .6)
        for k in range(6): t=2*math.pi*k/6; star(m,(D["front"]+6)*math.cos(t),(w+34)*math.sin(t),96+26*(k%2),13,(A,B_,C)[k%3],k/6,SLOW,t)
    if st==5:
        aura(m,D,A); side(A); helix(m,D,A,.3,1.1); bolt(m,[(c,w+6,70),(0,w+16,96),(-c,w+6,74)],B_,.2); bolt(m,[(c,-w-6,74),(10,-w-16,60),(-c,-w-6,80)],B_,.6); wheels(B_); fin(m,D,glow=B_); bar(m,D["front"]-3,0,12,4,w*1.2,3.5,A)
        for p in ex: flame(m,*p,44,8,A,B_,"white")
    if st==6:
        aura(m,D,B_,70); side(A,5); wheels(A); fin(m,D,glow=A)
        for p in ex: flame(m,*p,66,11,B_,A,"white")
        helix(m,D,A,.2,1.1); helix(m,D,B_,.7,1.1,a0=math.pi)
        # Leitlinien ueber Haube und Dach, Funken hinter den Raedern
        side(B_,2.4,52,-c*.85,c*.65,12)
        for k in range(12): gem(m,b-20-rnd.uniform(0,90),rnd.uniform(-1,1)*w,rnd.uniform(14,62),rnd.uniform(2,3.6),rnd.uniform(4,7),C,rnd.random(),FLAME)
        bolt(m,[(c,w+6,70),(0,w+16,96),(-c,w+6,74)],A,.2); bolt(m,[(c,-w-6,74),(10,-w-16,60),(-c,-w-6,80)],A,.6)
    if st==7:
        aura(m,D,B_,84,A); side(B_,6); wheels(C); fin(m,D,glow=C); spikes(m,D,A,B_)
        for p in ex: flame(m,*p,120,16,A,B_,C)
        for x in(-c,c):
            for s in(-1,1): flame(m,x-r*.5,s*(wy[x>0]+4),r*1.15,58,9,A,B_,C,up=.42,n=5)
        for s in(-1,1): flame(m,c*.45,s*w*.4,74,52,8,A,B_,C,up=.7,n=5)
        for k in range(16): t=rnd.uniform(0,6.28); q=rnd.uniform(1.05,1.35); gem(m,q*D["front"]*math.cos(t),q*D["front"]*.85*math.sin(t),rnd.uniform(15,165),rnd.uniform(2.4,5),rnd.uniform(4,9),rnd.choice((A,B_,C)),rnd.random(),SLOW)
    if st==8:
        aura(m,D,A,105,C if not boss else "white"); side(C,6); wheels(C); fin(m,D,glow=A); L=200 if boss else 160
        for p in ex: flame(m,*p,L,21,A,B_,"white",n=7)
        if boss: flame(m,b+8,0,40,L*1.15,17,"violet","cyan","white",n=7)
        for x in(-c,c):
            for s in(-1,1): flame(m,x-r*.5,s*(wy[x>0]+4),r*1.1,64,10,B_,A,"white",up=.38,n=5)
        helix(m,D,A,.2); helix(m,D,C,.7,a0=math.pi)
        if boss: helix(m,D,"gold",.45,a0=math.pi/2,rise=1.25,r=4.5); spikes(m,D,"gold","white",1.15); n=14
        else: n=9
        R=D["front"]+58
        for k in range(n):
            t=2*math.pi*k/n; col=(A,B_,C,"white")[k%4] if not boss else list(FXP)[1:][k%15]; z=70+55*math.sin(k*2.4); star(m,R*math.cos(t),R*math.sin(t),z+22,15 if k%2 else 21,col,k/n,ORBIT,t)
        for k in range(9 if not boss else 14): t=rnd.uniform(0,6.28); q=rnd.uniform(.95,1.2)*D["front"]; gem(m,q*math.cos(t),q*.9*math.sin(t),rnd.uniform(40,190),rnd.uniform(5,8.5),rnd.uniform(12,20),(A,C,"ice")[k%3],rnd.random(),SLOW)
        for k,(u,v) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))): bolt(m,[(u*c,v*(w+6),r*2),(u*c*.4,v*(w+20),104),(-u*20,v*w*.5,D["top"]+26)],("white",C)[k%2],.1+.23*k)
        if boss:
            # Krone aus Licht ueber dem Dach
            for k in range(8): t=2*math.pi*k/8; gem(m,-30+46*math.cos(t),46*math.sin(t),D["top"]+44,7,19,"gold" if k%2 else "white",k/8,ORBIT)
    return m
def boss():
    # 10 der letzte Wagen: noch flacher und breiter als alle anderen, eigene Karosserie
    c=cars; X=c.car(500,218,[(-1,82,90,.98),(-.5,90,99,1),(-.12,76,89,.96),(.36,68,79,.93),(.78,56,63,.92),(1,38,43,.88)],(-.46,-.14,.08,.48,121),284,40,"gold",10,None,"gold",
        [c.lip("gold",17),c.lights("hood",0,.66,46,32),c.grille(23,11,.7,"black",2,"gold"),c.brand("gus",42,None,7.5,40,"navy"),c.diff(5),c.tail("bar",70,.7,12,9),c.wing(152,-.88,1.0,"white",cars.P,52),c.wing(112,-.95,.8,"dark",depth=30,ends=False),c.intakes(-.2,42,92,31),c.band(25,33,"gold",-.38,.38),c.stripes(.3,.95,16,7,"gold"),c.stripes(-.95,-.5,16,7,"gold"),c.slats(-.86,-.55,5,.42),c.scoop(.12,10,54,60),c.pipes(.45,2)],nose=(24,2),kind="y",cp=-.5)
    return X
def view_copy(m,paint=None):
    # fuer die Vorschau: Effektfarben als eigene Namen in der Palette
    o=M(); o.t=[(t[0],t[1],t[2],t[3],("fx_"+t[4]) if t[5]=="Fx" else t[4],"Pal" if t[5] in("Fx","Wheel") else t[5]) for t in m.t if t[5]!="Aura"]; return o
def ALL():
    for st in(3,5,6,7,8):
        for i in range(10): yield i,st,build(i,st)
    yield 10,8,build(10,8,boss(),("red","gold","magenta"))
if __name__=="__main__":
    from PIL import Image,ImageDraw
    os.makedirs("out_fx",exist_ok=True); im=Image.new("RGB",(256,256)); d=ImageDraw.Draw(im)
    for i,n in enumerate(FIX): h=FXP[n]; d.rectangle([i%8*32,i//8*32,i%8*32+31,i//8*32+31],fill=tuple(int(h[k:k+2],16) for k in(0,2,4)))
    im.save("out_fx/T_FxPal.png"); mx=0
    for i,st,m in ALL():
        n=f"Fx{i}_{st}"; s,k=m.write2(f"out_fx/SM_{n}.obj","SM_"+n); mx=max(mx,k)
    import world; print("Plaza",world.plaza().write("out_fx/SM_Plaza.obj","SM_Plaza"))
    k=boss(); mini=M(); mini.t=[(*[tuple(v*.15 for v in p) for p in t[:3]],*t[3:5],"Pal" if t[5]=="Wheel" else t[5]) for t in k.t if not(t[5]=="Wheel" and len(t[6][0])>2)]; mini.write("out_fx/SM_Mini10.obj","SM_Mini10")
    print("51 Modelle, hoechstens",mx,"Dreiecke",len(k.t))
