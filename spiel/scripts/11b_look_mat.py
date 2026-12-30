# Je Auto-Bild ein Material fuer Schilder (dunkelblauer Grund, Bild darauf), Bombe importieren, neue Modelle und Partyklang
import os
L=unreal.MaterialEditingLibrary; at=unreal.AssetToolsHelpers.get_asset_tools(); MP=unreal.MaterialProperty; B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"
def imp(f,d,n):
    t=unreal.AssetImportTask()
    for k,v in dict(filename=B+f,destination_path=R+d,destination_name=n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    return t
at.import_asset_tasks([imp("look_out/T_phone_ic_bomb.png","/Textures","T_phone_ic_bomb"),imp("sounds/S_Party.wav","/Sounds","S_Party")])
t=unreal.load_asset(f"{R}/Textures/T_phone_ic_bomb")
for k,v in dict(compression_settings=unreal.TextureCompressionSettings.TC_BC7,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,lod_group=unreal.TextureGroup.TEXTUREGROUP_UI,never_stream=True).items(): t.set_editor_property(k,v)
mp=f"{R}/Materials/M_Look"
if not E.does_asset_exist(mp):
    m=at.create_asset("M_Look",R+"/Materials",unreal.Material,unreal.MaterialFactoryNew()); s=L.create_material_expression(m,unreal.MaterialExpressionTextureSampleParameter2D,-700,0); s.set_editor_property("parameter_name","Tex"); s.set_editor_property("texture",unreal.load_asset(f"{R}/Textures/T_look_000"))
    c=L.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-700,300); c.set_editor_property("constant",unreal.LinearColor(.012,.045,.19,1)); q=L.create_material_expression(m,unreal.MaterialExpressionLinearInterpolate,-400,100)
    g=L.create_material_expression(m,unreal.MaterialExpressionConstant,-400,350); g.set_editor_property("r",.45); x=L.create_material_expression(m,unreal.MaterialExpressionMultiply,-200,250); r=L.create_material_expression(m,unreal.MaterialExpressionConstant,-200,400); r.set_editor_property("r",.8)
    ok=[L.connect_material_expressions(c,"",q,"A"),L.connect_material_expressions(s,"RGB",q,"B"),L.connect_material_expressions(s,"A",q,"Alpha"),L.connect_material_expressions(q,"",x,"A"),L.connect_material_expressions(g,"",x,"B"),L.connect_material_property(q,"",MP.MP_BASE_COLOR),L.connect_material_property(x,"",MP.MP_EMISSIVE_COLOR),L.connect_material_property(r,"",MP.MP_ROUGHNESS)]
    out.append(str(ok)); L.recompile_material(m)
m=unreal.load_asset(mp); n=0
for i in range(A0,A1):
    p=f"{R}/Materials/MI_look_{i:03d}"; k=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset(f"MI_look_{i:03d}",R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    L.set_material_instance_parent(k,m); L.set_material_instance_texture_parameter_value(k,"Tex",unreal.load_asset(f"{R}/Textures/T_look_{i:03d}")); L.update_material_instance(k); n+=1
out.append(f"{n} Materialien"); "\n".join(out)
