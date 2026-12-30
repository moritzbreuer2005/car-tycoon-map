A=al()
for l in("P1_Sign_Owner","P1_Sign_Container","P1_Sign_Truck","P1_Sign_Pad","P1_Sign_Garage_1"):
    a=A[l]; w=[c for c in a.get_components_by_class(unreal.WidgetComponent)][0]; b,e=a.get_actor_bounds(False); q=w.get_world_location(); f=w.get_forward_vector(); p=a.get_actor_location()
    out.append(f"{l} actor {p.x:.0f},{p.y:.0f},{p.z:.0f} yaw {a.get_actor_rotation().yaw:.0f} scale {a.get_actor_scale3d().x:.2f} | bounds {b.x:.0f},{b.y:.0f},{b.z:.0f} ext {e.x:.0f},{e.y:.0f},{e.z:.0f} | text {q.x:.1f},{q.y:.1f},{q.z:.1f} fwd {f.x:.2f},{f.y:.2f} vis {w.is_visible()}")
for l,a in A.items():
    if l.startswith("P1_Face_") and l.split("_")[-1] in("Truck","Pad","1") or l in("P1Face_Truck","P1Face_Pad","P1Face_Garage_1"):
        p=a.get_actor_location(); out.append(f"{l} {p.x:.1f},{p.y:.1f},{p.z:.1f} yaw {a.get_actor_rotation().yaw:.0f}")
"\n".join(out)
