LO,HI=18,28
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
at.import_asset_tasks([task("T_Palette.png","/Textures","T_Palette")])
tx=unreal.load_asset(R+"/Textures/T_Palette")
for k,v in dict(compression_settings=unreal.TextureCompressionSettings.TC_BC7,filter=unreal.TextureFilter.TF_NEAREST).items():
    try: tx.set_editor_property(k,v)
    except Exception as e: out.append(f"{k} {e}"[:120])
def newmat(n):
    p=f"{R}/Materials/{n}"
    if E.does_asset_exist(p): return unreal.load_asset(p),False
    return at.create_asset(n,R+"/Materials",unreal.Material,unreal.MaterialFactoryNew()),True
def ex(m,c,x,y,**k):
    e=L.create_material_expression(m,getattr(unreal,"MaterialExpression"+c),x,y)
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
C=L.connect_material_expressions; O=L.connect_material_property
m,new=newmat("M_Pal")
if new:
    s=ex(m,"TextureSample",-700,0,texture=tx); g=ex(m,"ScalarParameter",-700,300,parameter_name="Glow",default_value=2.5); b=ex(m,"ScalarParameter",-700,400,parameter_name="Base",default_value=0.06)
    a=ex(m,"Multiply",-450,250); d=ex(m,"Add",-300,300); x=ex(m,"Multiply",-120,200); r=ex(m,"Constant",-120,400,r=.7)
    out.append(str([C(s,"A",a,"A"),C(g,"",a,"B"),C(a,"",d,"A"),C(b,"",d,"B"),C(s,"RGB",x,"A"),C(d,"",x,"B"),O(s,"RGB",P.MP_BASE_COLOR),O(x,"",P.MP_EMISSIVE_COLOR),O(r,"",P.MP_ROUGHNESS)])); L.recompile_material(m)
q,new=newmat("M_Paint")
if new:
    c=ex(q,"VectorParameter",-600,0,parameter_name="Color",default_value=unreal.LinearColor(.8,.8,.8,1)); g=ex(q,"ScalarParameter",-600,250,parameter_name="Glow",default_value=.08); x=ex(q,"Multiply",-300,150)
    r=ex(q,"ScalarParameter",-600,350,parameter_name="Rough",default_value=.35); t=ex(q,"ScalarParameter",-600,450,parameter_name="Metal",default_value=0.0)
    out.append(str([C(c,"",x,"A"),C(g,"",x,"B"),O(c,"",P.MP_BASE_COLOR),O(x,"",P.MP_EMISSIVE_COLOR),O(r,"",P.MP_ROUGHNESS),O(t,"",P.MP_METALLIC)])); L.recompile_material(q)
lin=lambda h:[((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)<11 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4)]
MI=dict(Paint_Common=("F2F4FA",.08,.35,0),Paint_Rare=("3FA9FF",.1,.35,0),Paint_Epic=("A349FF",.12,.35,0),Paint_Legendary=("FFB400",.12,.35,0),Paint_Mythic=("FF3B3B",.15,.3,0),Paint_Golden=("FFC21A",.35,.25,.5),Paint_Diamond=("7DF3FF",.6,.15,.2),
 Series_Street=("5FBF3F",.1,.6,0),Series_Drift=("FF6FC8",.1,.6,0),Series_Sport=("2F7BFF",.1,.6,0))
for n,(h,g,r,t) in MI.items():
    p=f"{R}/Materials/MI_{n}"
    i=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset("MI_"+n,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    L.set_material_instance_parent(i,q); L.set_material_instance_vector_parameter_value(i,"Color",unreal.LinearColor(*lin(h),1))
    for k,v in(("Glow",g),("Rough",r),("Metal",t)): L.set_material_instance_scalar_parameter_value(i,k,v)
    L.update_material_instance(i)
names=[f[3:-4] for f in sorted(os.listdir(SRC)) if f.endswith(".obj")][LO:HI]
t0=time.time(); at.import_asset_tasks([task(f"SM_{n}.obj","/Meshes","SM_"+n) for n in names]); out.append(f"{len(names)} in {time.time()-t0:.1f}s")
for n in names:
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}")
    if not s: out.append("FEHLT "+n); continue
    b=s.get_bounding_box(); out.append(f"{n} {s.get_num_triangles(0)} Dreiecke "+str([round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)])+" "+str([str(x.material_slot_name) for x in s.static_materials]))
M={"Paint":"MI_Paint_Common","Trim":"MI_Series_Street","Pal":"M_Pal"}
for n in names:
    s=unreal.load_asset(f"{R}/Meshes/SM_{n}"); s.modify()
    for i,x in enumerate(s.static_materials): s.set_material(i,unreal.load_asset(f"{R}/Materials/{M[str(x.material_slot_name)]}"))
    b=s.get_editor_property("body_setup"); b.modify()
    if n.startswith("Car"): unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).remove_collisions(s); b.set_editor_property("collision_trace_flag",unreal.CollisionTraceFlag.CTF_USE_DEFAULT)  # Autos ohne Kollision, wie in 15_props.py
    else: b.set_editor_property("collision_trace_flag",unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    # der Import legt daneben ein ungenutztes EntityPrefab an
    z=f"{R}/Meshes/SM_{n}1"
    if E.does_asset_exist(z) and unreal.load_asset(z).get_class().get_name()=="EntityPrefab": E.delete_asset(z)
    E.save_loaded_asset(s,False)
E.save_directory(R,True,True)
out.append(str([a.split(".")[-1] for a in E.list_assets(R+"/Meshes",True)]))
"\n".join(out)
