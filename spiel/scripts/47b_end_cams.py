# Schluss: zwei Kameras am letzten Wagen (Final_1), eine auf der Hauptstrasse, dazu der Wagen fuer die letzte Fahrt. Danach 51b_wire_end.py
import math
CAM="/CRD_CameraModes/SetupAssets/PID_CP_Devices_FixedPoint.PID_CP_Devices_FixedPoint"
drop([l for l in al() if l.startswith("End_")])
for i,((x,y,z),(u,v,w)) in enumerate((((1010,2720,190),(1500,3250,120)),((850,3950,330),(1500,3250,110)),((230,-700,260),(0,-5000,120)))):
    yw=math.degrees(math.atan2(v-y,u-x)); pt=math.degrees(math.atan2(w-z,math.hypot(u-x,v-y)))
    a,e=await dev(f"End_Cam_{i+1}",CAM,(x,y,z),yw,"Mitte/Schluss",{"AddToPlayersOnStart":"False","Priority":40.0+i,"FieldOfView":70.0,"TransitionInTime":0.6 if i!=1 else 2.5}); out+=e; a.set_actor_rotation(unreal.Rotator(roll=0,pitch=pt,yaw=yw),False)
prop("End_Car","Car",(0,-1500,-600),-90,"Mitte/Schluss")
" | ".join(out) or "3 Kameras, 1 Wagen"
