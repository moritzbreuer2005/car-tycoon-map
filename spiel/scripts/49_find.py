r=unreal.AssetRegistryHelpers.get_asset_registry(); r.search_all_assets(False)
f=[]
for a in r.get_assets_by_class(unreal.TopLevelAssetPath("/Script/FortniteGame","FortPlaysetItemDefinition"),True):
    n=str(a.package_name)
    if any(k in n.lower() for k in("playerreference","player_reference","playerref","hologram","mannequin")): f.append(n)
out.append(str(f[:20]))
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
out+=await set_options(i,{"bAllowMantling":"False","bAllowWallKick":"False","bPBWsGenerateLedges":"False"})
for w in("Mantl","Kick","Ledge","Hurdle"): out.append(str([(o["name"],o["currentValue"],o["bIsActive"]) for o in await options(i,w)]))
"\n".join(out)
