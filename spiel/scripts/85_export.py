# Nur lesen: Form aller Modelle und Lage aller sichtbaren Teile nach pruef/ (fuer 85_pruefen.cs)
import json,os
P="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/pruef/"; ms={}; rows=[]; txt=[]
for l,a in al().items():
    if l.startswith(("Probe_","Look_")): continue
    k=a.get_class().get_name(); q=a.get_actor_transform()
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m=c.static_mesh
        if not m or "/CarArt/" not in m.get_path_name() and k!="StaticMeshActor": continue
        t=c.get_world_transform(); r=t.rotation; vis=c.get_editor_property("visible") and not a.get_editor_property("hidden"); mt=c.get_material(0)
        rows.append([l,k,m.get_name(),t.translation.x,t.translation.y,t.translation.z,r.x,r.y,r.z,r.w,t.scale3d.x,t.scale3d.y,t.scale3d.z,int(vis),mt.get_name() if mt else ""]); ms[m.get_name()]=m
    for c in a.get_components_by_class(unreal.WidgetComponent):
        t=c.get_world_transform(); f=c.get_forward_vector(); s=c.get_editor_property("draw_size"); z=t.scale3d; txt.append([l,k,t.translation.x,t.translation.y,t.translation.z,f.x,f.y,f.z,s.x*z.y,s.y*z.z,int(c.get_editor_property("visible"))])
json.dump(rows,open(P+"teile.json","w")); json.dump(txt,open(P+"texte.json","w")); n=0; bad=[]
for k,m in ms.items():
    try:
        d=m.get_static_mesh_description(0); f=open(P+k+".tri","w"); c=d.get_triangle_count()
        for i in range(c):
            v=[d.get_vertex_position(d.get_vertex_instance_vertex(w)) for w in d.get_triangle_vertex_instances(unreal.TriangleID(i))]
            f.write(" ".join(f"{x:.1f}" for p in v for x in(p.x,p.y,p.z))+"\n")
        f.close(); n+=1
    except Exception as e: bad.append(k+" "+str(e)[:160])
f"{len(rows)} Teile, {len(txt)} Texte, {n} Formen, Fehler {bad[:3]} {len(bad)}"
