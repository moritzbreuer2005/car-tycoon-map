# Der Skin des Besitzers riesig ueber jeder Strecke, ohne Plattform. Ueber dem Kopf der Name, unter den Fuessen der Verdienst, je vier Seiten. PS = Plaetze. Wiederholbar.
PR="/CRD_PlayerRef/SetupAssets/PID_Device_PlayerReference.PID_Device_PlayerReference"; KK=12; CX,FEET,OFF=5350,2000,1100
SOPT={"bShowBase":"False","PlayAudio":"False","Hologram Animation":"Hands on Hips 1","Hologram Effect Strength":0.0,"Use First Local Player Visual if Empty":"False"}
GOLD="(R=1.000000,G=0.780000,B=0.060000,A=1.000000)"; GREEN="(R=0.150000,G=1.000000,B=0.250000,A=1.000000)"
for p in globals().get("PS",range(6)):
    n=f"P{p+1}_"; f=f"Platz {p+1}/Himmel"; drop([n+"Skin",n+"SkyBase",n+"SkyRing"]+[f"{n}{k}_{i}" for k in("Sky","SkyCash") for i in range(1,5)])
    a,e=await dev(n+"Skin",PR,W(p,CX,0,FEET-69),Y(p,180),f,SOPT); out+=e; a.set_actor_scale3d(V(KK,KK,KK))
    for i,(dx,dy,fa) in enumerate(((-OFF,0,180),(OFF,0,0),(0,-OFF,-90),(0,OFF,90))):
        await board(f"{n}Sky_{i+1}",W(p,CX+dx,dy,FEET+2720),Y(p,fa),2900,400,"FREE PLOT","ABCDEFGHIJKLMNOP",f,GOLD,Outline="Thick")
        await board(f"{n}SkyCash_{i+1}",W(p,CX+dx,dy,FEET-380),Y(p,fa),2300,450," ","$999.9Qa/s",f,GREEN,Outline="Thick")
"fertig "+(" | ".join(out) or "ohne Fehler")
