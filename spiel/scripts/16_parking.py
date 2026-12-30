# Begehbarer Parkplatz im Innenfeld jeder Strecke. Wiederholbar: loescht vorher alles mit "W_Park_". Vorher 10b.py (SM_Parking) und 18_lods.py.
# 20_world.py loescht alles mit "W_", also dieses Skript immer NACH 20_world.py laufen lassen. Ursprung wie PlotFloor.
assert E.does_asset_exist(f"{R}/Meshes/SM_Parking"), "SM_Parking fehlt: zuerst 10b.py"
S.destroy_actors([a for a in S.get_all_level_actors() if a.get_actor_label().startswith("W_Park_")])
for p,(x,y,yaw) in enumerate(PLOTS): sm(f"W_Park_{p+1}","Parking",(x,y,0),yaw,f"Welt/Platz {p+1}")
f"{len([l for l in al() if l.startswith('W_Park_')])} Parkplaetze"
