# Ein BuildingProp-Blueprint je beweglichem Modell. Ohne Kollision, damit fahrende Autos niemanden schieben.
at=unreal.AssetToolsHelpers.get_asset_tools(); SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); BL=unreal.BlueprintEditorLibrary
for bn,mn in dict(Car="Car0",Container="Container",Lock="Lock",Stand="Stand",Convoy="Convoy",Marker=None).items():
    m=unreal.load_asset(f"{R}/Meshes/SM_{mn}") if mn else unreal.load_asset("/Engine/BasicShapes/Cube"); bp=f"{R}/Props/BP_{bn}"
    if not E.does_asset_exist(bp):
        f=unreal.BlueprintFactory(); f.set_editor_property("parent_class",unreal.BuildingProp); at.create_asset("BP_"+bn,R+"/Props",unreal.Blueprint,f)
    b=unreal.load_asset(bp); BL.compile_blueprint(b); d=unreal.get_default_object(b.generated_class()); d.set_editor_property("static_mesh",m); c=d.static_mesh_component; c.set_static_mesh(m)
    if bn not in("Lock","Stand","Convoy"): c.set_collision_profile_name("NoCollision")
    BL.compile_blueprint(b); E.save_loaded_asset(b,False); out.append(f"BP_{bn} {d.get_editor_property('static_mesh').get_name()} {c.get_collision_profile_name()}")
# Container fahren durch Spieler hindurch: ohne Huelle im Modell nehmen sie niemanden mit.
for mn in [f"Car{i}" for i in range(10)]+["Container"]:
    m=unreal.load_asset(f"{R}/Meshes/SM_{mn}"); SMS.remove_collisions(m); m.get_editor_property("body_setup").set_editor_property("collision_trace_flag",unreal.CollisionTraceFlag.CTF_USE_DEFAULT); E.save_loaded_asset(m,False); out.append(f"{mn} Huellen {SMS.get_simple_collision_count(m)}")
"\n".join(out)
