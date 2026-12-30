# Alle Teile zaehlen und die sechs Plaetze mit Platz 1 vergleichen (Ort im Platz, Drehung, Groesse)
import re
from collections import Counter,defaultdict
ALL=S.get_all_level_actors(); D=defaultdict(dict); C=Counter()
for a in ALL:
    l=a.get_actor_label(); m=re.match(r"P(\d)_(.+)",l); C[re.sub(r"\d+","#",l)]+=1
    if m:
        p=int(m.group(1))-1; ox,oy,r=PLOTS[p][:3]; q=a.get_actor_location(); t=math.radians(-r); dx,dy=q.x-ox,q.y-oy
        D[p][m.group(2)]=(round(dx*math.cos(t)-dy*math.sin(t)),round(dx*math.sin(t)+dy*math.cos(t)),round(q.z),round((a.get_actor_rotation().yaw-r)%360)%360,round(a.get_actor_scale3d().x,2))
out.append(f"gesamt {len(ALL)}; je Platz {[len(D[p]) for p in range(6)]}")
for p in range(1,6):
    miss=set(D[0])-set(D[p]); ex=set(D[p])-set(D[0]); dif=[(k,D[0][k],D[p][k]) for k in D[0] if k in D[p] and any(abs(u-v)>2 and not(i==3 and abs(u-v)>=358) for i,(u,v) in enumerate(zip(D[0][k],D[p][k])))]
    out.append(f"Platz {p+1}: fehlt {sorted(miss)} zuviel {sorted(ex)} anders {len(dif)} {dif[:4]}")
out.append(str(sorted(C.items())))
if LIST: out.append("\n".join(f"{k} {v}" for k,v in sorted(D[0].items())))
"\n".join(out)
