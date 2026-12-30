# Unsichtbare Waende um die Insel, damit niemand uebers Wasser oder aus der Welt laeuft. Wiederholbar.
drop([f"Wall_{i}" for i in range(1,5)])
for i,(x,y,sx,sy) in enumerate(((-15900,300,1,306),(15900,300,1,306),(0,-14950,318,1),(0,15600,318,1))):
    a=mesh(f"Wall_{i+1}","Cube",(x,y,2000),(sx,sy,44),None,folder="Rand",collision=True)
    a.set_actor_hidden_in_game(True); c=a.static_mesh_component; c.set_collision_profile_name("InvisibleWall"); c.set_editor_property("cast_shadow",False); a.set_is_temporarily_hidden_in_editor(True)
    o,e=a.get_actor_bounds(False); out.append(f"{a.get_actor_label()} {o.x-e.x:.0f}..{o.x+e.x:.0f} {o.y-e.y:.0f}..{o.y+e.y:.0f} {c.get_collision_profile_name()} {a.get_editor_property('hidden')}")
"\n".join(out)
