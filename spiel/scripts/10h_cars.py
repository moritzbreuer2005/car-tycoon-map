# Nur Autos und Randteile neu einlesen. DIR = Ordner in models/, NAMES = Liste ohne SM_. Materialien, Kollision und Bodeneinstellung bleiben wie vorher.
import os
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/"+DIR+"/"; at=unreal.AssetToolsHelpers.get_asset_tools(); SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
def task(n):
    # Ohne eigene Pipeline legt der Import EntityPrefabs an und baut dabei Verse (Absturz am 29.12.2026)
    p=unreal.InterchangeGenericAssetsPipeline(); p.get_editor_property("material_pipeline").set_editor_property("import_materials",False); p.get_editor_property("mesh_pipeline").set_editor_property("collision",False)
    p.get_editor_property("common_meshes_properties").set_editor_property("recompute_normals",False)
    o=unreal.InterchangePipelineStackOverride(); o.add_pipeline(p); t=unreal.AssetImportTask()
    for k,v in dict(filename=f"{B}SM_{n}.obj",destination_path=R+"/Meshes",destination_name="SM_"+n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    t.options=o; return t
OLD={}
for n in NAMES:
    p_=f"{R}/Meshes/SM_{n}"; assert os.path.exists(f"{B}SM_{n}.obj"),n
    if n=="PlotDetail" and not E.does_asset_exist(p_): p_=f"{R}/Meshes/SM_PlotBuild"  # neues Teil: Material und Kollisionsart vom Grundstueck
    s=unreal.load_asset(p_); assert s,n
    OLD[n]=({str(x.material_slot_name):x.material_interface for x in s.static_materials},s.get_editor_property("body_setup").get_editor_property("collision_trace_flag"),SMS.get_simple_collision_count(s),s.get_num_triangles(0))
at.import_asset_tasks([task(n) for n in NAMES])
for n in NAMES:
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}"); M_,flag,boxes,tri=OLD[n]; s.modify(); sl=[str(x.material_slot_name) for x in s.static_materials]; WS=unreal.load_asset(R+"/Materials/MI_WheelStill"); M_["Wheel"]=WS if "Wheel" in sl else M_["Pal"]; assert set(sl)<=set(M_) and set(M_)-{"Wheel"}<=set(sl),(n,sl,list(M_)); assert "Wheel" not in sl or sl.index("Wheel")==len(sl)-1,(n,sl)
    for i,x in enumerate(sl): s.set_material(i,M_[x])
    SMS.remove_collisions(s)
    if boxes: SMS.add_simple_collisions(s,unreal.ScriptCollisionShapeType.BOX)
    s.get_editor_property("body_setup").set_editor_property("collision_trace_flag",flag)
    z=f"{R}/Meshes/SM_{n}1"
    if E.does_asset_exist(z) and unreal.load_asset(z).get_class().get_name()=="EntityPrefab": E.delete_asset(z)
    E.save_loaded_asset(s,False); b=s.get_bounding_box(); out.append(f"{n} {[round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)]} {tri} -> {s.get_num_triangles(0)} Kisten {boxes} -> {SMS.get_simple_collision_count(s)}")
"\n".join(out)
