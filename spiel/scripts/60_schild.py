# Nur lesen: Lage aller Teile um Better Seats und Rebirth, Platz 1
D=al()
for l in sorted(D):
    if l.startswith("P1_") and any(w in l for w in("Seats","Rebirth","Track","Truck")) and not "TrackLevel_" in l:
        a=D[l]; t=a.get_actor_location(); r=a.get_actor_rotation(); c=a.get_actor_scale3d()
        out.append(f"{l:26} {t.x:8.0f} {t.y:8.0f} {t.z:6.0f} yaw {r.yaw:6.1f} pitch {r.pitch:5.1f} s {c.x:.2f},{c.y:.2f},{c.z:.2f}")
out.append(str([(l,round(D[l].get_actor_location().x),round(D[l].get_actor_location().y),round(D[l].get_actor_rotation().yaw)) for l in D if "PlotBuild" in l or l.endswith("_Build") or "W_Plot" in l]))
"\n".join(out)
