# Bilder des Handys (phone_out/T_phone_*.png) und die zwei Parkplatzschilder. Wiederholbar.
import glob,os
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/phone_out/"; F=sorted(glob.glob(B+"T_*.png")); at=unreal.AssetToolsHelpers.get_asset_tools(); T=[]
for f in F:
    t=unreal.AssetImportTask()
    for k,v in dict(filename=f.replace("\\","/"),destination_path=R+"/Textures",destination_name=os.path.basename(f)[:-4],automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    T.append(t)
at.import_asset_tasks(T); L=unreal.MaterialEditingLibrary; sz=0
for f in F:
    n=os.path.basename(f)[:-4]; t=unreal.load_asset(f"{R}/Textures/{n}")
    if not t: out.append("FEHLT "+n); continue
    sign=n.startswith("T_sign"); sz+=t.blueprint_get_size_x()*t.blueprint_get_size_y()
    for k,v in dict(compression_settings=unreal.TextureCompressionSettings.TC_BC7,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_SHARPEN4 if sign else unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,lod_group=unreal.TextureGroup.TEXTUREGROUP_UI,never_stream=True).items(): t.set_editor_property(k,v)
    if sign:
        m=n.replace("T_","MI_",1); p=f"{R}/Materials/{m}"; w=unreal.load_asset(f"{R}/Materials/MI_sign_parking")
        i=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset(m,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
        L.set_material_instance_parent(i,w.get_editor_property("parent")); q=[str(x) for x in L.get_texture_parameter_names(w)]
        for x in q: L.set_material_instance_texture_parameter_value(i,x,t)
        L.update_material_instance(i); out.append(f"{m} {q}")
E.save_directory(R,True,True); out.append(f"{len(F)} Bilder, {sz/1e6:.1f} MB"); "\n".join(out)
