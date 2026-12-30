# Nur lesen: wo der Rahmen von Better Seats in SM_PlotBuild steckt, als zusammenhaengende Teile
D=al(); out.append(str([(l,a.get_class().get_name()) for l,a in D.items() if a.get_class().get_name()=="StaticMeshActor"][:40]))
s=unreal.load_asset(R+"/Meshes/SM_PlotBuild"); out.append(f"LODs {s.get_num_lods()} Tris {s.get_num_triangles(0)} Slots {len(s.static_materials)} Bounds {s.get_bounds()}")
out.append(str(hasattr(unreal,"GeometryScript_AssetUtils")))
b=D["P1_Btn_Seats"].get_attach_parent_actor(); out.append(str(b and b.get_actor_label()))
for l,a in D.items():
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m=c.static_mesh
        if m and m.get_name() in("SM_PlotBuild",):
            t=c.get_world_transform(); out.append(f"{l} {t.translation.x:.0f},{t.translation.y:.0f},{t.translation.z:.0f} yaw {t.rotation.rotator().yaw:.0f} s {t.scale3d.x:.2f}")
"\n".join(out)
