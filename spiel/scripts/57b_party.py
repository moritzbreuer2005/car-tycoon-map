# Server Party und Cash Bomb: Discokugeln ueber der Hauptstrasse, Konfetti ueber jedem Platz und der Mitte, lauter Klang
V2="/CRD_VFX_Spawner/SetupAssets/PID_Device_VFX_Spawner_V2.PID_Device_VFX_Spawner_V2"; CR="/CRD_VFX_Creator/SetupAssets/PID_Device_VFX_Creator.PID_Device_VFX_Creator"
drop([l for l in al() if l.startswith("Party_") or l=="Snd_Party"])
for i,(x,y) in enumerate(((0,-6500),(0,-2600),(0,2600),(0,6500))):
    a,e=await dev(f"Party_Light_{i+1}",V2,(x,y,620),0,"Mitte/Party",{"EffectType":"Continuous","Visual_Effect":"DiscoBalls","Enabled On Phase":"None","EnableOnReset":"False"}); out+=e; a.set_actor_scale3d(V(3,3,3))
sq="(SmallIcon=/CRD_VFX_Creator/Assets/Icons_64/T_UI_IconLibrary_Square_64.T_UI_IconLibrary_Square_64,LargeIcon=/CRD_VFX_Creator/Assets/Icons_128/T_UI_IconLibrary_Square_128.T_UI_IconLibrary_Square_128)"
for i,(x,y) in enumerate([W(p,1700,0)[:2] for p in range(6)]+[(0,-3500),(0,3500)]):
    a,e=await dev(f"Party_Paper_{i+1}",CR,(x,y,1000),0,"Mitte/Party",{"StartEffectsWhenEnabled":"False","EnabledDuringPhase":"Always","SpriteShape":sq,"SpriteSize":2.5,"SpriteDuration":5.0,"UseRandomColor":"True","SpriteSpeed":60.0,"EffectGravity":25.0,"Randomness":100.0,"EffectGenerationAmount":80.0,"Loop":"Forever","SpawnZoneShape":"Sphere","SpawnZoneSize":4.0}); out+=e
w=unreal.load_asset(f"{R}/Sounds/S_Party"); w.set_editor_property("looping",False)
a,e=await dev("Snd_Party","audio",(1500,-9500,50),0,"Klaenge",{"Volume":1.7,"Can Be Heard By":"Instigator Only","Restart Audio When Activated":True,"Play On Hit":False,"Enable Spatialization":False,"Enable Volume Attenuation":False,"Visible In Game":False}); out+=e; a.modify(); a.set_editor_property("Audio",w); out.append(str(a.get_editor_property("Audio")==w)); E.save_loaded_asset(w,False)
"\n".join(out)
