# Kartenrand: importiert models/out_edge (14 Modelle) in zwei Stapeln. Wiederholbar. Vorher muss 10a.py gelaufen sein (Palette, M_Pal, MI_Paint_*).
#   run.sh 17_edge_import.py             Stapel 1 (0-9)
#   run.sh 17_edge_import.py "TEIL=1"    Stapel 2 (10-13)
# Danach 18_lods.py ('ONLY="Edge"'), dann 24_edge.py.
import os,json
TEIL=globals().get("TEIL",0); SRC="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out_edge/"; at=unreal.AssetToolsHelpers.get_asset_tools()
for n in("M_Pal","MI_Paint_Common"): assert E.does_asset_exist(f"{R}/Materials/{n}"), "Material fehlt: "+n
def opts():
    # wie 10a.py: ohne eigene Pipeline legt der Import EntityPrefabs an und baut dabei Verse (Absturz am 29.12.2026)
    p=unreal.InterchangeGenericAssetsPipeline()
    p.get_editor_property("material_pipeline").set_editor_property("import_materials",False)
    p.get_editor_property("mesh_pipeline").set_editor_property("collision",False)
    o=unreal.InterchangePipelineStackOverride(); o.add_pipeline(p); return o
def task(n):
    t=unreal.AssetImportTask()
    for k,v in dict(filename=f"{SRC}SM_{n}.obj",destination_path=R+"/Meshes",destination_name="SM_"+n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    t.options=opts(); return t
box=json.load(open(SRC+"edge_layout.json"))["box"]; names=sorted(box)[TEIL*10:TEIL*10+10]
t0=time.time(); at.import_asset_tasks([task(n) for n in names]); out.append(f"{len(names)} in {time.time()-t0:.1f}s")
M={"Paint":"MI_Paint_Common","Pal":"M_Pal"}
for n in names:
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}")
    if not s: out.append("FEHLT "+n); continue
    b=s.get_bounding_box(); w=[round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)]
    out.append(f"{n} {s.get_num_triangles(0)} Dreiecke {[str(x.material_slot_name) for x in s.static_materials]} "+("Masse stimmen" if all(abs(p-q)<4 for p,q in zip(w,box[n])) else f"MASSE FALSCH {w} statt {box[n]}"))
    s.modify()
    for i,x in enumerate(s.static_materials): s.set_material(i,unreal.load_asset(f"{R}/Materials/{M[str(x.material_slot_name)]}"))
    g=s.get_editor_property("body_setup"); g.modify(); g.set_editor_property("collision_trace_flag",unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    z=f"{R}/Meshes/SM_{n}1"
    if E.does_asset_exist(z) and unreal.load_asset(z).get_class().get_name()=="EntityPrefab": E.delete_asset(z)
    E.save_loaded_asset(s,False)
"\n".join(out)
