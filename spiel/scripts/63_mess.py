B={"Font":'(FontObject="/FortUILibrary/Fonts/Burbank.Burbank",FontTypeface="Medium")',"TextJustification":"Center","Outline":"None","ShowBorder":"False","Resolution Multiplier":2.0,"TextColor":"(R=1.000000,G=1.000000,B=1.000000,A=1.000000)"}
for l,x,ts in(("Mess_1",-170,24),("Mess_2",170,16)):
    a,e=await dev(l,"billboard",(x,-5000,300),0,"Mess",{**B,"Text":"$128.4K","TextSize":ts}); out+=e
    w=[c for c in a.get_components_by_class(unreal.WidgetComponent)][0]; q=w.get_world_location(); p=a.get_actor_location(); a.set_actor_location(V(p.x+x-q.x,p.y-5000-q.y,p.z+300-q.z),False,False); q=w.get_world_location(); out.append(f"{l} {q.x:.1f} {q.y:.1f} {q.z:.1f}")
    c=S.spawn_actor_from_class(unreal.StaticMeshActor,V(x,-4990,300)); c.set_actor_label(l+"_Wand"); c.static_mesh_component.set_static_mesh(unreal.load_asset("/Engine/BasicShapes/Cube")); c.set_actor_scale3d(V(3,.02,1.25)); c.static_mesh_component.set_material(0,unreal.load_asset(R+"/Materials/MI_sign_drag_race"))
"\n".join(out)
