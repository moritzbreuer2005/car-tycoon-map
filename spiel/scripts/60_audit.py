# Pruefung im Level: Namen doppelt, Kameras, Startpunkte, Klaenge
from collections import Counter
C=Counter(a.get_actor_label() for a in S.get_all_level_actors()); out.append("doppelt "+str([k for k,v in C.items() if v>1]))
A=al()
for l in("Race_Cam_Start","Race_Cam_End","Spawn_1","Spawn_6","P1_Home","P4_Home"):
    a=A[l]; out.append(f"{l} {a.get_actor_location()} {a.get_actor_rotation().yaw:.0f} {a.get_actor_rotation().pitch:.0f}")
for l in("Race_Cam_Start","Spawn_1"):
    out.append("--"+l); 
    for o in await options(A[l]): out.append(f"{o['name']}={o['currentValue']} [{o['minValue']}..{o['maxValue']}] {'/'.join(v['value'] for v in o['allowedValues'])[:130]}")
out.append(str([a.get_actor_label() for a in S.get_all_level_actors() if "Spawner" in a.get_class().get_name() or "PlayerStart" in a.get_class().get_name()]))
"\n".join(out)
