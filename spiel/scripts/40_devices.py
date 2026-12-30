# Geraete eines Platzes (PS = Liste der Plaetze, 0-5) oder der Mitte (PS=["M"]). Wiederholbar.
# BW,BH = Breite und Hoehe der Schildflaeche bei Groesse 1, einmal gemessen (41_measure.py).
PS=globals().get("PS",[0]); PROBE=globals().get("PROBE",False)
G=[450+460*i for i in range(6)]
TP="/CreativeCoreDevices/SetupAssets/PID_Device_Teleporter.PID_Device_Teleporter"
CAM="/CRD_CameraModes/SetupAssets/PID_CP_Devices_FixedPoint.PID_CP_Devices_FixedPoint"
# Gemessen am 30.12. (63_mess.py), Schild Groesse 1: Schriftflaeche 300 x 125 cm, Text beginnt immer OBEN: Mitte der ersten Zeile = 56 - 0.75*TextSize ueber der Mitte.
# Grossbuchstabe = TextSize cm hoch, ein Zeichen etwa 0.6*TextSize breit, Zeilenabstand 1.25*TextSize (Zeilenabstand geschaetzt).
def settle(a,t,ts,lines,sc):
    # Mitte des Textblocks genau auf Punkt t setzen (nach der Schriftflaeche, nicht nach dem Geraet)
    w=a.get_components_by_class(unreal.WidgetComponent)[0].get_world_location(); p=a.get_actor_location(); up=(56-.75*ts-(lines-1)*.625*ts)*sc
    a.set_actor_location(V(p.x+t[0]-w.x,p.y+t[1]-w.y,p.z+t[2]-up-w.z),False,False)
async def board(label,loc,face,w,h,text,probe,folder):
    # probe = laengster Text, der dort je steht, Zeilen mit | getrennt
    L=probe.split("|"); n=max(map(len,L)); ts=max(8,min(24,int(290/(.6*n)))); sc=min(h*.86/((1+1.25*(len(L)-1))*ts),w*.95/(n*.6*ts))
    a,e=await dev(label,"billboard",loc,((face+90+180)%360)-180,folder,{**BOPT,"Text":text,"TextSize":ts,"TextColor":"(R=1.000000,G=1.000000,B=1.000000,A=1.000000)"}); out.extend(e)
    a.set_actor_scale3d(V(sc,sc,sc)); settle(a,loc,ts,len(L),sc)
async def knob(label,loc,text,folder):
    a,e=await dev(label,"button",loc,0,folder,{**KOPT,"Interaction Text":text}); out.extend(e)
BOPT={"Font":'(FontObject="/FortUILibrary/Fonts/Burbank.Burbank",FontTypeface="Medium")',"TextJustification":"Center","Outline":"None","ShowBorder":"False","Resolution Multiplier":2.0}; KOPT=globals().get("KOPT",{"VisibleDuringGame":"False","InteractTime":"0.0","InteractionRadius":"2.5"})
BTN=dict(Truck=(500,-1350,"Upgrade truck"),Luck=(900,-1350,"Luck x2"),Pull=(1300,-1350,"Pull"),Buy=(1700,-1350,"Buy container"),Auto=(2100,-1350,"Auto pull on / off"),Rebirth=(2650,-1350,"Rebirth"),Album=(330,-900,"Collection"),Gift=(330,1250,"Free gift"),Track=(3050,1350,"Bigger track"),Seats=(3050,-1500,"More seats"))
SIGN=dict(Owner=(-2,200,620,180,1400,200,"FREE PLOT","ABCDEFGHIJKLMNOP|1000 CARS  $999Qa/s"),Container=(1500,-2302,570,90,700,150,"PULL THE LEVER","LEGENDARY SPORT|$999.9Qa"),AlbumInfo=(159,-1041,260,45,370,250,"COLLECTION","COLLECTION"))
# Bildschild: Bild, Mitte x,y,z, Blickrichtung, Hoehe, Live-Texte {Schild: (Feld im Bild x,y,w,h, Farbe, Probe)}
WHITE,YEL="FFFFFF","FFE47A"; UP=lambda k,l:{k:(906,726,824,112,WHITE,"$25.5K"),k+"Level":(405,718,200,130,YEL,l)}
FACE={"Truck":("truck_luck",478,-1800,270,90,240,UP("Truck","1")),"Rebirth":("rebirth",2650,-1800,265,90,270,UP("Rebirth","0/5")),"Track":("bigger_track",3300,1800,280,180,270,UP("Track","1")),"Seats":("seats",3300,-1950,280,180,270,UP("Seats","0")),
 "Luck":("luck_x2",905,-1700,230,90,162,{"Luck":(880,765,860,100,YEL,"$25.5K")}),"Auto":("auto_pull_off",2100,-1700,230,90,172,{}),"Pad":("cash_pad",3490,-600,295,180,214,{"Pad":(200,565,1520,170,YEL,"$128.4K")}),
 "Slot":("car_counter",3518,185,490,180,190,{"Slot":(200,565,1520,270,YEL,"8/10  +5 PARKED")}),"Parking":("parking",3518,525,490,180,190,{}),"Gift":("free_gift",180,1500,270,-45,190,{"Gift":(900,680,820,170,WHITE,"9:59")}),
 "Pity":("legendary_in",1720,-1630,75,90,124,{"Pity":(890,425,800,400,WHITE,"50")}),"Mythic":("mythic_in",1280,-1630,75,90,124,{"Mythic":(890,425,800,400,WHITE,"100")})}
# Parkplatz: Orte kommen aus models/out/layout.json. PARKF = Feld fuer "1/3" im Bild sign_next_cars
LAY=json.load(open("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out/layout.json")); PARKF=globals().get("PARKF",(850,530,880,270))
if "BestButton" in LAY:
    BTN["Best"]=(*LAY["BestButton"][:2],"Best cars drive"); BTN["Park"]=(*LAY["ParkButton"][:2],"Next cars")
    if "ParkingSign" in LAY: FACE["ParkGate"]=("parking",*LAY["ParkingSign"],{})
    FACE["Best"]=("best_cars",*LAY["BestSign"],{}); FACE["ParkInfo"]=("next_cars",*LAY["ParkSign"],{"Park":(*PARKF,YEL,"10/10")})
hexc=lambda h:"(R=%.6f,G=%.6f,B=%.6f,A=1.000000)"%tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(0,2,4)))
# TS = Textgroesse, LH und CW = Hoehe und Breite eines Zeichens in cm bei Geraetegroesse 1 (aus 41_measure.py und einem Bild)
TS,LH,CW=globals().get("TXT",(24,24.0,14.4))
async def live(label,sign,field,folder,text):
    # Live-Text genau ueber dem Feld im Bild; sign = Mitte, Blickrichtung, Hoehe der Bildflaeche
    (x,y,z),fa,H=sign; fx,fy,fw,fh,col,probe=field; k=H/1080; r=math.radians(fa); c,s=math.cos(r),math.sin(r)
    right=(fx+fw/2-960)*k; up=(540-fy-fh/2)*k; sc=min(fh*k*.95/LH,fw*k*.94/(CW*len(probe)))
    a,e=await dev(label,"billboard",(x,y,z),((fa+90+180)%360)-180,folder,{**BOPT,"Text":text,"TextSize":TS,"TextColor":hexc(col)}); out.extend(e); a.set_actor_scale3d(V(sc,sc,sc))
    settle(a,(x+c*13+s*right,y+s*13-c*right,z+up),TS,1,sc)
def face(label,img,sign,folder,moving=False):
    (x,y,z),fa,H=sign; r=math.radians(fa); loc=(x+math.cos(r)*9,y+math.sin(r)*9,z); k=H/56.25; mi=unreal.load_asset(f"{R}/Materials/MI_sign_{img}")
    if moving: a=prop(label,"Sign",loc,fa,folder)
    else: a=S.spawn_actor_from_class(unreal.StaticMeshActor,V(*loc),unreal.Rotator(roll=0,pitch=0,yaw=fa)); a.static_mesh_component.set_static_mesh(unreal.load_asset(R+"/Meshes/SM_SignFace")); a.static_mesh_component.set_collision_profile_name("NoCollision"); a.set_actor_label(label); a.set_folder_path(folder)
    a.static_mesh_component.set_material(0,mi); a.set_actor_scale3d(V(k,k,k)); return a
for p in PS:
    if p=="M": continue
    n=f"P{p+1}_"; f=f"Platz {p+1}"
    S.destroy_actors([a for a in S.get_all_level_actors() if a.get_actor_label().startswith((n+"Btn",n+"Sign",n+"Home",n+"Face"))])
    a,e=await dev(n+"Home",TP,W(p,700,200,5),Y(p,0),f,{"Knob_TeleporterGroup":"Group_"+"BCDEFG"[p],"Knob_TargetTeleporterGroup":"Group_"+"BCDEFG"[p],"Teleporter Rift Visible":"False","Play Visual Effects":"False","Play Sound Effects":"False","Face Player In Teleporter Direction":"Yes"}); out+=e
    for k,(x,y,t) in BTN.items(): await knob(n+"Btn_"+k,W(p,x,y,100),t,f+"/Knoepfe")
    for i,g in enumerate(G):
        await knob(f"{n}Btn_Garage_{i+1}",W(p,g+185,2130,100),"Garage",f+"/Knoepfe"); 
        sg=(W(p,g,2250,425),Y(p,-90),210); face(f"{n}Face_Garage_{i+1}","garage_empty",sg,f+"/Schilder",True)
        r=math.radians(sg[1]); k=210/1080; d=(170+220-960)*k; u=(540-325-245)*k; a=face(f"{n}Face_Number_{i+1}",f"number_{i+1}",((sg[0][0]+math.sin(r)*d+math.cos(r)*3,sg[0][1]-math.cos(r)*d+math.sin(r)*3,sg[0][2]+u),sg[1],80),f+"/Schilder"); z=a.get_actor_scale3d(); a.set_actor_scale3d(V(z.x,z.y*9/16,z.z))
        await live(f"{n}Sign_Garage_{i+1}",sg,(965,560,765,240,WHITE,"REBIRTH 1"),f+"/Schilder","REBIRTH 1" if PROBE else " ")
    for k,(x,y,z,fa,w,h,t,s) in SIGN.items(): await board(n+"Sign_"+k,W(p,x,y,z),Y(p,fa),w,h,t,s,f+"/Schilder")
    for k,(img,x,y,z,fa,H,tx) in FACE.items():
        sg=(W(p,x,y,z),Y(p,fa),H); face(n+"Face_"+k,img,sg,f+"/Schilder",k=="Auto")
        for t,fd in tx.items(): await live(n+"Sign_"+t,sg,fd,f+"/Schilder",fd[5] if PROBE else " ")
if "M" in PS:
    drop(["Convoy_Btn","Convoy_Btn2","Convoy_Sign","Race_Btn_Bot","Race_Btn_Player","Race_Sign","Race_Sign_Bot","Race_Sign_Player","Race_Cam_Start","Race_Cam_End"]+[f"Spawn_{i}" for i in range(1,9)])
    S.destroy_actors([a for a in S.get_all_level_actors() if a.get_class().get_name() in("BP_Creative_Player_Spawner_Prop_C",) and not a.get_actor_label().startswith("Spawn_")])
    await knob("Convoy_Btn",(-420,-520,100),"Pull together",f"Mitte"); drop(["Convoy_Face","Race_Face"]); sg=((-700,-650,450),-135,300); face("Convoy_Face","golden_convoy",sg,"Mitte"); await live("Convoy_Sign",sg,(560,722,800,106,WHITE,"12/30  0:45"),"Mitte","SOON")
    await knob("Race_Btn_Bot",(-300,10340,100),"Race a bot","Rennen"); await knob("Race_Btn_Player",(300,10340,100),"Race a player","Rennen"); face("Race_Face","drag_race",((270,10800,360),-90,370),"Rennen"); await board("Race_Sign",(-350,10784,360),-90,520,300,"DRAG RACE","THE GREEN|THE GREEN","Rennen")
    await board("Race_Sign_Bot",(-300,10440,136),-90,240,56,"VS BOT","VS PLAYER","Rennen"); await board("Race_Sign_Player",(300,10440,136),-90,240,56,"VS PLAYER","VS PLAYER","Rennen")
    for i in range(6):
        a,e=await dev(f"Spawn_{i+1}","pad",(-700+280*i,-2600,2),90,"Mitte",{"VisibleInGame":"False"}); out+=e
    look=lambda x,y,z,tx,ty,tz:(math.degrees(math.atan2(ty-y,tx-x)),math.degrees(math.atan2(tz-z,math.hypot(tx-x,ty-y))))
    for l,a_ in(("Race_Cam_Start",(-15150,13000,430,-13000,13000,60)),("Race_Cam_End",(15450,13000,430,12500,13000,40))):
        yw,pt=look(*a_); a,e=await dev(l,CAM,a_[:3],yw,"Rennen",{"AddToPlayersOnStart":"False","Priority":10.0 if l.endswith("Start") else 20.0,"FieldOfView":70.0,"TransitionInTime":0.3}); out+=e; a.set_actor_rotation(unreal.Rotator(roll=0,pitch=pt,yaw=yw),False)
"fertig "+str(PS)+" "+(" | ".join(out) or "ohne Fehler")
