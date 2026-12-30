# Schilder fuer den Performance-Modus: Leuchtanteil 0.75, Licht nur noch 0.35; Bilder immer in voller Schaerfe geladen
L=unreal.MaterialEditingLibrary; P=unreal.MaterialProperty; m=unreal.load_asset(R+"/Materials/M_Sign"); n=0
s=L.get_material_property_input_node(m,P.MP_BASE_COLOR)
if isinstance(s,unreal.MaterialExpressionTextureSampleParameter2D):
    x=L.create_material_expression(m,unreal.MaterialExpressionMultiply,-350,0); c=L.create_material_expression(m,unreal.MaterialExpressionConstant,-700,150); c.set_editor_property("r",.35)
    out.append(str([L.connect_material_expressions(s,"RGB",x,"A"),L.connect_material_expressions(c,"",x,"B"),L.connect_material_property(x,"",P.MP_BASE_COLOR)]))
g=L.get_material_property_input_node(m,P.MP_EMISSIVE_COLOR)
for i in L.get_inputs_for_material_expression(m,g):
    if isinstance(i,unreal.MaterialExpressionScalarParameter): i.set_editor_property("default_value",GLOW); n+=1
L.recompile_material(m); out.append(f"Glow {n}")
k=0
for p in E.list_assets(R+"/Textures",True,False):
    t=unreal.load_asset(p.split(".")[0])
    if isinstance(t,unreal.Texture2D) and t.get_name().startswith("T_sign"):
        for a,v in dict(lod_group=unreal.TextureGroup.TEXTUREGROUP_UI,never_stream=True,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_SHARPEN4,lod_bias=0).items(): t.set_editor_property(a,v)
        k+=1
E.save_directory(R,True,True); out.append(f"{k} Bilder"); "\n".join(out)
