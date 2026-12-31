# Runde Boost-Karten und ihre Symbole nach ../boost_out. Aufruf: py -3.12 make_boosts.py
import os,sys,math
sys.argv=[sys.argv[0],"~nichts~"]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make_art import *
O2=B+"/boost_out/"
def c(cx,cy,r,n=40): return ring(n,r,0,cx,cy)
def curve(P,n=14):
    # glatte Linie durch quadratische Bezier-Stuecke: Start, (Kontrolle, Ende), ...
    out=[P[0]]
    for i in range(1,len(P)-1,2):
        a,b,d=out[-1],P[i],P[i+1]; out+=[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*d[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*d[1]) for t in[k/n for k in range(1,n+1)]]
    return out
def rot(p,a,cx=50,cy=50):
    a=math.radians(a); return [(cx+(x-cx)*math.cos(a)-(y-cy)*math.sin(a),cy+(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in p]
def P(s,p,f,x,y,z): s.poly(at(p,x,y,z),f)
def luck(s,x,y,z):
    leaf=curve([(50,52),(20,50),(20,28),(20,8),(36,10),(46,11),(50,22),(54,11),(64,10),(80,8),(80,28),(80,50),(50,52)])
    leaf=[(50+(a-50)*.72,52+(b-52)*.94) for a,b in leaf]
    s.shape([(curve([(50,52),(54,78),(72,96),(66,98),(60,98),(46,84),(46,52)]),GRD)]+[(rot(leaf,a,50,50),GREEN) for a in(45,135,225,315)],x,y,z,6)
    for a in(45,135,225,315):
        P(s,rot([(a1+(50-a1)*.34-3,b1+(30-b1)*.34-1) for a1,b1 in leaf],a),GRL,x,y,z); P(s,rot([(49,50),(51,50),(51,26),(49,26)],a),GRD,x,y,z)
    P(s,c(50,50,5),GL,x,y,z)
def cash(s,x,y,z):
    s.png("icons/icon_cash.png",x-2*z,y+4*z,100*z)
    s.shape([(c(80,22,19),GOLD)],x,y,z,5); P(s,c(78,20,14),GL,x,y,z); s.text("x2",x+63*z,y+11*z,34*z,22*z,WHITE,sw=.24)
def mystery(s,x,y,z):
    s.shape([([(10,40),(90,40),(90,94),(10,94)],"#7A2BE0"),([(4,24),(96,24),(96,44),(4,44)],"#B56BFF"),(curve([(50,24),(20,26),(20,10),(30,0),(50,24)]),GOLD),(curve([(50,24),(80,26),(80,10),(70,0),(50,24)]),GD)],x,y,z,6)
    P(s,[(10,44),(40,44),(26,94),(10,94)],"#9145F2",x,y,z); s.text("?",x+26*z,y+36*z,48*z,60*z,GL,sw=.2)
def bomb(s,x,y,z):
    s.shape([(curve([(60,26),(66,8),(82,14),(86,18),(82,22),(70,18),(68,30)]),"#C98A3C"),(rot([(52,18),(76,18),(76,34),(52,34)],28,64,26),STEEL),(c(46,60,36),GRD)],x,y,z,6)
    P(s,c(43,57,31),GREEN,x,y,z); P(s,rot([(a*1,b) for a,b in ring(24,[9],0,28,40)],0),"#BFFFD0",x,y,z)
    s.text("$",x+24*z,y+38*z,44*z,46*z,WHITE,sw=.2)
    s.shape([(ring(16,[17,8],0,87,16),ORANGE)],x,y,z,4); P(s,ring(16,[11,5],0,87,16),GL,x,y,z)
def magnet(s,x,y,z):
    def u(r1,r2,yb): return rot([(50+r1*math.cos(t),46-r1*math.sin(t)) for t in[math.pi*k/24 for k in range(25)]]+[(50-r1,yb),(50-r2,yb)]+[(50-r2*math.cos(t),46-r2*math.sin(t)) for t in[math.pi*k/24 for k in range(25)]]+[(50+r2,yb),(50+r1,yb)],35)
    tip=lambda a,b:rot([(a,72),(b,72),(b,92),(a,92)],35)
    s.shape([(u(38,15,74),RED),(tip(12,35),WHITE),(tip(65,88),WHITE)],x,y,z,6)
    P(s,rot([(50+34*math.cos(t),46-34*math.sin(t)) for t in[math.pi*k/24 for k in range(8,23)]]+[(50+27*math.cos(t),46-27*math.sin(t)) for t in[math.pi*k/24 for k in range(22,7,-1)]],35),"#FF8A90",x,y,z)
    for t in((28,92),(81,92)): P(s,rot([(t[0],72),(t[0]+7,72),(t[0]+7,92),(t[0],92)],35),"#C6D2EC",x,y,z)
def bolt(s,x,y,z,a=GOLD,b=GL): s.shape([([(62,2),(18,54),(43,54),(32,98),(84,38),(56,38),(76,2)],a)],x,y,z,6); P(s,[(62,2),(68,2),(38,46),(27,46)],b,x,y,z); P(s,[(56,38),(84,38),(32,98),(52,56)],GD,x,y,z)
def turbo(s,x,y,z):
    s.shape([([(50,6),(97,38),(90,48),(88,47),(88,94),(12,94),(12,47),(10,48),(3,38)],WHITE)],x,y,z,6)
    P(s,[(50,6),(97,38),(90,48),(50,21),(10,48),(3,38)],RED,x,y,z); P(s,[(50,6),(50,12),(9,42),(3,38)],"#FF8A90",x,y,z); P(s,[(22,52),(78,52),(78,94),(22,94)],NAVY,x,y,z)
    for k in range(3): P(s,[(22,62+k*11),(78,62+k*11),(78,65+k*11),(22,65+k*11)],BL,x,y,z)
    bolt(s,x+24*z,y+34*z,z*.56)
def speed(s,x,y,z):
    # Turnschuh mit Fluegel und Fahrtstreifen
    s.shape([(curve([(30,34),(44,44),(56,32),(62,52),(82,58),(97,62),(95,78),(60,82),(28,78),(24,56),(30,34)]),BLUE),(curve([(26,76),(60,82),(96,76),(98,84),(92,90),(60,94),(30,90),(22,86),(26,76)]),WHITE)],x,y,z,6)
    P(s,curve([(33,42),(44,52),(55,42),(58,54),(70,58),(50,64),(32,58),(30,50),(33,42)]),BL,x,y,z)
    for k in range(3): P(s,[(56+k*8,50+k*4),(61+k*8,48+k*4),(58+k*8,59+k*3),(53+k*8,60+k*3)],WHITE,x,y,z)
    s.shape([(curve([(40,66),(20,60),(6,34),(26,36),(34,44),(24,28),(26,14),(44,30),(52,58),(48,66),(40,66)]),GOLD)],x,y,z,4); P(s,curve([(40,60),(26,54),(16,42),(32,44),(42,54),(34,38),(32,26),(44,40),(48,58),(44,60),(40,60)]),GL,x,y,z)
    for a,b,w in((2,70,14),(0,82,16)): s.shape([([(a,b),(a+w,b),(a+w,b+5),(a,b+5)],WHITE)],x,y,z,3)
def party(s,x,y,z):
    s.shape([([(8,94),(32,34),(68,70)],GOLD),(rot(c(50,52,26),0)[:0] or [(50+27*math.cos(t)*.42-0,52+27*math.sin(t)) for t in[2*math.pi*k/30 for k in range(30)]],GD)][:1],x,y,z,6)
    P(s,[(8,94),(32,34),(41,43)],GL,x,y,z); s.clip(lambda a:a.poly(at([(8,94),(32,34),(68,70)],x,y,z),INK),lambda a:[a.poly(at(q,x,y,z),RED) for q in([(20,60),(27,45),(58,76),(43,82)],[(10,88),(15,75),(27,87),(14,92)])])
    e=rot([(50+26*math.cos(t),52+9*math.sin(t)) for t in[2*math.pi*k/30 for k in range(30)]],45,50,52); s.shape([(e,GD)],x,y,z,5); P(s,rot([(50+20*math.cos(t),52+5*math.sin(t)) for t in[2*math.pi*k/30 for k in range(30)]],45,50,52),INK,x,y,z)
    s.shape([(curve([(52,48),(44,30),(56,22),(66,14),(58,4),(66,2),(76,16),(64,27),(54,34),(60,46),(52,48)]),"#FF5FA8"),(curve([(58,54),(72,58),(78,46),(84,36),(97,42),(98,48),(86,46),(84,54),(76,68),(56,60),(58,54)]),BL),(ring(10,[12,6],0,84,20),GOLD),(c(36,16,6),GREEN),(c(88,72,6),RED),(rot([(72,30),(80,30),(80,36),(72,36)],25,76,33),GRL),(rot([(16,22),(24,22),(24,28),(16,28)],-20,20,25),"#B56BFF")],x,y,z,4)
def lastcar(s,x,y,z):
    s.shape([(ring(10,[49,23],0,50,53),GOLD)],x,y,z,6); R=ring(10,[49,23],0,50,53)
    for i in range(0,10,2): P(s,[R[i],R[(i+1)%10],(50,53)],GD if 2<=i<=4 else "#FFD24D",x,y,z); P(s,[R[i],R[i-1],(50,53)],GL if i in(0,8) else GOLD,x,y,z)
IC=dict(party=(party,"#7A2BE0","#B56BFF"),bomb=(bomb,"#0F7F3B","#2FC75B"),luck=(luck,"#1546C9","#4C83FF"),cash=(cash,"#0F7F3B","#2FC75B"),magnet=(magnet,"#A81F3A","#F2505E"),turbo=(turbo,"#C95A00","#FF9A2E"),speed=(speed,"#0B78B8","#35B8F5"),mystery=(mystery,"#5A1FB0","#9145F2"),star=(lastcar,"#2B2140","#8A5A00"))
W,HH=312,64
def card(n):
    f,a,b=IC[n]; s=Pic(W,HH,2)
    s.round(0,3,W,61,30.5,INK); s.round(0,0,W,60,30,INK); s.round(3,3,W-6,54,27,WHITE); s.round(6,6,W-12,48,24,a)
    s.clip(lambda p:p.round(6,6,W-12,48,24,INK),lambda p:(p.rect(0,6,W,20,mix(a,b,.55)),p.poly([(W-70,0),(W-40,0),(W-74,60),(W-104,60)],mix(a,WHITE,.18)),p.poly([(W-30,0),(W-22,0),(W-56,60),(W-64,60)],mix(a,WHITE,.18))))
    s.round(69,42,W-86,9,4.5,INK)
    s.poly(c(31,30,30.5,60),INK); s.poly(c(31,30,27.5,60),WHITE); s.poly(c(31,30,24.5,60),a); s.clip(lambda p:p.poly(c(31,30,24.5,60),INK),lambda p:p.poly(c(26,22,22,60),b))
    f(s,31-22,30-22.5,.44)
    s.im.resize((W*2,HH*2),Image.LANCZOS).save(O2+f"T_boost_{n}.png",optimize=True)
    t=Pic(108,108,1.5); f(t,12,12,.84); t.im.resize((160,160),Image.LANCZOS).save(O2+f"T_boost_ic_{n}.png",optimize=True)
for n in IC: card(n)
o=Image.new("RGB",(1540,1050),(110,130,150))
for i,n in enumerate(IC):
    a=Image.open(O2+f"T_boost_{n}.png"); o.paste(a,(20+660*(i%2),20+140*(i//2)),a); a=Image.open(O2+f"T_boost_ic_{n}.png"); o.paste(a,(10+168*i,760),a); a=a.resize((50,50),Image.LANCZOS); o.paste(a,(60+168*i,950),a)
o.save(O2+"_blatt.png")
