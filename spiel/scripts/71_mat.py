for l,a in sorted(al().items()):
    if "Face_Auto" in l or l.endswith("Face_Garage_1") or l.endswith("Face_Track"):
        c=a.get_components_by_class(unreal.StaticMeshComponent); out.append(f"{l} {a.get_class().get_name()} "+" | ".join(f"{x.get_name()}:{x.get_material(0).get_name()}" for x in c))
"\n".join(out)
