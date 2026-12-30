for n in("Plaza","PlotBuild","PlotFloor","Car0","Car9","Fx6_8","Fx10_8","Fx6_3","AdStand"):
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}")
    if not s: out.append("fehlt "+n); continue
    b=s.get_editor_property("body_setup"); g=b.get_editor_property("agg_geom") if b else None
    out.append(f"{n} LOD {[s.get_num_triangles(i) for i in range(s.get_num_lods())]} coll {b and b.get_editor_property('collision_trace_flag')} simple {unreal.EditorStaticMeshLibrary.get_simple_collision_count(s) if hasattr(unreal,'EditorStaticMeshLibrary') else '?'}")
D=al()
for l in("P1_Ad_1","P1_Car_01","W_Ad_1_1","Final_1","W_Plaza","W_Floor_1","W_Build_1"):
    a=D[l]; c=a.get_components_by_class(unreal.StaticMeshComponent); out.append(f"{l} {a.get_class().get_name()} {a.get_actor_location()} "+str([(str(x.get_collision_profile_name()),str(x.get_collision_enabled())) for x in c]))
from collections import Counter
out.append(str(Counter(re.sub(r"_\d+","_#",l) for l in D if not re.match(r"P\d_",l)) if 0 else sorted({l.rstrip("0123456789") for l in D if l.startswith(("W_","Edge_","Wall"))})))
"\n".join(out)
