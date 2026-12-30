# Der letzte Wagen viermal auf den Sockeln zwischen den Plaetzen, gespiegelt, Nase schraeg zur Strasse
n=drop([f"Final_{i}" for i in range(1,5)]); out.append(f"weg {n}")
for i,(x,y,w) in enumerate(((1500,3250,200),(-1500,3250,-20),(-1500,-3250,20),(1500,-3250,160)),1):
    a=sm(f"Final_{i}","Fx10_8",(x,y,58),((w+180)%360)-180,"Mitte"); a.static_mesh_component.set_collision_profile_name("NoCollision"); out.append(f"{a.get_actor_label()} {a.get_actor_location()}")
"\n".join(out)
