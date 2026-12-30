i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
for w in("CustomInventoryConfiguration","MaximumEquipmentSlots","bUseLatestHUD","bDisableHarvestSlot"):
    for o in await options(i,w): out.append(str({k:o[k] for k in o if k not in("category",)})[:900])
out+= [str(x) for x in E.list_assets("/Itemization",True,False)][:40]
"\n".join(out)
