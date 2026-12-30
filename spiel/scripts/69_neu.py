n=0
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith("P1_Sign"):
        for w in a.get_components_by_class(unreal.WidgetComponent): w.request_redraw(); n+=1
v=[(o['name'],o['currentValue'][:30]) for o in await options(al()["P1_Sign_Truck"]) if o['name']=="Text"]; f"{n} {v}"
