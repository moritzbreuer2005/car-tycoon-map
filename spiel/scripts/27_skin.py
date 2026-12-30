# Riesenfigur mit dem Skin des Besitzers ueber jeder Strecke, darueber ein Ring mit Name und Umsatz. PS = Plaetze. Wiederholbar. Vorher 10f_extra.py, 18_lods.py.
PR="/CRD_PlayerRef/SetupAssets/PID_Device_PlayerReference.PID_Device_PlayerReference"; KK=12; CX,FEET,RING=5350,920,3780
SOPT={"bShowBase":"False","PlayAudio":"False","Hologram Animation":"Hands on Hips 1","Use First Local Player Visual if Empty":"False"}
for p in globals().get("PS",range(6)):
    n=f"P{p+1}_"; f=f"Platz {p+1}/Himmel"; drop([n+"Skin",n+"SkyBase",n+"SkyRing"]+[f"{n}Sky_{i}" for i in range(1,5)])
    a,e=await dev(n+"Skin",PR,W(p,CX,0,FEET-69),Y(p,180),f,SOPT); out+=e; a.set_actor_scale3d(V(KK,KK,KK))
    for l,m_,z,k in(("SkyBase","SkinBase",FEET+6,1.85),("SkyRing","SkyRing",RING,1)): sm(n+l,m_,W(p,CX,0,z),Y(p,0),f,k,False).static_mesh_component.set_collision_profile_name("NoCollision")
    for i,(dx,dy,fa) in enumerate(((-1526,0,180),(1526,0,0),(0,-1526,-90),(0,1526,90))):
        await board(f"{n}Sky_{i+1}",W(p,CX+dx,dy,RING),Y(p,fa),2850,800,"FREE PLOT","ABCDEFGHIJKLMNOP|$999.9Qa/s",f,"(R=1.000000,G=0.780000,B=0.060000,A=1.000000)")
"fertig "+(" | ".join(out) or "ohne Fehler")
