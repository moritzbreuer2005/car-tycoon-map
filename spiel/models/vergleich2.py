# Vorher/nachher fuer Autos und Gebaeude: links Stand vor dem 30.12.2026, rechts neu
import sys,importlib.util
from PIL import Image,ImageDraw,ImageFont
from view2 import *; import world as wn, cars as cn
def alt(d,n):
    sp=importlib.util.spec_from_file_location(n+"_alt",f"{d}/{n}.py"); a=importlib.util.module_from_spec(sp); sp.loader.exec_module(a); return a
co=alt("src_v3","cars"); wo=alt("src_v4","world"); W,H=640,400; F=ImageFont.truetype("../design_repo/car-map-design/fonts/Kanit-BlackItalic.ttf",38)
def reihe(k):
    A=lambda a,b,y,p,c,t=(255,111,200):[around(m,y,p,W=W,H=H,paint=c,trim=t,dist=1.42 if t else 1.3,ss=1.4) for m in(a,b)]
    if k<3: i=(1,6,9)[k]; return A(co.CARS[i],cn.CARS[i],38,11,((63,169,255),(255,180,0),(255,59,59))[k])
    if k==3: return A(wo.container(),wn.container(),40,16,(163,73,255))
    if k<7: i=(1,2,3)[k-4]; return [render(m,(950,-1500,560),(0,250,560 if i==1 else 430),W,H,78 if i==1 else 66,ss=1.4) for m in(wo.shop(i),wn.shop(i))]
    p=wo.build().add(wo.floor()); q=wn.build().add(wn.floor()).add(wn.plotdetail()); return [render(m,(700,1050,240),(1350,2600,330),W,H,80,ss=1.4) for m in(p,q)]
if sys.argv[1]=="teil":
    for k in map(int,sys.argv[2:]): a,b=reihe(k); S=Image.new("RGB",(W*2,H)); S.paste(a,(0,0)); S.paste(b,(W,0)); S.save(f"_v{k}.png")
else:
    S=Image.new("RGB",(W*4,H*4+60),(11,26,60)); d=ImageDraw.Draw(S)
    for x,t in enumerate(("VORHER","NACHHER")*2): d.text((W*x+W/2,30),t,font=F,fill=(255,207,74),anchor="mm")
    for k in range(8): S.paste(Image.open(f"_v{k}.png"),(k//4*W*2,60+k%4*H))
    S.save(sys.argv[2])
