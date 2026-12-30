import json,unreal
P="/5bbb4952-c668-4c2c-ac27-50d5cc864875/"
g=unreal.load_asset(P+"GameFeatureData")
a=str(await call_tool('EditorToolset.ObjectToolset.SetProperties',instance=g,values=json.dumps({"experienceData":{"defaultMap":{"refPath":P+"Car_Tycoon.Car_Tycoon"}}})))
b=str(await call_tool('EditorToolset.ObjectToolset.GetProperties',instance=g,properties=["experienceData"]))
c=unreal.load_object(None,P+"_Verse.car_manager")
a+" "+b+" saved "+str(unreal.EditorAssetLibrary.save_asset(P+"GameFeatureData",only_if_is_dirty=False))+" class "+str(c)
