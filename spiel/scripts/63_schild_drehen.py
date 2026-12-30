# Better Seats steht schraeg (45 Grad zu Rebirth): Rahmen im Modell, Tafel und beide Zahlen um den Knopf drehen. Laeuft nur einmal.
import math
s=unreal.load_asset(R+"/Meshes/SM_PlotBuild"); AU=unreal.GeometryScript_AssetUtils; Q=unreal.GeometryScript_MeshQueries; Li=unreal.GeometryScript_List; D=al()
out.append("vorher Tris je LOD "+str([s.get_num_triangles(i) for i in range(s.get_num_lods())])+f" Seats yaw {D['P1_Face_Seats'].get_actor_rotation().yaw:.0f}")
def read():
    m=unreal.DynamicMesh(); o=unreal.GeometryScriptMeshReadLOD(); o.set_editor_property("lod_type",unreal.GeometryScriptLODType.SOURCE_MODEL); o.set_editor_property("lod_index",0)
    AU.copy_mesh_from_static_mesh(s,m,unreal.GeometryScriptCopyMeshFromAssetOptions(),o); return m
def drop(m,inside):
    V=Li.convert_vector_list_to_array(Q.get_all_vertex_positions(m,False)[1]); T=Li.convert_triangle_list_to_array(Q.get_all_triangle_indices(m,False)[1]); K=[]
    for i,t in enumerate(T):
        P=[V[k] for k in(t.x,t.y,t.z)]
        if all(3290<p.x<3345 and -1750<p.y<-1250 and -3<p.z<450 for p in P)==inside: K.append(i)
    l=Li.convert_array_to_index_list(K,unreal.GeometryScriptIndexType.TRIANGLE); unreal.GeometryScript_MeshEdits.delete_triangles_from_mesh(m,l,False); return len(K),len(T)
a=read(); n,total=drop(a,True); b=read(); k,_=drop(b,False)
out.append(f"Rahmen {n} von {total}, Rest {k}")
if n==166 and n+k==total and abs(D["P1_Face_Seats"].get_actor_rotation().yaw)>170:
    px,py=3050,-1500; c=math.sqrt(.5); rot=lambda x,y:(px+(x-px)*c+(y-py)*c,py-(x-px)*c+(y-py)*c)
    ox,oy=rot(0,0); X=unreal.Transform(unreal.Vector(ox,oy,0),unreal.Rotator(0,0,-45),unreal.Vector(1,1,1))
    unreal.GeometryScript_MeshEdits.append_mesh(a,b,X)
    out.append("neu "+str(a.get_triangle_count()))
    w=unreal.GeometryScriptMeshWriteLOD(); w.set_editor_property("lod_index",0); op=unreal.GeometryScriptCopyMeshToAssetOptions()
    op.set_editor_property("enable_recompute_normals",False); op.set_editor_property("enable_recompute_tangents",False); op.set_editor_property("replace_materials",False); op.set_editor_property("emit_transaction",False)
    r=AU.copy_mesh_to_static_mesh(a,s,op,w); out.append(str(r[-1] if isinstance(r,tuple) else r)); E.save_loaded_asset(s,False)
    for p in range(1,7):
        q=D[f"P{p}_Btn_Seats"].get_actor_location()
        for nme in("Face_Seats","Sign_Seats","Sign_SeatsLevel"):
            x=D[f"P{p}_{nme}"]; t=x.get_actor_location(); r=x.get_actor_rotation(); dx,dy=t.x-q.x,t.y-q.y
            x.modify(); x.set_actor_location(unreal.Vector(q.x+dx*c+dy*c,q.y-dx*c+dy*c,t.z),False,True); x.set_actor_rotation(unreal.Rotator(r.roll,r.pitch,r.yaw-45),True)
out.append("nachher "+str([s.get_num_triangles(i) for i in range(s.get_num_lods())])+f" yaw {D['P1_Face_Seats'].get_actor_rotation().yaw:.0f}")
"\n".join(out)
