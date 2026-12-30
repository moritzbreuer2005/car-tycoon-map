a=al()["Mess_1"]
w=[c for c in a.get_components_by_class(unreal.WidgetComponent)][0]
for p in("draw_size","draw_at_desired_size","pivot","relative_scale3d","relative_location","relative_rotation","space","window_visibility","tick_when_offscreen","manually_redraw","redraw_time","current_draw_size"):
    try: out.append(f"{p}={w.get_editor_property(p)}")
    except Exception as e: out.append(p+" ?")
try: out.append(f"cur {w.get_current_draw_size()} rt {w.get_render_target()} vis {w.is_visible()}")
except Exception as e: out.append(str(e)[:200])
u=w.get_user_widget_object() if hasattr(w,"get_user_widget_object") else w.get_widget(); out.append(str(u))
if u: out.append(str(u.get_desired_size()))
out.append(str([m for m in dir(w) if "redraw" in m or "render" in m or "widget" in m]))
"\n".join(out)
