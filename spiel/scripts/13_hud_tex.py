# HUD-Bilder laut ui_preview/textures.json, Name T_<datei>, '-' wird '_'. LO,HI teilt den Import.
import os
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"; F=json.load(open(B+"ui_preview/textures.json",encoding="utf-8")); F=(F["textures"] if isinstance(F,dict) else F)[globals().get("LO",0):globals().get("HI",999)]
nm=lambda f:"T_"+os.path.basename(f)[:-4].replace("-","_"); at=unreal.AssetToolsHelpers.get_asset_tools(); T=[]
for f in F:
    t=unreal.AssetImportTask()
    for k,v in dict(filename=B+"design_repo/car-map-design/png/"+f,destination_path=R+"/Textures",destination_name=nm(f),automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    T.append(t)
at.import_asset_tasks(T)
for f in F:
    t=unreal.load_asset(f"{R}/Textures/{nm(f)}")
    if not t: out.append("FEHLT "+f); continue
    for k,v in dict(compression_settings=unreal.TextureCompressionSettings.TC_BC7,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,lod_group=unreal.TextureGroup.TEXTUREGROUP_UI,never_stream=True).items():
        try: t.set_editor_property(k,v)
        except Exception as e: out.append(f"{f} {k} {e}"[:140])
E.save_directory(R+"/Textures",True,True); out.append(f"{len(F)} HUD-Bilder"); "\n".join(out)
