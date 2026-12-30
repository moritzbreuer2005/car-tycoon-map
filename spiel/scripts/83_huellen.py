# Von oben und von der Seite auf jedes Ausstellauto: traegt die Huelle?
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); K=unreal.TraceTypeQuery.TRACE_TYPE_QUERY1; A=al()
O=[a for l,a in A.items() if l.startswith("Wall_")]
for l,a in sorted(A.items()):
    if "Hull" not in l: continue
    p=a.get_actor_location(); r=unreal.SystemLibrary.line_trace_single(w,V(p.x,p.y,p.z+260),V(p.x,p.y,p.z-100),K,True,O,unreal.DrawDebugTrace.NONE,True)
    t=r.to_tuple() if r else None; hit=[x.get_actor_label() for x in t if isinstance(x,unreal.Actor)] if t else None
    c=a.get_components_by_class(unreal.StaticMeshComponent)[0]; out.append(f"{l} {hit} {round(t[4].z-p.z) if t else ''} {c.get_collision_profile_name()}")
"\n".join(out)
