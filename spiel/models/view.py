# Vorschau ohne Editor: einfacher Tiefenpuffer-Ersatz (Maler-Verfahren), reicht zum Beurteilen der Formen.
import math
from PIL import Image,ImageDraw
from geo import *
COL={n:tuple(int(h[k:k+2],16) for k in(0,2,4)) for n,h,_ in PAL}
def draw(m,W=640,H=420,yaw=-35,pitch=22,paint=(240,240,245),pad=1.12,bg=(150,205,240)):
    y,p=math.radians(yaw),math.radians(pitch); cy,sy,cp,sp=math.cos(y),math.sin(y),math.cos(p),math.sin(p)
    def T(v):
        a=v[0]*cy-v[1]*sy; b=v[0]*sy+v[1]*cy; return b, v[2]*cp-a*sp*-1*-1, a*cp+v[2]*sp
    # Blick entlang -X: a ist die Tiefe
    L=(.45,-.35,.82); P=[]
    for a,b,c,n,col,sl in m.t:
        d=(n[0]*cy-n[1]*sy)*cp+n[2]*sp
        if d<=0: continue
        q=[T(v) for v in(a,b,c)]; s=.55+.45*max(0,dot(n,L)); k=paint if sl!="Pal" else COL[col]
        P.append((sum(v[2] for v in q)/3,q,tuple(int(min(255,x*s)) for x in k)))
    P.sort(key=lambda t:t[0]); xs=[v[0] for t in P for v in t[1]]; zs=[v[1] for t in P for v in t[1]]
    f=min(W/((max(xs)-min(xs))*pad),H/((max(zs)-min(zs))*pad)); mx,mz=(max(xs)+min(xs))/2,(max(zs)+min(zs))/2
    im=Image.new("RGB",(W*2,H*2),bg); d=ImageDraw.Draw(im)
    for _,q,c in P: d.polygon([((W/2+(v[0]-mx)*f)*2,(H/2-(v[1]-mz)*f)*2) for v in q],fill=c)
    return im.resize((W,H))
def sheet(ms,path,cols=4,**k):
    I=[draw(m,**{**k,**(o or {})}) for m,o in ms]; w,h=I[0].size; S=Image.new("RGB",(w*cols,h*((len(I)+cols-1)//cols)))
    for i,x in enumerate(I): S.paste(x,(i%cols*w,i//cols*h))
    S.save(path)
if __name__=="__main__":
    from cars import CARS
    pc=[(245,246,250),(63,169,255),(163,73,255),(255,180,0),(255,59,59)]
    sheet([(c,{"paint":pc[i%5]}) for i,c in enumerate(CARS)]+[(CARS[3],{"yaw":140}),(CARS[8],{"yaw":145,"paint":pc[3]})],"cars.png",4,W=480,H=300)
