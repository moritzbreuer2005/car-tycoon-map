# Better Seats (Rahmen, Knopfring, Knopf, Tafel, Zahlen) ein Stueck in Blickrichtung vorruecken. STEP in cm, DO=False zaehlt nur.
import math
AU=unreal.GeometryScript_AssetUtils; Q=unreal.GeometryScript_MeshQueries; Li=unreal.GeometryScript_List; D=al(); c=math.sqrt(.5); px,py=3050,-1500; dx,dy=-STEP*c,STEP*c
def inside(p):
    X,Y_=p.x-px,p.y-py; ox=px+X*c-Y_*c; oy=py+X*c+Y_*c
    return (3288<ox<3347 and -1752<oy<-1248 and -4<p.z<452) or (math.hypot(X,Y_)<116 and -4<p.z<70)
for nm in("SM_PlotBuild","SM_PlotFloor"):
    s=unreal.load_asset(f"{R}/Meshes/{nm}"); m=unreal.DynamicMesh(); o=unreal.GeometryScriptMeshReadLOD(); o.set_editor_property("lod_type",unreal.GeometryScriptLODType.SOURCE_MODEL); o.set_editor_property("lod_index",0)
    AU.copy_mesh_from_static_mesh(s,m,unreal.GeometryScriptCopyMeshFromAssetOptions(),o)
    V_=Li.convert_vector_list_to_array(Q.get_all_vertex_positions(m,False)[1]); T=Li.convert_triangle_list_to_array(Q.get_all_triangle_indices(m,False)[1]); I={i for i,v in enumerate(V_) if inside(v)}
    full=[t for t in T if t.x in I and t.y in I and t.z in I]; part=[t for t in T if 0<sum(k in I for k in(t.x,t.y,t.z))<3]; out.append(f"{nm} Tris {len(T)} ganz {len(full)} halb {len(part)}")
    if DO and full and not part:
        for i in I: v=V_[i]; unreal.GeometryScript_MeshEdits.set_vertex_position(m,i,unreal.Vector(v.x+dx,v.y+dy,v.z))
        w=unreal.GeometryScriptMeshWriteLOD(); w.set_editor_property("lod_index",0); op=unreal.GeometryScriptCopyMeshToAssetOptions()
        for k in("enable_recompute_normals","enable_recompute_tangents","replace_materials","emit_transaction"): op.set_editor_property(k,False)
        r=AU.copy_mesh_to_static_mesh(m,s,op,w); out.append(str(r[-1] if isinstance(r,tuple) else r)); E.save_loaded_asset(s,False)
for l in sorted(D):
    if l.startswith("P1_") and "Seats" in l: t=D[l].get_actor_location(); out.append(f"{l} {t.x:.0f} {t.y:.0f} {t.z:.0f}")
if DO:
    for p in range(6):
        k=1 if PLOTS[p][2]==0 else -1
        for l in D:
            if l.startswith(f"P{p+1}_") and "Seats" in l: t=D[l].get_actor_location(); D[l].modify(); D[l].set_actor_location(V(t.x+k*dx,t.y+k*dy,t.z),False,True)
"\n".join(out)
