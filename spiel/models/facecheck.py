# Prueft die echten Bildflaechen aus scripts/40_devices.py: nichts davor (bis 200 cm), Tafel dahinter gross genug. py -3.12 facecheck.py
import math,re,json
import world as w
src=open("../scripts/40_devices.py",encoding="utf-8").read(); WHITE=YEL=0; UP=lambda k,l:{}
FACE=eval(re.search(r'FACE=(\{.*?\n "Pity".*?\})\n',src,re.S).group(1)); B={"Best":w.BESTSIGN,"ParkInfo":w.PARKSIGN,"PARKING (Tor)":w.PARKING}
L=[(k,v[1],v[2],v[3],v[4],v[5]) for k,v in FACE.items()]+[(k,*v) for k,v in B.items()]+[(f"Garage {i+1}",g,2250,425,-90,210) for i,g in enumerate(w.GAR)]
m=w.build().add(w.parking()).add(w.floor()); bad=0
for n,x,y,z,fa,H in L:
    r=math.radians(fa); f=(math.cos(r),math.sin(r)); W=H*8/9; hit=set(); back=[]
    for t in m.t:
        q=[((v[0]-x)*f[0]+(v[1]-y)*f[1],-(v[0]-x)*f[1]+(v[1]-y)*f[0],v[2]-z) for v in t[:3]]
        if min(p[0] for p in q)<200 and max(p[0] for p in q)>8.5 and max(p[1] for p in q)>-W+1 and min(p[1] for p in q)<W-1 and max(p[2] for p in q)>-H/2+1 and min(p[2] for p in q)<H/2-1: hit.add((t[4],tuple(round(sum(v[k] for v in t[:3])/3) for k in range(3))))
        elif all(-60<p[0]<8.5 for p in q) and all(abs(p[1])<W*1.7 and abs(p[2])<H*1.1 for p in q) and t[3][0]*f[0]+t[3][1]*f[1]>.9: back+=q
    bad+=bool(hit); print(n,"frei" if not hit else sorted(hit)[:4],"| Bild +-%d x +-%d, Tafel %s, vorn bei %.1f"%(W,H/2,[round(g(p[k] for p in back)) for k in(1,2) for g in(min,max)] if back else "FEHLT",max(p[0] for p in back) if back else 0))
print("belegt",bad)
