# Kameras des Vorspanns, 6 je Platz (Ort und Blickpunkt im Platz). Wiederholbar. Danach 50_wire_map.py
CAM="/CRD_CameraModes/SetupAssets/PID_CP_Devices_FixedPoint.PID_CP_Devices_FixedPoint"
SHOTS=[((150,200,1300),(3800,0,0)),((1500,-450,430),(1480,-1950,190)),((1250,850,430),(850,2350,220)),((3700,-2700,700),(4500,300,0)),((2450,-600,330),(3400,-600,190)),((-1900,0,1500),(5350,0,2350))]
S.destroy_actors([a for a in S.get_all_level_actors() if "_Intro_" in a.get_actor_label()])
for p in range(6):
    for i,(a_,b_) in enumerate(SHOTS):
        x,y,z=W(p,*a_); u,v,w=W(p,*b_); yw=math.degrees(math.atan2(v-y,u-x)); pt=math.degrees(math.atan2(w-z,math.hypot(u-x,v-y)))
        a,e=await dev(f"P{p+1}_Intro_{i+1}",CAM,(x,y,z),yw,f"Platz {p+1}/Vorspann",{"AddToPlayersOnStart":"False","Priority":30.0+i,"FieldOfView":70.0,"TransitionInTime":0.6}); out+=e; a.set_actor_rotation(unreal.Rotator(roll=0,pitch=pt,yaw=yw),False)
" | ".join(out) or "36 Kameras"
