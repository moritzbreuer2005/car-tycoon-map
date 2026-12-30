for n,k in(("P4_AdFace_1",212),("P4_AdFace_2",137)):
    c=al()[n].static_mesh_component; c.set_material(0,unreal.load_asset(f"{R}/Materials/MI_look_{k:03d}")); out.append(str(c.get_material(0).get_name()))
"\n".join(out)
