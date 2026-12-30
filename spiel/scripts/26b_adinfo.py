# Infoschild neben jedem Ausstellauto: Rahmen, Bild (von Verse gewechselt), vier Zeilen Text
drop([l for l in al() if "_AdFace_" in l or "_AdInfo_" in l or l.startswith("W_AdSign_")])
for p in range(6):
    for i,y in enumerate((-970-455,1370+455)):
        f=f"Platz {p+1}/Schilder"; x=-430
        sm(f"W_AdSign_{p+1}_{i+1}","CarSign",W(p,x,y,0),Y(p,0),f)
        a=prop(f"P{p+1}_AdFace_{i+1}","Sign",W(p,x-9,y,362),Y(p,180),f); a.set_actor_scale3d(V(1,2.72,204/56.25)); a.static_mesh_component.set_material(0,unreal.load_asset(f"{R}/Materials/MI_look_000"))
        await board(f"P{p+1}_AdInfo_{i+1}",W(p,x-12,y,164),Y(p,180),296,172,"SHOW A CAR","Ferrorri Testarosti|Diamond Legendary|$88.88Qa/s|SELLS FOR $888.8Qa",f)
"\n".join(out) or "12 Schilder"
