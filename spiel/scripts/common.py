# Gemeinsames fuer alle Bau-Skripte: Orte der sechs Plaetze, Hilfen. Wird vor jedes Skript gesetzt (run.sh).
ROOT=project_root(); R=ROOT+"CarArt"; E=unreal.EditorAssetLibrary; V=unreal.Vector; out=[]
assert "5bbb4952" in ROOT, "Falsches Projekt offen: "+ROOT
PLOTS=[(2000,(k-1)*6400,0) for k in range(3)]+[(-2000,(k-1)*6400,180) for k in range(3)]
def W(p,x,y,z=0):
    ox,oy,yaw=PLOTS[p]; s=1 if yaw==0 else -1
    return (ox+s*x,oy+s*y,z)
def Y(p,yaw): return ((PLOTS[p][2]+yaw+180)%360)-180
def al(): return {a.get_actor_label():a for a in S.get_all_level_actors()}
def drop(labels):
    A=al(); x=[A[l] for l in labels if l in A]
    if x: S.destroy_actors(x)
    return len(x)
def sm(label,name,loc,yaw=0,folder="Welt",k=1,shadow=True):
    # Feststehendes Modell mit genauer Kollision
    a=S.spawn_actor_from_class(unreal.StaticMeshActor,V(*loc),unreal.Rotator(roll=0,pitch=0,yaw=yaw)); c=a.static_mesh_component
    c.set_static_mesh(unreal.load_asset(f"{R}/Meshes/SM_{name}")); a.set_actor_scale3d(V(k,k,k)); a.set_actor_label(label); a.set_folder_path(folder)
    if not shadow: c.set_editor_property("cast_shadow",False)
    return a
def prop(label,bp,loc,yaw=0,folder="Props"):
    # Bewegliches Modell, das Verse steuert (creative_prop)
    a=S.spawn_actor_from_class(unreal.load_asset(f"{R}/Props/BP_{bp}").generated_class(),V(*loc),unreal.Rotator(roll=0,pitch=0,yaw=yaw)); a.set_actor_label(label); a.set_folder_path(folder); return a
# Zeilenabstand 1.71 x Buchstabenhoehe, am 30.12. auf einem Spielbild gemessen.
# Beschriftung mit Live-Text, von 40_devices.py und 27_skin.py benutzt
import math
BOPT={"Font":'(FontObject="/FortUILibrary/Fonts/Burbank.Burbank",FontTypeface="Medium")',"TextJustification":"Center","Outline":"None","ShowBorder":"False","Resolution Multiplier":2.0}
def settle(a,t,ts,lines,sc):
    # Mitte des Textblocks genau auf Punkt t setzen (nach der Schriftflaeche, nicht nach dem Geraet)
    w=a.get_components_by_class(unreal.WidgetComponent)[0].get_world_location(); p=a.get_actor_location(); up=(56-.75*ts-(lines-1)*.855*ts)*sc
    a.set_actor_location(V(p.x+t[0]-w.x,p.y+t[1]-w.y,p.z+t[2]-up-w.z),False,False)
async def board(label,loc,face,w,h,text,probe,folder,color="(R=1.000000,G=1.000000,B=1.000000,A=1.000000)",**extra):
    # probe = laengster Text, der dort je steht, Zeilen mit | getrennt
    L=probe.split("|"); n=max(map(len,L)); ts=max(8,min(24,int(290/(.6*n)))); sc=min(h*.86/((1+1.71*(len(L)-1))*ts),w*.95/(n*.6*ts))
    a,e=await dev(label,"billboard",loc,((face+90+180)%360)-180,folder,{**BOPT,"Text":text,"TextSize":ts,"TextColor":color,**extra}); out.extend(e)
    a.set_actor_scale3d(V(sc,sc,sc)); settle(a,loc,ts,len(L),sc)
