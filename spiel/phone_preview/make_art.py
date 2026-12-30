# Zeichnet alle neuen Bilder fuer das Handy-Menue und die Schilder BEST CARS und NEXT CARS nach ../phone_out.
# Aufruf: py -3.12 make_art.py [Teil des Namens]. Stil, Farben, Schrift und Symbole aus design_repo/car-map-design.
import os,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageChops
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); D=B+"/design_repo/car-map-design/"; O=B+"/phone_out/"
ONLY=sys.argv[1] if len(sys.argv)>1 else ""
INK="#0B1A3C";NAVY="#14296B";WELL="#0E1E4D";BLUE="#1F5BFF";BL="#4C83FF";GOLD="#FFC21A";GL="#FFE47A";GD="#EE8E00";WHITE="#FFFFFF";RED="#F2363F";GREEN="#2FC75B";GRL="#6BE58A";GRD="#149345";STEEL="#5A6B8F";ORANGE="#FF7A1A"
rgb=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
mix=lambda a,b,t:"#%02X%02X%02X"%tuple(round(x+(y-x)*t) for x,y in zip(rgb(a),rgb(b)))
BI=D+"fonts/Kanit-BlackItalic.ttf"
font=lambda p,s:ImageFont.truetype(p,max(4,round(s)))
def chamfer(x,y,w,h,c): return [(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),(x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c)]
class Pic:
    # Masse in Bildpunkten bei 1080p, scale = Schaerfe des fertigen Bildes, ss = Kantenglaettung
    def __init__(s,w,h,scale=1.5,ss=3):
        s.w,s.h,s.scale,s.k=w,h,scale,scale*ss; s.im=Image.new("RGBA",(round(w*s.k),round(h*s.k)),(0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def q(s,p): return [(a*s.k,b*s.k) for a,b in p]
    def edge(s,p,r,c):
        P=s.q(p); r*=s.k; s.d.line(P+[P[0],P[1]],fill=c,width=round(2*r)); [s.d.ellipse((a-r,b-r,a+r,b+r),fill=c) for a,b in P]
    def poly(s,p,fill,ol=0,line=INK):
        if ol: s.edge(p,ol,line)
        s.d.polygon(s.q(p),fill=fill)
    def rect(s,x,y,w,h,fill): s.d.rectangle([x*s.k,y*s.k,(x+w)*s.k-1,(y+h)*s.k-1],fill=fill)
    def round(s,x,y,w,h,r,fill): s.d.rounded_rectangle([x*s.k,y*s.k,(x+w)*s.k-1,(y+h)*s.k-1],r*s.k,fill=fill)
    def clip(s,mask,draw):
        # draw(p) malt auf eine Ebene, sichtbar nur in der Form mask(p)
        a,b=Pic.__new__(Pic),Pic.__new__(Pic)
        for t in(a,b): t.__dict__.update(s.__dict__); t.im=Image.new("RGBA",s.im.size,(0,0,0,0)); t.d=ImageDraw.Draw(t.im)
        mask(a); draw(b); s.im.paste(b.im,(0,0),ImageChops.multiply(a.im.getchannel("A"),b.im.getchannel("A")))
    def facet(s,x,y,w,h,f,mask,t=.1):
        s.clip(mask,lambda p:(p.poly([(x,y),(x+w*.62,y),(x+w*.34,y+h),(x,y+h)],mix(f,WHITE,t)),p.poly([(x+w,y+h*.38),(x+w,y+h),(x+w*.5,y+h)],mix(f,INK,t*1.4))))
    def board(s,x,y,w,h,fill,c=18,ol=6,rim=WHITE,lift=7,kerb=0,t=.1):
        p=chamfer(x,y,w,h,c)
        if lift: s.poly(chamfer(x,y+lift,w,h,c),INK,ol)
        s.poly(p,fill,ol); s.facet(x,y,w,h,fill,lambda a:a.poly(p,INK),t)
        if kerb:
            def k(a):
                yy=y+h-kerb; a.rect(x,yy-kerb*.35,w,kerb*.35+1,INK); a.rect(x,yy,w,kerb,WHITE); n=max(4,round(w/kerb/1.7)); q=w/n; sl=kerb*.55
                for i in range(0,n+1,2): a.poly([(x+i*q+sl,yy),(x+(i+1)*q+sl,yy),(x+(i+1)*q-sl,y+h),(x+i*q-sl,y+h)],RED)
            s.clip(lambda a:a.poly(p,INK),k)
        if rim: s.edge(chamfer(x+ol*.5,y+ol*.5,w-ol,h-ol,c*.92),ol/2,rim)
    def text(s,t,x,y,w,h,fill=WHITE,align="m",sw=.17,size=1e4):
        # passt immer in das Feld; h = Hoehe der Grossbuchstaben samt Rand, sw = Randbreite
        f=font(BI,1000); cap=-f.getbbox("H",anchor="ls")[1]/1000; bb=f.getbbox(t,anchor="ls"); wd=(bb[2]-bb[0])/1000
        z=min(size,h/(cap+sw),w/(wd+sw)); W=z*(wd+sw); X={"m":x+(w-W)/2,"l":x,"r":x+w-W}[align]+z*sw/2-bb[0]/1000*z; Y=y+h/2+z*cap/2; F=font(BI,z*s.k)
        s.d.text((X*s.k,Y*s.k),t,font=F,fill=fill,anchor="ls",stroke_width=round(z*sw/2*s.k),stroke_fill=INK); s.d.text((X*s.k,Y*s.k),t,font=F,fill=fill,anchor="ls")
    def png(s,f,x,y,w,h=None):
        i=Image.open(D+"png/"+f).convert("RGBA").resize((round(w*s.k),round((h or w)*s.k)),Image.LANCZOS); l=Image.new("RGBA",s.im.size,(0,0,0,0)); l.paste(i,(round(x*s.k),round(y*s.k))); s.im.alpha_composite(l)
    def icon(s,n,x,y,z):
        if n in ICONS: ICONS[n](s,x,y,z/100)
        else: s.png(f"icons/{n}.png",x,y,z)
    def shape(s,parts,x,y,z,ol=5):
        # Teile in einem Feld 100 x 100, gemeinsamer dunkler Rand
        T=[([(x+a*z,y+b*z) for a,b in p],f) for p,f in parts]
        for p,_ in T: s.poly(p,INK,ol*z)
        for p,f in T: s.poly(p,f)
    def save(s,n):
        t=(round(s.w*s.scale/4)*4,round(s.h*s.scale/4)*4); s.im.resize(t,Image.LANCZOS).save(O+n+".png",optimize=True)
def ring(n,r,ph=0,cx=50,cy=50):
    R=r if isinstance(r,list) else [r]; return [(cx+R[i%len(R)]*math.cos(2*math.pi*i/n-math.pi/2+ph),cy+R[i%len(R)]*math.sin(2*math.pi*i/n-math.pi/2+ph)) for i in range(n)]
CROSS=[(24,10),(50,36),(76,10),(90,24),(64,50),(90,76),(76,90),(50,64),(24,90),(10,76),(36,50),(10,24)]
def at(p,x,y,z): return [(x+a*z,y+b*z) for a,b in p]
def gear(s,x,y,z):
    p=[(50+r*math.cos(2*math.pi*i/8+da),50+r*math.sin(2*math.pi*i/8+da)) for i in range(8) for da,r in((-.24,33),(-.17,46),(.17,46),(.24,33))]
    s.shape([(p,"#C6D2EC")],x,y,z); s.poly(at(ring(12,14),x,y,z),NAVY,4*z)
def note(s,x,y,z): s.shape([([(36,16),(86,6),(86,24),(36,34)],GOLD),([(36,24),(45,24),(45,80),(36,80)],GL),([(77,14),(86,14),(86,70),(77,70)],GD),(ring(10,15,0,31,80),GL),(ring(10,15,0,72,70),GD)],x,y,z)
def film(s,x,y,z):
    s.shape([([(6,38),(94,38),(94,90),(6,90)],BL),([(5,30),(90,8),(94,22),(9,44)],WHITE)],x,y,z)
    for i in range(3): a=12+i*28; s.poly(at([(a,28.5-i*7.2),(a+12,25.4-i*7.2),(a+17,38.5-i*7.2),(a+5,41.6-i*7.2)],x,y,z),INK)
    s.poly(at([(40,49),(66,64),(40,79)],x,y,z),WHITE)
def calendar(s,x,y,z):
    s.shape([([(10,18),(90,18),(90,92),(10,92)],WHITE),([(10,18),(90,18),(90,42),(10,42)],RED),([(26,6),(35,6),(35,28),(26,28)],GOLD),([(65,6),(74,6),(74,28),(65,28)],GOLD)],x,y,z)
    for i in range(3):
        for j in range(2): s.rect(x+(20+22*i)*z,y+(50+20*j)*z,16*z,13*z,GREEN if i+j*3<4 else "#C6D2EC")
ICONS=dict(gear=gear,note=note,film=film,calendar=calendar,
 house=lambda s,x,y,z:s.shape([([(18,46),(50,18),(82,46),(82,92),(18,92)],WHITE),([(4,50),(50,8),(96,50),(84,60),(50,30),(16,60)],RED),([(42,62),(60,62),(60,92),(42,92)],GOLD)],x,y,z),
 up=lambda s,x,y,z:s.shape([([(50,4),(92,46),(70,46),(70,66),(30,66),(30,46),(8,46)],GREEN),([(30,74),(70,74),(70,92),(30,92)],GRL)],x,y,z),
 cross=lambda s,x,y,z:s.shape([(CROSS,RED)],x,y,z), star=lambda s,x,y,z:s.shape([(ring(10,[46,22]),GOLD)],x,y,z),
 car=lambda s,x,y,z:s.png("cars/car_huracoon_legendary.png",x-10*z,y+5*z,120*z,90*z))
def make(n,w,h,scale,f,ss=3):
    if ONLY in n: p=Pic(w,h,scale,ss); f(p); p.save(n)
# ------------------------------------------------------------------ Gehaeuse 1400 x 900
def frame(p):
    for x,w in((150,120),(300,120),(1120,90)): p.round(x,0,w,24,8,INK); p.round(x+6,5,w-12,20,6,"#D95A00")
    p.round(0,8,1400,892,74,INK); m=lambda a:a.round(8,16,1384,876,66,INK); p.round(8,16,1384,876,66,ORANGE)
    p.clip(m,lambda a:(a.poly([(0,0),(860,0),(500,900),(0,900)],"#FF9A3D"),a.poly([(1400,340),(1400,900),(720,900)],"#E86400")))
    p.round(32,38,1336,832,46,INK); m=lambda a:a.round(40,46,1320,816,40,INK); p.round(40,46,1320,816,40,"#173A9E"); p.facet(40,46,1320,816,"#173A9E",m,.08)
    p.clip(m,lambda a:(a.rect(40,46,1320,108,NAVY),a.rect(40,150,1320,5,INK),a.rect(40,744,1320,120,NAVY),a.rect(40,741,1320,5,INK)))
    p.round(40,390,26,140,13,INK); p.round(46,440,14,40,7,"#26407F")
    p.poly(chamfer(740,58,480,84,14),WELL,5); p.png("icons/icon_cash.png",746,62,76); p.png("icons/icon_luck.png",1040,76,48)
make("T_phone_frame",1400,900,1.1,frame,2)
# ------------------------------------------------------------------ App-Symbole, Titel, Pfeile
APPS=[("home","house",BLUE,"HOME"),("cars","car","#46B8FF","MY CARS"),("collection","icon_collection","#8B3FE8","COLLECTION"),("upgrades","up","#123BC2","UPGRADES"),("rebirth","icon_rebirth","#8B3FE8","REBIRTH"),("rewards","icon_gift","#FFB400","REWARDS"),("auto","icon_bot","#149345","AUTO PULL"),("race","icon_race",RED,"DRAG RACE"),("odds","icon_luck","#46557C","ODDS"),("settings","gear",STEEL,"SETTINGS")]
def app(ic,c):
    def f(p):
        p.round(0,0,140,140,32,INK); p.round(5,5,130,130,28,WHITE); p.round(10,10,120,120,24,c); p.facet(10,10,120,120,c,lambda a:a.round(10,10,120,120,24,INK),.14); p.icon(ic,24,24,92)
    return f
for n,ic,c,t in APPS:
    make("T_phone_app_"+n,140,140,1.543,app(ic,c)); make("T_phone_title_"+n,440,96,1.25,lambda p,t=t:p.text(t,4,14,432,68,align="l"))
make("T_phone_tab_on",110,110,1.4,lambda p:(p.round(0,0,110,110,30,INK),p.round(4,4,102,102,27,GOLD)))
def arrow(flip):
    def f(p):
        a=[(62,16),(30,41),(62,66)]; p.board(7,6,82,76,BLUE,16,6); p.poly([(96-x,y) for x,y in a] if flip else a,WHITE,5)
    return f
make("T_phone_prev",96,96,1.5,arrow(False)); make("T_phone_next",96,96,1.5,arrow(True))
make("T_phone_close",96,96,1.5,lambda p:(p.board(7,6,82,76,RED,16,6),p.shape([(CROSS,WHITE)],22,18,.52)))
# ------------------------------------------------------------------ Knoepfe mit Schrift
def button(t,ic,c,w,h):
    def f(p):
        p.board(7,6,w-14,h-20,c,18,6); x=26
        if ic: p.icon(ic,18,12,h-32); x=h-6
        p.text(t,x,6+(h-20)*.2,w-x-24,(h-20)*.6,size=60)
    return f
for n,t,ic,c,w,h in (("best","BEST CARS DRIVE","star",GRD,364,92),("merge","MERGE ALL","icon_merge",GD,274,92),("sell","SELL PARKED","icon_cash",RED,304,92),("buy","BUY",None,GRD,208,104),("rebirth","REBIRTH","icon_rebirth","#8B3FE8",420,112),("claim","CLAIM GIFT","icon_gift",GRD,420,112),("bot","VS BOT","icon_bot",BLUE,420,112),("player","VS PLAYER","icon_player",RED,420,112),("on","ON","icon_check",GRD,300,104),("off","OFF",None,STEEL,300,104),("replay","REPLAY",None,BLUE,300,104)):
    make("T_phone_btn_"+n,w,h,1.4,button(t,ic,c,w,h))
# ------------------------------------------------------------------ Tafeln
def stats(p):
    p.board(5,5,602,570,NAVY,26,5,BL,0,t=.05)
    for i,(ic,t,c) in enumerate((("icon_cash","CASH",WHITE),("icon_track","INCOME",WHITE),("icon_luck","LUCK",WHITE),("icon_collection","CARS FOUND",WHITE),("rarity_legendary","LEGENDARY IN",GOLD),("rarity_mythic","MYTHIC IN","#FF7A7A"))):
        y=18+i*91; p.poly(chamfer(18,y+5,576,81,12),WELL); p.icon(ic,28,y+13,64); p.text(t,106,y+25,226,42,c,"l",.14,38)
make("T_phone_stats",612,580,1.1,stats)
make("T_phone_row",628,104,1.0,lambda p:p.board(4,4,620,96,"#1D3376",16,4,BL,0,t=.05),4)
make("T_phone_wide",1264,140,1.0,lambda p:p.board(5,5,1254,130,"#1D3376",20,5,BL,0,t=.05),4)
make("T_phone_card",624,580,.8,lambda p:p.board(5,5,614,570,"#1D3376",28,5,BL,0,18,t=.05))
make("T_phone_bar",1120,64,1.0,lambda p:(p.round(0,0,1120,64,18,INK),p.round(4,4,1112,56,15,WHITE),p.round(9,9,1102,46,11,WELL)),4)
make("T_phone_cell",412,72,1.0,lambda p:(p.poly(chamfer(4,4,404,64,12),WELL,4)),4)
RAR=(("common","#FFFFFF"),("rare","#3FA9FF"),("epic","#A349FF"),("legendary","#FFB400"),("mythic","#FF3B3B"))
def card(n,c):
    a1,a2=("#5CB8FF","#7CC8FF") if n in("common","rare") else ("#74DBFF","#9BE8FF") if n=="mythic" else ("#FFE08A","#FFEBB0"); q=chamfer(11,11,182,194,12)
    def f(p):
        p.poly(chamfer(4,4,196,208,16),c,4); p.poly(q,a1)
        p.clip(lambda a:a.poly(q,INK),lambda a:(a.poly([(11,11),(120,11),(80,130),(11,130)],a2),a.rect(11,124,182,82,INK),a.rect(11,128,182,78,NAVY))); p.png(f"icons/rarity_{n}.png",4,4,42)
    return f
for n,c in RAR: make("T_phone_card_"+n,204,216,1.5,card(n,c))
make("T_phone_badge_golden",40,40,2,lambda p:p.shape([(ring(10,[42,21]),GOLD),([(50,8),(61,32),(50,50),(39,32)],GL)],0,0,.4,6))
make("T_phone_badge_diamond",40,40,2,lambda p:p.shape([([(50,8),(90,40),(50,92),(10,40)],"#74DBFF"),([(50,8),(64,40),(50,92),(36,40)],"#E4FBFF")],0,0,.4,6))
for n,ic in (("truck","icon_truck"),("track","icon_track"),("seats","icon_seats"),("garage","icon_garage"),("bot","icon_bot"),("player","icon_player"),("calendar","calendar"),("music","note"),("film","film"),("check","icon_check"),("cross","cross"),("star","star"),("lock","icon_lock")): make("T_phone_ic_"+n,108,108,1.5,lambda p,ic=ic:p.icon(ic,4,4,100))
# ------------------------------------------------------------------ Hinweis am Bildschirmrand: Handy hochkant
def hint(p):
    p.round(24,2,72,104,16,INK); p.round(28,6,64,96,13,ORANGE); p.clip(lambda a:a.round(28,6,64,96,13,INK),lambda a:a.poly([(28,6),(74,6),(48,102),(28,102)],"#FF9A3D"))
    p.round(34,12,52,84,8,INK); p.round(36,14,48,80,7,BLUE); p.round(50,15,20,6,3,INK)
    for i in range(6): p.round(42+20*(i%2),28+20*(i//2),16,16,4,(GOLD,WHITE,GREEN,RED,WHITE,GOLD)[i])
make("T_phone_hint",120,108,2,hint)
# ------------------------------------------------------------------ Schilder am Parkplatz, gemalt 1920 x 1080 wie die anderen, fertig 1024 x 512
def best(p):
    p.board(48,40,1824,976,GRD,128,26,WHITE,22,72)
    cx,cy,r=430,470,275; g=lambda n,R:ring(n,R,0,cx,cy)
    p.poly(g(24,r),"#26324F",26); p.poly(g(24,r*.74),WHITE); p.poly(g(24,r*.64),"#A9B7D6"); p.poly(g(10,[r*.52,r*.25]),GOLD,14); p.poly([(cx,cy-r*.52),(cx+r*.15,cy-r*.2),(cx,cy),(cx-r*.15,cy-r*.2)],GL)
    p.text("BEST CARS",780,150,1020,260); p.text("DRIVE",780,430,1020,260,GL); p.text("STEP HERE",860,730,860,140)
FIELD=(800,500,980,330)
def nextcars(p):
    p.board(48,40,1824,976,BLUE,128,26,WHITE,22,72); p.png("icons/icon_parking.png",130,170,620); p.text("NEXT CARS",790,170,1000,270); p.poly(chamfer(*FIELD,44),WELL,12)
for n,f in(("sign_best_cars",best),("sign_next_cars",nextcars)):
    if ONLY in "T_"+n: p=Pic(1920,1080,1,2); f(p); a=p.im.resize((1920,1080),Image.LANCZOS); a.save(H+f"/{n}.png",optimize=True); a.resize((1024,512),Image.LANCZOS).save(O+f"T_{n}.png",optimize=True)
L=[f for f in os.listdir(O) if f.endswith(".png")]; print(len(L),"Bilder,",round(sum(a*b*4 for a,b in(Image.open(O+f).size for f in L))/2**20,1),"MB unkomprimiert")
