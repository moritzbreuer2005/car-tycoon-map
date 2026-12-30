# Unendlich sprinten: Voreinstellung der Fortbewegung auf eigene Werte, dann kostet Sprinten nichts
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
P=(await options(i,"LocomotionPreset"))[0]; V_=[v["value"] for v in P["allowedValues"]]; out.append(str(V_))
before={o["name"]:o["currentValue"] for w in("Sprint","Energy","Mantl","Slid","Wall","Hurdle","Jump","Roll","MovementSpeed") for o in await options(i,w)}
c=next(v for v in V_ if "ustom" in v); out+=await set_options(i,{"LocomotionPreset":c})
out+=await set_options(i,{"SprintingEnergyCostPerSecond":"0.0","EnergyRechargeDelay":"0.0"})
out+=await set_options(i,{"EnergyCostOnJump":0.0})
after={o["name"]:(o["currentValue"],o["bIsActive"]) for w in("Sprint","Energy","Mantl","Slid","Wall","Hurdle","Jump","Roll","MovementSpeed") for o in await options(i,w)}
out.append("geaendert: "+str({k:(before.get(k),v) for k,v in after.items() if before.get(k)!=v[0]})); out.append("Sprint "+str({k:v for k,v in after.items() if "print" in k or "nergy" in k}))
"\n".join(out)
