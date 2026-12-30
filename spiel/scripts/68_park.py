for n in ("Parking","Car0"):
    m=E.load_asset(f"{R}/Meshes/SM_{n}"); b=m.get_bounding_box(); out.append(f"{n} lods {m.get_num_lods()} tris {[m.get_num_triangles(i) for i in range(m.get_num_lods())]} box {b.min.x:.0f} {b.min.y:.0f} {b.max.x:.0f} {b.max.y:.0f} ext {m.get_editor_property('positive_bounds_extension')} {m.get_editor_property('negative_bounds_extension')}")
for a in S.get_all_level_actors():
    if a.get_actor_label() in("W_Park_1","P1_Park_1"):
        c=a.get_component_by_class(unreal.StaticMeshComponent); out.append(f"{a.get_actor_label()} {a.get_actor_location()} max {c.get_editor_property('ld_max_draw_distance')} min {c.get_editor_property('min_draw_distance')} vis {c.is_visible()}")
"\n".join(out)
