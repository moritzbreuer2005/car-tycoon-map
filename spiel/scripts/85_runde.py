import json,re,math
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"; R=json.load(open(B+"pruef/teile.json"))
mk=[r for r in R if r[1]=="BP_Marker_C" and math.dist(r[3:5],(7350,-6400))<300]; print([(r[0],[round(v) for v in r[3:6]],r[6:10]) for r in mk])
s=open(B+"verse/car_tables.verse",encoding="utf8").read(); L=eval("["+re.search(r"TrackShape:.*?array\{(.*?)\}",s).group(1)+"]"); up=float(re.search(r"UpTrackHeight:float = ([\d.]+)",s+open(B+"verse/car_manager.verse",encoding="utf8").read()).group(1))
A=(0,0,0,7350,-6400,-30); n=len(L); P=[(A[3]+x,A[4]+y) for x,y in L]; z=A[5]+32; print(n,"Punkte, Hoehe",z,up,"Runde",round(sum(math.dist(P[i],P[(i+1)%n]) for i in range(n))))
o=open(B+"pruef/teile.txt","a")
for h,name in((0,"Sim_Unten"),(up,"Sim_Oben")):
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]; y=lambda p,q:math.atan2(q[1]-p[1],q[0]-p[0]); w=y(b,c)
        for k,f in((0,0),(1,.5)): x=[b[j]+(c[j]-b[j])*f for j in(0,1)]; d=(y(c,P[(i+2)%n])-w+math.pi)%(2*math.pi)-math.pi; t=w+d*f; o.write("\t".join(map(str,[f"{name}_{i}_{k}","Sim","SM_AlleAutos",x[0],x[1],z+h,0,0,math.sin(t/2),math.cos(t/2),1,1,1,1,""]))+"\n")
o.close()
m=n//12; ds=[math.dist(P[i*2%n],P[(i*2+2)%n]) for i in range(12)]; print("Abstand der 12 Autos",round(min(ds)),"bis",round(max(ds)))
