A=al(); a=A["P1_Sign_Track"]; w=a.get_components_by_class(unreal.WidgetComponent)[0]
out.append(str([(o['name'],o['currentValue'][:30]) for o in await options(a) if o['name'] in("Text","ShowBorder")])+f" rot {a.get_actor_rotation().yaw:.0f} fwd {w.get_forward_vector().x:.2f} rt {w.get_render_target()} max {w.get_editor_property('ld_max_draw_distance') if True else ''} cull {w.get_editor_property('cached_max_draw_distance')}")
b=S.duplicate_actor(a); b.set_actor_label("Mess_A"); p=a.get_actor_location(); b.set_actor_location(V(p.x-60,p.y-120,p.z),False,False)
c=S.duplicate_actor(a); c.set_actor_label("Mess_B"); c.set_actor_location(V(p.x-60,p.y+160,p.z),False,False); c.set_actor_scale3d(V(1,1,1))
"\n".join(out)
