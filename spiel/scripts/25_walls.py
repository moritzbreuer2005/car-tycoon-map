# Unsichtbare Waende. Wiederholbar. Wall_1-4 = ganz aussen (Reserve), Wall_5-14 = eng: hinter den Plaetzen, am Durchgang zur Rennstrecke, rund um die Rennstrecke.
def wall(i,x0,y0,x1,y1):
    a=mesh(f"Wall_{i}","Cube",((x0+x1)/2,(y0+y1)/2,2000),(max(.4,(x1-x0)/100),max(.4,(y1-y0)/100),44),None,folder="Rand",collision=True)
    a.set_actor_hidden_in_game(True); c=a.static_mesh_component; c.set_collision_profile_name("InvisibleWall"); c.set_editor_property("cast_shadow",False); a.set_is_temporarily_hidden_in_editor(True)
drop([f"Wall_{i}" for i in range(1,15)])
L=[(-15900,-15000,-15900,15600),(15900,-15000,15900,15600),(-15900,-14950,15900,-14950),(-15900,15600,15900,15600),
 (-9650,-9470,-9650,9470),(9650,-9470,9650,9470),(-9670,-9450,9670,-9450),(-9670,9450,-2050,9450),(2050,9450,9670,9450),
 (-2070,9430,-2070,11680),(2070,9430,2070,11680),(-15850,11670,-2050,11670),(2050,11670,15850,11670),(-15850,14340,15850,14340)]
for i,q in enumerate(L): wall(i+1,*q)
# Pruefung: von innen alle 300 cm nach aussen schauen, trifft jeder Strahl eine Wand?
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); K=unreal.TraceTypeQuery.TRACE_TYPE_QUERY2
O=[a for l,a in al().items() if not l.startswith("Wall_")]; bad=[]; n=0
def ray(x0,y0,x1,y1):
    global n
    for z in(60,900):
        n+=1; r=unreal.SystemLibrary.line_trace_single(w,V(x0,y0,z),V(x1,y1,z),K,False,O,unreal.DrawDebugTrace.NONE,True)
        if not r: bad.append((x0,y0,z))
for s in(-1,1):
    for y in range(-9400,9401,300): ray(s*9400,y,s*10000,y)
    for y in range(9500,11701,300): ray(s*1900,y,s*2300,y)
    for y in range(11700,14301,300): ray(s*15700,y,s*16100,y)
    for x in range(2100,9601,300): ray(s*x,9300,s*x,9700)
    for x in range(2100,15801,300): ray(s*x,11900,s*x,11500)
for x in range(-9600,9601,300): ray(x,-9300,x,-9700)
for x in range(-15800,15801,300): ray(x,14100,x,14500)
out.append(f"{len([l for l in al() if l.startswith('Wall_')])} Waende, {n} Strahlen, Luecken {len(bad)} {bad[:8]}"); "\n".join(out)
