from view import *; from world import *
p=floor().add(build())
for i in range(8): p.add(stand(),7260,-2310+i*660,0)
for i,g in enumerate(GAR): p.add(container() if i<2 else lock(),g,2620 if i<2 else 2330,0,90 if i<2 else 0,paint="green")
p.add(container(),*OFFER,0,0,paint="purple"); p.add(lever(),*BTN["Pull"],86)
draw(p,1500,1000,yaw=200,pitch=42).save("plot.png"); draw(p,1500,800,yaw=230,pitch=20).save("plot2.png")
sheet([(f(),{}) for f in (container,lock,convoy,stand,light,lobby,tree)]+[(shop(i+3),{"yaw":70}) for i in range(5)],"parts.png",4,W=460,H=320)
