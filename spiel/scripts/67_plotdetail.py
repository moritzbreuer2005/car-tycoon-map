# SM_PlotDetail auf jedes Grundstueck legen, genau wie SM_PlotBuild dort liegt. Wiederholbar.
D=al(); P=[(l,a) for l,a in D.items() if a.get_component_by_class(unreal.StaticMeshComponent) and a.get_component_by_class(unreal.StaticMeshComponent).static_mesh and a.get_component_by_class(unreal.StaticMeshComponent).static_mesh.get_name()=="SM_PlotBuild"]
drop([l for l in D if l.startswith("PlotDetail_")]); s=unreal.load_asset(R+"/Meshes/SM_PlotDetail"); assert s and len(P)==6,len(P)
for i,(l,a) in enumerate(sorted(P)):
    t=a.get_actor_transform(); n=S.spawn_actor_from_object(s,t.translation,t.rotation.rotator()); n.set_actor_scale3d(t.scale3d); n.set_actor_label(f"PlotDetail_{i+1}"); n.set_folder_path(a.get_folder_path())
    c=n.get_component_by_class(unreal.StaticMeshComponent); c.set_editor_property("ld_max_draw_distance",16000.0); out.append(f"{l} -> PlotDetail_{i+1} {t.translation}")
"\n".join(out)
