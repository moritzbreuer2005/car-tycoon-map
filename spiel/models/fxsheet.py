import sys; from view2 import *; import view2,fx,geo
for M_ in(view2,geo,sys.modules.get("view")):
    if M_ and hasattr(M_,"COL"): M_.COL.update({"fx_"+n:tuple(int(h[k:k+2],16) for k in(0,2,4)) for n,h in fx.FXP.items()})
for M_ in(view2,geo):
    if hasattr(M_,"GLOW"): M_.GLOW.update({"fx_"+n:1 for n in fx.FXP})
I=[]
for i,st in((6,5),(6,6),(6,7),(6,8),(3,7),(10,8)):
    m=fx.build(i,st,fx.boss() if i==10 else None,("red","gold","magenta") if i==10 else None); c=fx.view_copy(m); p={5:(20,60,30),6:(150,255,210),7:(35,18,14),8:(120,60,200)}[st]
    for y in(35,212): I.append(around(c,y,15,W=640,H=400,paint=(220,30,40) if i==10 else p,dist=2.1,ss=1))
tile(I,"fx.png",4)
