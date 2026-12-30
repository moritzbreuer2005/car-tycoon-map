# Klaenge importieren und je einen Audio Player setzen (erst nach dem Level).
import os
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/sounds/"; J=json.load(open(B+"devices.json",encoding="utf-8")); at=unreal.AssetToolsHelpers.get_asset_tools(); T=[]
for s in J["sounds"]:
    if E.does_asset_exist(f"{R}/Sounds/{s['asset']}"): continue
    t=unreal.AssetImportTask()
    for k,v in dict(filename=B+s["wav"],destination_path=R+"/Sounds",destination_name=s["asset"],automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    T.append(t)
if T: at.import_asset_tasks(T)
drop([s["label"] for s in J["sounds"]])
for i,s in enumerate(J["sounds"]):
    w=unreal.load_asset(f"{R}/Sounds/{s['asset']}"); w.set_editor_property("looping",bool(s["looping"]))
    a,e=await dev(s["label"],"audio",(120*i-1300,-9500,50),0,"Klaenge",s["options"]); out+=e; a.modify(); a.set_editor_property("Audio",w)
    if a.get_editor_property("Audio")!=w: out.append("Audio fehlt "+s["label"])
E.save_directory(R+"/Sounds",True,True); out.append(f"{len(J['sounds'])} Klaenge"); "\n".join(out)
