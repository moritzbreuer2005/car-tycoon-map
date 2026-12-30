# Bilder der Sonderfarben und des Kalenders aus tex_fx
import glob,os
F=sorted(glob.glob("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/tex_fx/T_*.png")); at=unreal.AssetToolsHelpers.get_asset_tools(); T=[]
for f in F:
    t=unreal.AssetImportTask()
    for k,v in dict(filename=f.replace("\\","/"),destination_path=R+"/Textures",destination_name=os.path.basename(f)[:-4],automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    T.append(t)
at.import_asset_tasks(T)
for f in F:
    t=unreal.load_asset(f"{R}/Textures/{os.path.basename(f)[:-4]}")
    if not t: out.append("FEHLT "+f); continue
    for k,v in dict(compression_settings=unreal.TextureCompressionSettings.TC_BC7,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,lod_group=unreal.TextureGroup.TEXTUREGROUP_UI,never_stream=True).items(): t.set_editor_property(k,v)
    E.save_loaded_asset(t,False)
out.append(f"{len(F)} Bilder"); "\n".join(out)
