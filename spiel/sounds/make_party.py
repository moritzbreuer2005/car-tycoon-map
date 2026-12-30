# Party-Start, 3,6 s: drei Druckluft-Fanfaren, Trommeln, Jubelrauschen, Dur-Akkord. Laut ausgesteuert.
import sys,os,wave,array,random,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from make_sounds import *
r=random.Random(4); b=buf(3.6); H=((1,1,9),(2,.7,9),(3,.55,9),(4,.35,9),(5,.25,9))
for at,d in((0,.16),(.22,.16),(.44,.62)):
    for n in("A#4","D5"): mix(b,at,tone(hz(n),d,H,a=.008,rel=.05),.20)
for i in range(12): t=i*.25; mix(b,t,tone(150,.22,((1,1,.07),),a=.002,rel=.02,f1=48,glide=.09),.75)
for n,g in(("A#4",.16),("D5",.16),("F5",.16),("A#5",.13)): mix(b,1.05,tone(hz(n),1.9,((1,1,.9),(2,.4,.5),(3,.2,.3)),a=.01,rel=.4),g)
lp=0; n=int(2.9*SR); c=[0.0]*n
for i in range(n):
    t=i/SR; lp+=.22*(r.uniform(-1,1)-lp); c[i]=lp*min(1,t/.5)*min(1,(2.9-t)/1.1)*(.8+.2*math.sin(TAU*7*t+math.sin(TAU*2.3*t)))
mix(b,.6,c,.55); p=max(map(abs,b)); b=[math.tanh(1.6*v/p)/math.tanh(1.6)*.97 for v in b]; b=edge(b,.002,.15)
w=wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"S_Party.wav"),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array("h",[int(32767*v) for v in b]).tobytes()); w.close(); print("S_Party",max(map(abs,b)))
