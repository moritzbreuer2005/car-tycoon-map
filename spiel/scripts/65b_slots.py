# Kein Spitzhacken-Feld; die Leiste startet mit 5 Plaetzen, der Code macht daraus 2 (Faeuste, Handy)
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings")); out+=await set_options(i,{"bDisableHarvestSlot":True,"MaximumEquipmentSlots":"5"}); k=al()["PhoneKey"]
out+=await set_options(k,{"CreativeInput":"Custom 12 (Harvesting Tool)","HUD Description":"{input} HANDS / PHONE"})
out+=[f"{o['name']} = {o['currentValue']}" for x,w in((i,"Slot"),(k,"CreativeInput"),(k,"HUD Desc")) for o in await options(x,w)]; "\n".join(out)
