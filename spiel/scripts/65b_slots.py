# Spitzhacken-Feld wieder an (ohne es verschwindet das Handy), Plaetze wie im letzten funktionierenden Test: 5, der Code macht daraus 2
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings")); out+=await set_options(i,{"bDisableHarvestSlot":False,"MaximumEquipmentSlots":"5"})
out+=[f"{o['name']} = {o['currentValue']}" for o in await options(i,"Slot")]; "\n".join(out)
