import json
r={}
for a in al().values():
    c=a.get_component_by_class(unreal.StaticMeshComponent)
    if not c or not c.static_mesh: continue
    m=c.static_mesh; p=m.get_path_name()
    if "/CarArt/" not in p: continue
    n=m.get_name(); t=a.get_actor_transform(); b=m.get_bounding_box()
    d=r.setdefault(n,dict(tri=m.get_num_triangles(0),box=[round(v) for v in(b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z)],at=[]))
    d["at"].append([a.get_actor_label(),round(t.translation.x),round(t.translation.y),round(t.translation.z),round(t.rotation.rotator().yaw),round(t.scale3d.x,2)])
open("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/uefn_stand.json","w").write(json.dumps(r))
f"{len(r)} Modelle, {sum(len(d['at']) for d in r.values())} Teile"
