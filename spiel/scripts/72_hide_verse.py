# Die 8 Verse-Geraete (graue Teile) im Spiel ausblenden und ohne Kollision. Loescht nichts, Verbindungen bleiben.
A=al(); n=0
for l in ["Manager","Sounds"]+[f"Plot_{i}" for i in range(1,7)]:
    a=A.get(l)
    if not a: out.append(l+" fehlt"); continue
    a.modify(); a.set_actor_hidden_in_game(True); a.set_actor_enable_collision(False)
    for c in a.get_components_by_class(unreal.PrimitiveComponent): c.modify(); c.set_hidden_in_game(True); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    n+=bool(a.get_editor_property("hidden")); out.append(f"{l} {len(a.get_components_by_class(unreal.PrimitiveComponent))} Teile")
out.append(f"{n}/8"); "\n".join(out)
