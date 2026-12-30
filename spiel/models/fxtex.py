# Kachelbares Muster 256: R Risse, G Sterne, B Wolken
import math,random; from PIL import Image
r=random.Random(4); N=256; P=[(r.random(),r.random()) for _ in range(24)]; w=lambda d:min(abs(d),1-abs(d)); W=[(a,b,r.random()*6.28) for a in range(-2,3) for b in range(1,4)]; S=[(r.random(),r.random(),r.choice((.005,.005,.009,.015))) for _ in range(60)]
G=[[0]*N for _ in range(N)]
for px,py,s in S:
    k=int(s*2.4*N)+1
    for dy in range(-k,k+1):
        for dx in range(-k,k+1): v=max(0,1-(math.sqrt(abs(dx)/N)+math.sqrt(abs(dy)/N))/math.sqrt(s*2.2)); X,Y=(int(px*N)+dx)%N,(int(py*N)+dy)%N; G[Y][X]=max(G[Y][X],v**.5)
im=Image.new("RGB",(N,N)); O=[]
for j in range(N):
    for i in range(N):
        x,y=i/N,j/N; d=sorted(w(x-a)**2+w(y-b)**2 for a,b in P)[:2]; e=math.sqrt(d[1])-math.sqrt(d[0]); R=max(0,1-e/.022)**.8+.3*max(0,1-e/.08)
        B=sum(math.sin(6.2832*(a*x+b*y)+f)/(abs(a)+b) for a,b,f in W)/5+.5; O.append(tuple(int(255*max(0,min(1,v))) for v in(R,G[j][i],(B-.25)/.5)))
im.putdata(O); im.save("out_fx/T_FxPattern.png")
