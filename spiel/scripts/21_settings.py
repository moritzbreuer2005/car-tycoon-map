# Himmel, alter Tageszyklus aus, Insel-Einstellungen. Zeigt am Ende, was nicht angenommen wurde.
O='EditorToolset.ObjectToolset.'; w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_world_settings()
try: await call_tool(O+'SetProperties',instance=w,values=json.dumps({"worldTimeOfDayManager":None}))
except Exception as e: out.append("TOD "+str(e)[:200])
out.append(str(await call_tool(O+'GetProperties',instance=w,properties=["worldTimeOfDayManager"]))[:200])
drop(["Sky"]); a,e=await dev("Sky","sky",(0,-9900,300),0,"Mitte",{}); out+=e
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
for k,v in {"MaxPlayers":6,"Matchmaking_MinPlayers":1,"Matchmaking_OvertimePlayerTarget":1,"MMSBackfill":"Enabled","JoinInProgressBehavior":"SpawnImmediately","AutoStart":"0.0","GameStartCountdown":"0.0","SpawnLocation":"SpawnPads","RespawnTime":"1.0",
 "AllowBuilding":"None","bInvincibility":"True","PickaxeDamagePreset":"No Damage","EnvironmentDamagePreset":"Off","bDisableHarvestSlot":"True","TeamDamageFilter":"None","bAllowItemDrop":"False","bAllowItemPickUp":"False",
 "TotalRounds":1,"bWoodResourceWidgetVisible":"False","bStoneResourceWidgetVisible":"False","bMetalResourceWidgetVisible":"False","bGoldCurrencyResourceWidgetVisible":"False","bShouldDisplayKillFeed":"False","bDisplayScoreboard":"False","bVehicleImpactsDamageObjects":"False"}.items():
    for x in await set_options(i,{k:v}):
        n=[o for o in await options(i,k) if o["name"]==k]; out.append(x[:200]+(" | erlaubt: "+"/".join(q["value"] for q in n[0]["allowedValues"])[:300] if n else " | Name fehlt"))
"\n".join(out)
