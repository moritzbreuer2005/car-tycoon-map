# Zwei Werbeplaetze vor jedem Eingang und der goldene Kegel ueber dem Konvoi. Wiederholbar. Vorher 10f_extra.py und 18_lods.py.
S.destroy_actors([a for l,a in al().items() if l.startswith("W_Ad_") or l in("W_ConvoyTower","W_ConvoyCone") or l[2:6]=="_Ad_"])
sm("W_ConvoyCone","ConvoyCone",(0,0,3300),0,"Welt/Mitte",1,False)
for p in range(6):
    for i,(y,turn) in enumerate(((-970,180+28),(1370,180-28))):
        sm(f"W_Ad_{p+1}_{i+1}","AdStand",W(p,-310,y,0),Y(p,0),f"Welt/Platz {p+1}")
        prop(f"P{p+1}_Ad_{i+1}","Car",W(p,-310,y,28),Y(p,turn),f"Platz {p+1}/Modelle")
        a=sm(f"W_Ad_{p+1}_{i+1}_Bild","SignFace",W(p,-310+195,y,318),Y(p,180),f"Platz {p+1}/Schilder",196/56.25,False)
        a.static_mesh_component.set_material(0,unreal.load_asset(f"{R}/Materials/MI_sign_werbung")); a.static_mesh_component.set_collision_profile_name("NoCollision")
f"{len([l for l in al() if l.startswith('W_Ad_') or l[2:6]=='_Ad_'])} Teile"
