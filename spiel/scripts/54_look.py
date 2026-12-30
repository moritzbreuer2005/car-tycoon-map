# Nur lesen: alles, was nicht zu einem Platz gehoert, mit Ort, Groesse und Modell
import re
for a in S.get_all_level_actors():
    l=a.get_actor_label(); q=a.get_actor_location(); m=""
    if re.match(r"P\d_",l) or max(abs(q.x),abs(q.y))>14000: continue
    c=getattr(a,"static_mesh_component",None)
    if c and c.static_mesh: m=c.static_mesh.get_name()
    b=a.get_actor_bounds(False); out.append(f"{l} | {m or a.get_class().get_name()} | {q.x:.0f},{q.y:.0f},{q.z:.0f} yaw {a.get_actor_rotation().yaw:.0f} k {a.get_actor_scale3d().x:.2f} | halb {b[1].x:.0f},{b[1].y:.0f},{b[1].z:.0f} | {a.get_folder_path()}")
out.sort()
"\n".join(out)
