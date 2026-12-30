A=al(); W0=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
for l in("P1_Sign_Container","P1_Sign_Owner","P1_Sign_Track","P1_Sign_Pad","P2_Sign_Owner","Race_Sign_Bot"):
    a=A[l]; w=a.get_components_by_class(unreal.WidgetComponent)[0]; rt=w.get_render_target(); n=-1
    if rt:
        n=sum(1 for x in range(4,rt.size_x,max(1,rt.size_x//40)) for y in range(2,rt.size_y,max(1,rt.size_y//20)) if unreal.RenderingLibrary.read_render_target_raw_pixel(W0,rt,x,y).a>.05)
    out.append(f"{l} rt {rt.size_x if rt else None} gezeichnet {n} recent {w.was_recently_rendered(2.0)}")
if NEU:
    for l,t in(("P1_Sign_Container","LEGENDARY SPORT"),("P1_Sign_Luck","$25.5K")): out+=await set_options(A[l],{"Text":"X"}); out+=await set_options(A[l],{"Text":t})
"\n".join(out)
