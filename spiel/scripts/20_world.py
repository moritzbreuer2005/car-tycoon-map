# Feststehende Welt. Wiederholbar: loescht vorher alles mit "W_".
S.destroy_actors([a for a in S.get_all_level_actors() if a.get_actor_label().startswith("W_") or a.get_class().get_name()=="GridPlane_C"])
sm("W_Ground","Ground",(0,0,0),shadow=False); sm("W_Plaza","Plaza",(0,0,0)); sm("W_Lobby","Lobby",(0,10500,0)); sm("W_Strip","Strip",(0,13000,0))
for p,(x,y,yaw) in enumerate(PLOTS):
    sm(f"W_Floor_{p+1}","PlotFloor",(x,y,0),yaw,f"Welt/Platz {p+1}"); sm(f"W_Build_{p+1}","PlotBuild",(x,y,0),yaw,f"Welt/Platz {p+1}")
for i in range(19): sm(f"W_Shop_{i+1:02d}",f"Shop{(i*5+i//6)%6}",(-14850+i*1650,14350,0),0,"Welt/Stadt")
for i in range(6): sm(f"W_Shop_{i+20}",f"Shop{(i*5+2)%6}",((-14800,-12900,-11000,11000,12900,14800)[i],11550,0),180,"Welt/Stadt")
rnd=random.Random(7); n=0
while n<44:
    x,y=rnd.uniform(-17000,17000),rnd.uniform(-14000,10300)
    if abs(x)<10300 and abs(y)<10200: continue
    n+=1; sm(f"W_Tree_{n:02d}","Tree",(x,y,-40),rnd.uniform(0,360),"Welt/Baeume",rnd.uniform(1.0,2.2))
f"{len([l for l in al() if l.startswith('W_')])} Weltteile"
