import re
i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
seen=set()
for k in("Pickaxe","Harvest","Equipment","Inventory","Enabled","Slots","Start"):
    for o in await options(i,k):
        if o["name"] not in seen: seen.add(o["name"]); out.append(f"{o['name']}={o['currentValue'][:60]} "+"/".join(v["value"] for v in o["allowedValues"])[:110])
out.append("== Mitte"); 
for l,a in sorted(al().items()):
    p=a.get_actor_location()
    if abs(p.x)<1800 and abs(p.y)<1800 and ("W_" in l or "Convoy" in l or "Car" in l): out.append(f"{l} {[int(v) for v in(p.x,p.y,p.z)]}")
"\n".join(out[:120])
