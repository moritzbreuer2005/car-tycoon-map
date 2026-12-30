# Traeger-Geraet je Platz: die Figur haelt das Auto ueber dem Kopf. SHOW=True: nur Platz 1 setzen und Optionen zeigen. Wiederholbar.
CD="/CRD_CarryableItemSpawner/SetupAssets/PID_CP_Devices_CRD_CarryableItemSpawner.PID_CP_Devices_CRD_CarryableItemSpawner"
OPT={"SpawnAutomatically":"False","RespawnAutomatically":"False","CarryableTakesDamage":"False","ShowHealthBar":"False","CanBeThrown":"False","CanBeDropped":"False","ImpactCharacterDamage":0.0,"ImpactEnvironmentalDamage":0.0,"ExplodeOnThrowImpact":"Off","ExplosionCharacterDamage":0.0,"ExplosionEnvironmentalDamage":0.0,"ExplodeOnEnterWater":"False"}
async def put(p):
    # Das Geraet meldet beim Setzen im Editor einen harmlosen Fehler (CurrentMinigame), steht danach aber da.
    l=f"P{p+1}_CarryDevice"; drop([l]); old=set(S.get_all_level_actors())
    try: a,e=await dev(l,CD,W(p,700,-2700,-300),0,f"Platz {p+1}/Modelle",{})
    except Exception as x:
        if "CurrentMinigame" not in str(x): raise
        a=next(b for b in S.get_all_level_actors() if b not in old and "Carryable" in b.get_class().get_name())
    a.set_actor_label(l); a.set_folder_path(f"Platz {p+1}/Modelle"); return a
if globals().get("SHOW"):
    a=await put(0)
    out.append(a.get_class().get_name())
    for o in await options(a): out.append(f"{o['name']}={o['currentValue']} [{o['minValue']}..{o['maxValue']}] "+"/".join(v["value"] for v in o["allowedValues"])[:160])
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m=c.static_mesh
        if m: b=m.get_bounding_box(); out.append(f"{c.get_name()} {m.get_path_name()} {b.min} {b.max}")
else:
    for p in range(6):
        a=await put(p); out+=[f"P{p+1} {x}" for x in await set_options(a,OPT)]
    out.append("6 Traeger")
"\n".join(out)
