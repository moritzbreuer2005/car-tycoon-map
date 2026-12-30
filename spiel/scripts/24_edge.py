# Kartenrand aufstellen: alles "Edge_*" im Ordner "Rand". Wiederholbar (loescht vorher Edge_*). Orte kommen aus models/edge.py (py -3.12 edge.py bau).
# Ersetzt die 44 zufaelligen Palmen W_Tree_* aus 20_world.py; nach 20_world.py also immer noch einmal laufen lassen.
import json
D=json.load(open("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out_edge/edge_layout.json")); MAX=70000
assert not D["gesperrt"], "Rand ragt in gesperrte Flaechen: "+str(D["gesperrt"])
fehlt=[n for n in sorted({t[1] for t in D["teile"]}) if not E.does_asset_exist(f"{R}/Meshes/SM_{n}")]; assert not fehlt, "Erst 17_edge_import.py: "+str(fehlt)
S.destroy_actors([a for a in S.get_all_level_actors() if a.get_actor_label().startswith(("Edge_","W_Tree_"))])
tri={n:unreal.load_asset(f"{R}/Meshes/SM_{n}").get_num_triangles(0) for n in {t[1] for t in D["teile"]}}; su=0; n=0; weg=0
for l,m,x,y,z,yaw,k,lack,nah in sorted(D["teile"],key=lambda t:t[1]=="Tree"):  # Palmen zuletzt: sie entfallen zuerst, wenn die Grenze erreicht ist
    if m=="Tree" and su+tri[m]>MAX: weg+=1; continue
    a=sm(l,m,(x,y,z),yaw,"Rand/"+l.split("_")[1],1,shadow=nah and m!="EdgeWater"); a.set_actor_scale3d(V(*k)); c=a.static_mesh_component; su+=tri[m]; n+=1
    if not nah: c.set_collision_profile_name("NoCollision")
    if lack: c.set_material(next(i for i,q in enumerate(c.static_mesh.static_materials) if str(q.material_slot_name)=="Paint"),unreal.load_asset(f"{R}/Materials/MI_Paint_{lack}"))
    try: a.set_editor_property("is_spatially_loaded",False)  # Kulisse darf beim Laufen nicht ausgeblendet werden
    except Exception as e: out.append(str(e)[:80]) if n==1 else None
out.append(f"{n} Randteile, {su} Dreiecke (Grenze {MAX}), {weg} Palmen weggelassen"); "\n".join(out)
