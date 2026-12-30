T=dict(Truck="$25.5K",TruckLevel="1",Luck="$25.5K",Rebirth="$1.25M",RebirthLevel="2/5",Track="REBIRTH 1",TrackLevel="3",Seats="$4.5K",SeatsLevel="7",Pad="$128.4K",Slot="8/10  +5 PARKED",Gift="9:59",Pity="50",Mythic="100",Owner="ABCDEFGHIJKLMNOP  $1.5K",Container="LEGENDARY SPORT",Garage_1="0:19",Garage_2="$25K",Garage_3="REBIRTH 1")
A=al()
for k,v in T.items():
    a=A["P1_Sign_"+k]; out+=await set_options(a,{"Text":v if ON else ({"Owner":"FREE PLOT","Container":"PULL THE LEVER"}.get(k,""))})
    p=a.get_actor_location(); a.set_actor_location(V(p.x,p.y,p.z+20),False,False); a.set_actor_location(p,False,False)
"\n".join(out) or "ok"
