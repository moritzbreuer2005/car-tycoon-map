t=unreal.load_asset(R+"/Textures/T_sign_werbung"); K=("compression_settings","mip_gen_settings","lod_group","never_stream","srgb"); V={k:t.get_editor_property(k) for k in K}
x=unreal.AssetImportTask()
for k,v in dict(filename="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/signs_out/T_sign_werbung.png",destination_path=R+"/Textures",destination_name="T_sign_werbung",automated=True,replace_existing=True,save=False).items(): x.set_editor_property(k,v)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([x]); t=unreal.load_asset(R+"/Textures/T_sign_werbung")
for k,v in V.items(): t.set_editor_property(k,v)
E.save_loaded_asset(t,False); str(V)
