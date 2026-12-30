# Hoehenkarte: Boden je 1000 cm (in Metern*10; .. = nichts), dazu Wasser und vorhandene Waende
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); K=unreal.TraceTypeQuery.TRACE_TYPE_QUERY1
I=[a for l,a in al().items() if l.startswith("Wall_")]; H={}
def z(x,y):
    r=unreal.SystemLibrary.line_trace_single(w,V(x,y,3000),V(x,y,-3000),K,True,I,unreal.DrawDebugTrace.NONE,True)
    if not r: return " .."
    t=r.to_tuple(); n=t[9].get_actor_label() if t[9] else "?"; H[n]=H.get(n,0)+1; return f"{t[4].z/10:3.0f}"
out.append("y\\x "+" ".join(f"{x//1000:3d}" for x in range(-16000,16001,1000)))
for y in range(-15000,16001,1000): out.append(f"{y//1000:3d} "+" ".join(z(x,y) for x in range(-16000,16001,1000)))
out.append(str(sorted(H.items(),key=lambda t:-t[1])[:25]))
out.append(str([l for l in al() if l.startswith("Wall_") or "_Ad_" in l or "Convoy" in l]))
"\n".join(out)
