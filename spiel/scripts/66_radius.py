for a in sorted(S.get_all_level_actors(),key=lambda a:a.get_actor_label()):
    l=a.get_actor_label()
    if l.startswith("Edge_"):
        c,e=a.get_actor_bounds(False); n=str(a.static_mesh_component.get_collision_profile_name())
        if max(abs(c.x)-e.x,abs(c.y)-e.y)<17500: out.append(f"{l} x {c.x-e.x:.0f}..{c.x+e.x:.0f} y {c.y-e.y:.0f}..{c.y+e.y:.0f} {n}")
"\n".join(out)
