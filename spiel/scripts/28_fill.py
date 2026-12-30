# Pflanzstreifen zwischen den Plaetzen, voller Rand ausserhalb der Waende, Huellen zum Draufspringen. Wiederholbar. Vorher 10g_fill.py, 18_lods.py.
MM=unreal.MaterialEditingLibrary; at=unreal.AssetToolsHelpers.get_asset_tools(); BL=unreal.BlueprintEditorLibrary
mp=f"{R}/Materials/M_Invisible"
if not E.does_asset_exist(mp):
    m=at.create_asset("M_Invisible",R+"/Materials",unreal.Material,unreal.MaterialFactoryNew()); m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_MASKED)
    k=MM.create_material_expression(m,unreal.MaterialExpressionConstant,-300,0); k.set_editor_property("r",0.0); MM.connect_material_property(k,"",unreal.MaterialProperty.MP_OPACITY_MASK); MM.recompile_material(m); E.save_loaded_asset(m,False)
h=unreal.load_asset(f"{R}/Meshes/SM_CarHull"); h.set_material(0,unreal.load_asset(mp)); E.save_loaded_asset(h,False)
bp=f"{R}/Props/BP_CarHull"
if not E.does_asset_exist(bp):
    f=unreal.BlueprintFactory(); f.set_editor_property("parent_class",unreal.BuildingProp); at.create_asset("BP_CarHull",R+"/Props",unreal.Blueprint,f)
b=unreal.load_asset(bp); BL.compile_blueprint(b); d=unreal.get_default_object(b.generated_class()); d.set_editor_property("static_mesh",h); c=d.static_mesh_component; c.set_static_mesh(h); c.set_editor_property("cast_shadow",False); BL.compile_blueprint(b); E.save_loaded_asset(b,False)
drop([l for l in al() if l.startswith(("W_Gap_","W_Rim_","Final_Hull_")) or l[2:9]=="_AdHull"])
for p in range(6):
    for i,(y,turn) in enumerate(((-970,180+28),(1370,180-28))): prop(f"P{p+1}_AdHull_{i+1}","CarHull",W(p,-500,y,58),Y(p,turn),f"Platz {p+1}/Modelle")
for i,(x,y,w) in enumerate(((1500,3250,200),(-1500,3250,-20),(-1500,-3250,20),(1500,-3250,160)),1): sm(f"Final_Hull_{i}","CarHull",(x,y,58),((w+180)%360)-180,"Mitte",1.04,False)
n=0
for s in(-1,1):
    for y in(-3200,3200): n+=1; sm(f"W_Gap_{n}","Gap",(s*2020,y,0),0 if s>0 else 180,"Welt/Fuellung")
n=0
def rim(x,y,yaw):
    global n
    n+=1; a=sm(f"W_Rim_{n:02d}","Rim",(x,y,0),yaw,"Welt/Fuellung",1,False); a.static_mesh_component.set_collision_profile_name("NoCollision"); return a
for i in range(6):
    t=-8000+i*3200; rim(10120,t,-90); rim(-10120,t,90); rim(t,-9900,180)
# hinter der Suedstrasse: zweite Marktreihe, hinter der Hochstrasse eine Skyline statt Wiese
for i in range(6): rim(-8000+i*3200,-12250,180)
for i,(x,y,w) in enumerate(((-11500,-21000,180),(-2300,-21600,0),(6900,-21000,180),(-20500,-14500,90)),1):
    a=sm(f"W_Rim_City_{i}","EdgeCityA",(x,y,0),w,"Welt/Fuellung",1,False); a.static_mesh_component.set_collision_profile_name("NoCollision")
    for j,x2 in enumerate(a.static_mesh_component.static_mesh.static_materials):
        if str(x2.material_slot_name)=="Paint": a.static_mesh_component.set_material(j,unreal.load_asset(f"{R}/Materials/MI_Paint_"+("Rare","Legendary","Epic","Mythic")[i-1]))
out.append(f"{n} Rand, {len([l for l in al() if 'Hull' in l])} Huellen"); "\n".join(out)
