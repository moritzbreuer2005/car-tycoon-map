KEYOPT={"Input Type":"Creative Input Action","CreativeInput":"Custom 12 (Harvesting Tool)","Consume Input":"True","Show On HUD":"True","HUD Description":"{input} HANDS / PHONE","Enabled at Game Start":"True","Mobile Has Text":"True","Mobile Color":"(R=1.000000,G=0.300000,B=0.000000,A=1.000000)","Mobile Scale":1.3}
MODOPT={"Speed":1.5,"InfiniteDuration":"True","ResetDelay":0.0,"VisibleDuringGame":"No","Pad has Collision":"False","Show Movement Effects on Players":"False"}
ISLAND={"SprintingEnergyCostPerSecond":"0.0","NameplateDisplayMode":"Always","NameplateLineOfSight":"AlwaysShow","bLimitNamePlateMaxDistance":"False"}
# Handytaste, Tempo ausserhalb des Platzes, Namen und Sprint. SHOW=True zeigt nur, welche Werte es gibt. Wiederholbar.
SHOW=globals().get("SHOW",False)
def find(word):
    r=unreal.AssetRegistryHelpers.get_asset_registry(); f=[]
    for root in("/CreativeCoreDevices","/CRD_InputTrigger","/CRD_MovementModulator","/CRD_ControlInput"):
        f+=[str(a.package_name)+"."+str(a.asset_name) for a in r.get_assets_by_path(root,True) if word.lower() in str(a.asset_name).lower() and "PID" in str(a.asset_name)]
    return f
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
KEY=globals().get("KEY") or (find("InputTrigger")+[None])[0]; MOD=globals().get("MOD") or (find("MovementModulator")+[None])[0]
out+=[f"Taste: {KEY}",f"Tempo: {MOD}"]
if SHOW:
    for k in("Teams","Nameplate","Sprint","bAllowTeamIndicators"):
        for o in await options(i,k): out.append(f"{o['name']}={o['currentValue']} [{o['minValue']}..{o['maxValue']}] "+"/".join(v["value"] for v in o["allowedValues"])[:260])
    for l,a_ in(("PhoneKey",KEY),("Boost",MOD)):
        if a_:
            drop([l]); a,e=await dev(l,a_,(-900 if l=="Boost" else -700,-2900,-200),0,"Mitte",{}); out.append("== "+l+" "+a.get_full_name()[:120])
            for o in await options(a): out.append(f"{o['name']}={o['currentValue']} [{o['minValue']}..{o['maxValue']}] "+"/".join(v["value"] for v in o["allowedValues"])[:300])
else:
    A=al()
    for l,o in(("PhoneKey",KEYOPT),("Boost",MODOPT)): out+=[f"{l}.{e}" for e in await set_options(A[l],o)]
    out+=await set_options(i,ISLAND)
    # Schub beim Tragen: 1.25 ist ein Startwert, die Bremse durch das Tragen ist nirgends auslesbar
    if "CarryBoost" not in A: a,e=await dev("CarryBoost",MOD,(-1100,-2900,-200),0,"Mitte",{}); out+=e; A["CarryBoost"]=a
    out+=await set_options(A["CarryBoost"],{**MODOPT,"Speed":globals().get("CARRY",1.25)})
    out+=[l+" "+o["name"]+"="+o["currentValue"] for l in("Boost","CarryBoost") for o in await options(A[l]) if o["name"] in("Speed","InfiniteDuration","VisibleDuringGame")]
"\n".join(out)
