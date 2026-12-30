import re
for a in sorted(S.get_all_level_actors(),key=lambda a:a.get_actor_label()):
    l=a.get_actor_label()
    if re.match(r"P1_Intro",l): q=a.get_actor_location(); f=a.get_actor_forward_vector(); out.append(f"{l} {q.x:.0f} {q.y:.0f} {q.z:.0f} {q.x+f.x*1000:.0f} {q.y+f.y*1000:.0f} {q.z+f.z*1000:.0f}")
"\n".join(out)
