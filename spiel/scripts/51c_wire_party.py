# Nur die neuen Felder: Infoschilder, Party, Partyklang
KINDS={"audio":"Audio","fx":"VFXSpawner","paper":"VFX_Creator"}
MAP={f"Plot_{p}":{"AdFaces":("prop",[f"P{p}_AdFace_{i}" for i in(1,2)]),"AdInfos":("board",[f"P{p}_AdInfo_{i}" for i in(1,2)])} for p in range(1,7)}
MAP["Manager"]={"ConvoyButton2":("button","Convoy_Btn2"),"PartyLights":("fx",[f"Party_Light_{i}" for i in range(1,5)]),"PartyConfetti":("paper",[f"Party_Paper_{i}" for i in range(1,9)])}
MAP["Sounds"]={"Party":("audio","Snd_Party")}
VALUES={}
