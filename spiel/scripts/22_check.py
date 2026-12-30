i=next(a for a in S.get_all_level_actors() if a.get_name().startswith("IslandSettings"))
for k in "EnergyRechargeDelay EnergyMax bAllowSprinting LocomotionPreset FallDamage MaxPlayers JoinInProgress SpawnLocation AllowBuilding".split():
    for o in await options(i,k): out.append(f"{o['name']}={o['currentValue']} | {'/'.join(v['value'] for v in o['allowedValues'])[:160]}")
out.append(str({a.get_class().get_name() for a in S.get_all_level_actors()})); "\n".join(out)
