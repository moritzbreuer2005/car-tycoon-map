A=al()
for l in("P1_Sign_Track","P1_Sign_Pad","P1_Sign_Owner"):
    a=A[l]; w=a.get_components_by_class(unreal.WidgetComponent)[0]; q=w.get_world_location(); u=w.get_widget()
    T=[(o['name'],o['currentValue'][:40]) for o in await options(a) if o['name'] in("Text","TextSize","TextColor","DisplayMode","EnabledDuringPhase","Outline")]
    out.append(f"{l} text {q.x:.0f},{q.y:.0f},{q.z:.0f} scale {w.get_world_scale().x:.2f} vis {w.is_visible()} wv {w.is_widget_visible()} uvis {u.get_visibility() if u else None} {T}")
for l in("P1_Face_Track","P1_Face_Pad"): p=A[l].get_actor_location(); out.append(f"{l} {p.x:.0f},{p.y:.0f},{p.z:.0f}")
"\n".join(out)
