# Echte Autos mit eigener Kamera aufnehmen. KEYS = Liste (Dateiname, Modell, (Slot, Material)...). Nichts bleibt in der Karte.
import math,os
drop([l for l in al() if l.startswith("Look_")]); OUT="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/look_shots"; os.makedirs(OUT,exist_ok=True)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); RL=unreal.RenderingLibrary
rt=RL.create_render_target2d(w,768,576,unreal.TextureRenderTargetFormat.RTF_RGBA8)
cam=S.spawn_actor_from_class(unreal.SceneCapture2D,V(0,0,20000)); cam.set_actor_label("Look_Cam"); cc=cam.capture_component2d
for k,v in dict(texture_target=rt,fov_angle=22,capture_source=SRC,primitive_render_mode=unreal.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST,capture_every_frame=False,capture_on_movement=False).items(): cc.set_editor_property(k,v)
a=S.spawn_actor_from_class(unreal.StaticMeshActor,V(0,0,20000)); a.set_actor_label("Look_Auto"); q=a.static_mesh_component; cc.show_only_component(q)
y,p=math.radians(-50),math.radians(14); D=1650
cam.set_actor_location(V(D*math.cos(y)*math.cos(p),D*math.sin(y)*math.cos(p),20000+75+D*math.sin(p)),False,False); cam.set_actor_rotation(unreal.Rotator(roll=0,pitch=-14,yaw=130),False)
for n,mesh_,*mats in KEYS:
    q.set_static_mesh(unreal.load_asset(f"{R}/Meshes/SM_{mesh_}")); q.set_editor_property("override_materials",[])
    for j,x in mats:
        m=unreal.load_asset(f"{R}/Materials/{x}"); assert m,x; q.set_material(j,m)
    for _ in range(3): cc.capture_scene()
    RL.export_render_target(w,rt,OUT,n+EXT); out.append(n)
S.destroy_actors([cam,a]); "\n".join(out)
