# Feld der Spitzhacke ganz aus: es bleiben genau die zwei Plaetze der Leiste
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
out+=await set_options(i,{"bDisableHarvestSlot":True})
for w in("HarvestSlot","Pickaxe"): out+=[f"{o['name']} = {o['currentValue']} aktiv {o['bIsActive']}" for o in await options(i,w)]
"\n".join(out)
