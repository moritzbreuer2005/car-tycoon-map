# Schilderbilder, Material, Bildflaeche und BP_Sign. Wiederholbar. Vorher: py -3.12 12_signs_prep.py
import os
SRC="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/signs_out/"; at=unreal.AssetToolsHelpers.get_asset_tools(); L=unreal.MaterialEditingLibrary; P=unreal.MaterialProperty; BL=unreal.BlueprintEditorLibrary
def task(f,d,n):
    t=unreal.AssetImportTask()
    for k,v in dict(filename=SRC+f,destination_path=R+d,destination_name=n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    return t
N=sorted(f[2:-4] for f in os.listdir(SRC) if f.startswith("T_sign") and globals().get("ONLYSIGN","") in f)
at.import_asset_tasks([task(f"T_{n}.png","/Textures","T_"+n) for n in N])
if not E.does_asset_exist(R+"/Meshes/SM_SignFace"): 
    t=task("SM_SignFace.obj","/Meshes","SM_SignFace"); p=unreal.InterchangeGenericAssetsPipeline(); p.get_editor_property("material_pipeline").set_editor_property("import_materials",False)
    o=unreal.InterchangePipelineStackOverride(); o.add_pipeline(p); t.options=o; at.import_asset_tasks([t])
mp=R+"/Materials/M_Sign"
if not E.does_asset_exist(mp):
    m=at.create_asset("M_Sign",R+"/Materials",unreal.Material,unreal.MaterialFactoryNew()); m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_MASKED)
    s=L.create_material_expression(m,unreal.MaterialExpressionTextureSampleParameter2D,-700,0); s.set_editor_property("parameter_name","Tex"); s.set_editor_property("texture",unreal.load_asset(f"{R}/Textures/T_{N[0]}"))
    g=L.create_material_expression(m,unreal.MaterialExpressionScalarParameter,-700,300); g.set_editor_property("parameter_name","Glow"); g.set_editor_property("default_value",.3)
    x=L.create_material_expression(m,unreal.MaterialExpressionMultiply,-350,200); r=L.create_material_expression(m,unreal.MaterialExpressionConstant,-350,400); r.set_editor_property("r",.8)
    out.append(str([L.connect_material_expressions(s,"RGB",x,"A"),L.connect_material_expressions(g,"",x,"B"),L.connect_material_property(s,"RGB",P.MP_BASE_COLOR),L.connect_material_property(s,"A",P.MP_OPACITY_MASK),L.connect_material_property(x,"",P.MP_EMISSIVE_COLOR),L.connect_material_property(r,"",P.MP_ROUGHNESS)])); L.recompile_material(m)
m=unreal.load_asset(mp)
for n in N:
    p=f"{R}/Materials/MI_{n}"; i=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset("MI_"+n,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    L.set_material_instance_parent(i,m); L.set_material_instance_texture_parameter_value(i,"Tex",unreal.load_asset(f"{R}/Textures/T_{n}")); L.update_material_instance(i)
f=unreal.load_asset(R+"/Meshes/SM_SignFace"); f.set_material(0,unreal.load_asset(R+"/Materials/MI_sign_garage_empty")); b=f.get_bounding_box(); out.append(str([round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)]))
bp=R+"/Props/BP_Sign"
if not E.does_asset_exist(bp):
    q=unreal.BlueprintFactory(); q.set_editor_property("parent_class",unreal.BuildingProp); at.create_asset("BP_Sign",R+"/Props",unreal.Blueprint,q)
b=unreal.load_asset(bp); BL.compile_blueprint(b); d=unreal.get_default_object(b.generated_class()); d.set_editor_property("static_mesh",f); c=d.static_mesh_component; c.set_static_mesh(f); c.set_collision_profile_name("NoCollision"); BL.compile_blueprint(b)
E.save_directory(R,True,True); out.append(f"{len(N)} Schilder"); "\n".join(out)
