# Nur lesen: Sperren und die Teile des Grundstuecks um das Schild Better Seats
from collections import defaultdict
SC=unreal.SourceControl; D=al()
L=[R+"/Meshes/SM_PlotBuild"]
def st(p):
    q=SC.query_file_state(p,True); return f"other {q.is_checked_out_other} {q.checked_out_other} mine {q.is_checked_out} edit {q.can_edit} cur {q.is_current}"
try: out.append("PlotBuild: "+st(L[0]))
except Exception as e: out.append("SC "+str(e))
for l in ["W_Plaza"]+[f"P{p}_{n}" for p in(1,4) for n in("Face_Seats","Sign_Seats","Sign_SeatsLevel")]:
    try: out.append(l+": "+st(unreal.Paths.convert_relative_path_to_full(D[l].get_package().get_name()) if 0 else D[l].get_package().get_name()))
    except Exception as e: out.append(l+" "+str(e)[:120])
s=unreal.load_asset(L[0]); AU=unreal.GeometryScript_AssetUtils
for lod in range(s.get_num_lods()):
    m=unreal.DynamicMesh(); o=unreal.GeometryScriptMeshReadLOD(); o.set_editor_property("lod_type",unreal.GeometryScriptLODType.RENDER_DATA); o.set_editor_property("lod_index",lod)
    r=AU.copy_mesh_from_static_mesh(s,m,unreal.GeometryScriptCopyMeshFromAssetOptions(),o)
    V=unreal.GeometryScript_List.convert_vector_list_to_array(unreal.GeometryScript_MeshQueries.get_all_vertex_positions(m,False)[1])
    T=unreal.GeometryScript_List.convert_triangle_list_to_array(unreal.GeometryScript_MeshQueries.get_all_triangle_indices(m,False)[1])
    P=[(round(v.x,1),round(v.y,1),round(v.z,1)) for v in V]; F={}
    def fi(a):
        while F.setdefault(a,a)!=a: a=F[a]
        return a
    for t in T: a,b,c=(fi(P[i]) for i in(t.x,t.y,t.z)); F[a]=c; F[fi(b)]=fi(c)
    G=defaultdict(list); 
    for t in T: G[fi(P[t.x])].extend(P[i] for i in(t.x,t.y,t.z))
    out.append(f"LOD {lod} tris {len(T)} teile {len(G)}")
    for g in G.values():
        lo=[min(p[k] for p in g) for k in range(3)]; hi=[max(p[k] for p in g) for k in range(3)]
        if hi[0]>2900 and lo[0]<3500 and hi[1]>-1950 and lo[1]<-1150: out.append(f"  {len(g)//3:4} x {lo[0]:.0f}..{hi[0]:.0f} y {lo[1]:.0f}..{hi[1]:.0f} z {lo[2]:.0f}..{hi[2]:.0f}")
"\n".join(out)
