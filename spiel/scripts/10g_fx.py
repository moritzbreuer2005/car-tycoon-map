# Sonderautos aus models/out_fx: LO,HI Paket, ONLYNEW Namensfilter
LO,HI=globals().get("LO",0),globals().get("HI",99)
# Importiert models/out. Wiederholbar.
import os,json
R=project_root()+"CarArt"; assert "5bbb4952" in R; SRC="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out/"
at=unreal.AssetToolsHelpers.get_asset_tools(); E=unreal.EditorAssetLibrary; L=unreal.MaterialEditingLibrary; P=unreal.MaterialProperty; out=[]
def opts():
    # Ohne eigene Pipeline legt der Import EntityPrefabs an und baut dabei Verse (Absturz am 29.12.2026)
    p=unreal.InterchangeGenericAssetsPipeline(); 
    p.get_editor_property("material_pipeline").set_editor_property("import_materials",False)
    p.get_editor_property("mesh_pipeline").set_editor_property("collision",False)
    try: p.get_editor_property("common_meshes_properties").set_editor_property("recompute_normals",False)  # weiche Normalen aus der OBJ behalten
    except Exception as e: out.append("Normalen: "+str(e)[:120])
    o=unreal.InterchangePipelineStackOverride(); o.add_pipeline(p); return o
def task(f,d,n):
    t=unreal.AssetImportTask()
    for k,v in dict(filename=SRC+f,destination_path=R+d,destination_name=n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    if f.endswith(".obj"): t.options=opts()
    return t
SRC=SRC.replace("/out/","/out_fx/"); SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
names=[f[3:-4] for f in sorted(os.listdir(SRC)) if f.endswith(".obj") and globals().get("ONLYNEW","Fx") in f][LO:HI]
at.import_asset_tasks([task(f"SM_{n}.obj","/Meshes","SM_"+n) for n in names])
for n in names:
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}")
    if not s: out.append("FEHLT "+n); continue
    s.modify(); st=n.split("_")[-1]; car=n[2:].split("_")[0]; rb="Rainbow" if st=="8" else ""
    M=dict(Pal="M_Pal",Wheel="MI_WheelStill",Paint="MI_CarFinal" if car=="10" or n=="Mini10" else "MI_CarEpic" if st=="3" else f"MI_Car{car}_{st}",Fx="MI_Fx"+rb,Aura="MI_Aura"+rb)
    sl=[str(x.material_slot_name) for x in s.static_materials]; assert n=="Mini10" or sl==["Paint","Pal","Fx","Aura","Wheel"],(n,sl)
    for i,x in enumerate(sl): s.set_material(i,unreal.load_asset(f"{R}/Materials/{M[x]}"))
    SMS.remove_collisions(s)
    if n=="Mini10": SMS.add_simple_collisions(s,unreal.ScriptCollisionShapeType.BOX)
    s.get_editor_property("body_setup").set_editor_property("collision_trace_flag",unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE if n=="Plaza" else unreal.CollisionTraceFlag.CTF_USE_DEFAULT)
    z=f"{R}/Meshes/SM_{n}1"
    if E.does_asset_exist(z) and unreal.load_asset(z).get_class().get_name()=="EntityPrefab": E.delete_asset(z)
    E.save_loaded_asset(s,False); b=s.get_bounding_box(); out.append(f"{n} {s.get_num_triangles(0)} {sl} {[round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)]}")
"\n".join(out)
