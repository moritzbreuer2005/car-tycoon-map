# Prueft, ob wichtige Flaechen frei bleiben: 250 cm um jeden Knopf, Ausgabe, Garagen, Fahrspur, Bildflaechen der Schilder.
import math
import world as w
from geo import *
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy; t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)); return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def dist(p,t):
    q=t[:3]; s=[(q[(i+1)%3][0]-q[i][0])*(p[1]-q[i][1])-(q[(i+1)%3][1]-q[i][1])*(p[0]-q[i][0]) for i in range(3)]
    if min(s)>0 or max(s)<0: return 0
    return min(seg(p,q[i],q[(i+1)%3]) for i in range(3))
m=w.build().add(w.parking())
for n,p in {**w.BTN,'BEST':w.BEST,'NEXTCARS':w.PARKBTN}.items():
    L=[(dist(p,t),t[4],tuple(round(sum(v[k] for v in t[:3])/3) for k in range(3))) for t in m.t if max(v[2] for v in t[:3])>12 and min(v[2] for v in t[:3])<240]
    L=sorted(x for x in L if x[0]>60 and x[0]<250); print(n,"frei" if not L else [(round(a),b,c) for a,b,c in L[:3]])
def inbox(name,x0,y0,z0,x1,y1,z1):
    H=[t for t in m.t if all(max(v[k] for v in t[:3])>a and min(v[k] for v in t[:3])<b for k,(a,b) in enumerate(((x0,x1),(y0,y1),(z0,z1))))]
    print(name,"frei" if not H else {(t[4],tuple(round(sum(v[k] for v in t[:3])/3) for k in range(3))) for t in H[:4]})
X,Y=w.OFFER; inbox("Ausgabe laengs",X-350,Y-160,5,X+350,Y+160,325); inbox("Ausgabe quer",X-160,Y-350,5,X+160,Y+340,325)
for i,g in enumerate(w.GAR): inbox(f"Garage {i+1}",g-122,2375,5,g+122,2830,240)
bad=[t for t in m.t if min(v[2] for v in t[:3])<220 and max(v[2] for v in t[:3])>8 and any(abs(math.hypot(v[0]-w.TC[0],max(0,abs(v[1])-w.HS))-w.RAD)<180 for v in t[:3])]
print("Fahrspur","frei" if not bad else bad[:3])
for n,x,y,z,h,yaw in(("Truck",478,-1800,145,240,90),("Luck",900,-1700,130,200,90),("Auto",2100,-1700,130,200,90),("Rebirth",2650,-1800,130,300,90),("Track",3300,1800,130,300,180),("Seats",3300,-1950,130,300,180),("Album",150,-1050,130,260,45),*((n,*S[:3],S[4]*9/10,S[3]) for n,S in(("BEST",w.BESTSIGN),("NEXTCARS",w.PARKSIGN),("PARKING",w.PARKING)))):
    r=math.radians(yaw); f=(math.cos(r),math.sin(r)); W=h*8/9; H=[]
    for t in m.t:
        q=[((v[0]-x)*f[0]+(v[1]-y)*f[1],-(v[0]-x)*f[1]+(v[1]-y)*f[0],v[2]) for v in t[:3]]
        if min(v[0] for v in q)<200 and max(v[0] for v in q)>8 and max(v[1] for v in q)>-W and min(v[1] for v in q)<W and max(v[2] for v in q)>z and min(v[2] for v in q)<z+h: H.append((t[4],tuple(round(sum(v[k] for v in t[:3])/3) for k in range(3))))
    print("Bild",n,"frei" if not H else set(H[:5]))

# Parkplatz: Autos 480 x 210 stehen frei, 120 cm Laufweg rundum, Gasse, Einfahrt, Spur
def zone(name,x0,y0,x1,y1,z0=16,z1=230):
    H=[t for t in m.t if min(v[2] for v in t[:3])<z1 and max(v[2] for v in t[:3])>z0 and max(v[0] for v in t[:3])>x0 and min(v[0] for v in t[:3])<x1 and max(v[1] for v in t[:3])>y0 and min(v[1] for v in t[:3])<y1]
    print(name,"frei" if not H else {(t[4],tuple(round(sum(v[k] for v in t[:3])/3) for k in range(3))) for t in H[:4]})
for i,(x,y,z,yaw) in enumerate(w.STALLS):
    zone(f"Stellplatz {i+1}",x-240,y-105,x+240,y+105); s=1 if yaw==0 else -1; zone(f"Laufweg {i+1}",*sorted((x-s*240,x+s*360))[:1],y-225,sorted((x-s*240,x+s*360))[1],y+225)
    for j,(a,b,_,_) in enumerate(w.STALLS[:i]):
        if abs(a-x)<480 and abs(b-y)-210<120: print("Abstand zu klein",j+1,i+1,abs(b-y)-210)
gx=[x for x,_,_,_ in w.STALLS]; zone("Gasse",min(gx)+240,-1200,max(gx)-240,1200); print("Gasse breit",max(gx)-min(gx)-480)
zone("Einfahrt",3500,w.GATE-130,4900,w.GATE+130,16,285)
far=lambda v:abs(math.hypot(v[0]-w.TC[0],max(0,abs(v[1])-w.HS))-w.RAD)
bad=[t for t in m.t if min(v[2] for v in t[:3])<230 and max(v[2] for v in t[:3])>12 and min(far(v) for v in t[:3])<230]; print("Spur mit Rand","frei" if not bad else bad[:3])
q=min(math.dist(w.PARKBTN,(a+u,b+v)) for a,b,_,_ in w.STALLS for u in range(-240,241,20) for v in(-105,105)); print("NEXTCARS bis zum naechsten Auto",round(q)," BEST bis NEXTCARS",round(math.dist(w.BEST,w.PARKBTN)))
