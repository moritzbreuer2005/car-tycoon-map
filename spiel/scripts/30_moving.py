# Alles, was Verse bewegt oder versteckt. Wiederholbar.
G=[450+460*i for i in range(6)]
S.destroy_actors([a for a in S.get_all_level_actors() if re.match(r"P\d_(Car|Park|Box|Lock|Stand|Carry|Offer|Mark)|(Convoy|Race)_(Truck|Car|Start|End)",a.get_actor_label())])
for p in range(6):
    f=f"Platz {p+1}/Modelle"; n=f"P{p+1}_"; yaw=PLOTS[p][2]
    for i in range(12): prop(f"{n}Car_{i+1:02d}","Car",W(p,3900,-2400+i*420,2),Y(p,0),f)
    for i,(x,y,z,w) in enumerate(json.load(open("D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out/layout.json")).get("Stalls",[])): prop(f"{n}Park_{i+1}","Car",W(p,x,y,max(z,2)),Y(p,w),f)
    prop(n+"Offer","Container",W(p,1500,-1980,3),Y(p,0),f); prop(n+"Carry","Car",W(p,3200,-1100,200),Y(p,0),f)
    for i,g in enumerate(G): prop(f"{n}Box_{i+1}","Container",W(p,g,2600,2),Y(p,90),f); prop(f"{n}Lock_{i+1}","Lock",W(p,g,2360,0),Y(p,0),f)
    for i in range(8): prop(f"{n}Stand_{i+1}","Stand",W(p,7260,-2310+[3,4,2,5,1,6,0,7][i]*660,0),Y(p,0),f)
    for l,x,y in(("Cash",3200,-600),("Drop",3200,350),("Track",5350,0)):
        a=prop(f"{n}Mark_{l}","Marker",W(p,x,y,-30),Y(p,0),f); a.set_actor_scale3d(V(.04,.04,.04))
prop("Convoy_Truck","Convoy",(0,0,2),90,"Mitte")
for i,y in enumerate((12740,13260)):
    prop(f"Race_Car_{i+1}","Car",(-14000,y,2),0,"Rennen")
    for l,x in(("Start",-14000),("End",14000)): a=prop(f"Race_{l}_{i+1}","Marker",(x,y,-30),0,"Rennen"); a.set_actor_scale3d(V(.04,.04,.04))
f"{sum(isinstance(a,unreal.BuildingProp) for a in S.get_all_level_actors())} Props"
