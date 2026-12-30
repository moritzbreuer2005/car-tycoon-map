# Erzeugt alle Klaenge der Map aus Formeln (nur Standardbibliothek, keine fremden Aufnahmen) und prueft sie.
# Aufruf: py -3.12 make_sounds.py          alles neu erzeugen, devices.json schreiben, pruefen
#         py -3.12 make_sounds.py check    nur die fertigen WAV-Dateien pruefen
import array,json,math,os,random,sys,wave
SR=48000; HERE=os.path.dirname(os.path.abspath(__file__)); TAU=2*math.pi
N={n:i for i,n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def hz(n): return 440*2**((N[n[:-1]]+12*(int(n[-1])+1)-69)/12)

# ---------------------------------------------------------------- Bausteine
def buf(s): return [0.0]*int(s*SR)
def mix(b,at,s,g=1.0,ring=False):
    o=int(at*SR); n=len(b)
    for i,v in enumerate(s):
        j=o+i
        if ring: b[j%n]+=g*v
        elif j<n: b[j]+=g*v
def tone(f,dur,parts=((1,1,9),),a=.005,rel=.03,f1=None,glide=None,vib=0):
    """parts: (Vielfaches, Staerke, Abklingzeit). f1: Zielton, glide: Dauer dorthin."""
    n=int(dur*SR); out=[0.0]*n; glide=glide or dur; ph=[]; p=0.0
    for i in range(n):
        t=i/SR; q=f if f1 is None else f*(f1/f)**min(1,t/glide)
        if vib: q*=1+vib*math.sin(TAU*5.5*t)*min(1,t/.2)
        ph.append(p); p+=TAU*q/SR
    for m,amp,d in parts:
        if max(f,f1 or f)*m>9000: continue
        k=math.exp(-1/(d*SR)); e=amp
        for i in range(n): out[i]+=e*math.sin(ph[i]*m); e*=k
    return edge(out,a,rel)
def edge(s,a,rel):
    A=max(1,int(a*SR)); R=max(1,int(rel*SR)); n=len(s)
    for i in range(min(A,n)): s[i]*=.5-.5*math.cos(math.pi*i/A)
    for i in range(min(R,n)): s[n-1-i]*=.5-.5*math.cos(math.pi*i/R)
    return s
def noise(dur,seed=1):
    r=random.Random(seed); return [r.uniform(-1,1) for _ in range(int(dur*SR))]
def filt(s,kind,fc,q=.707):
    """Biquad. fc: Zahl oder Funktion von t."""
    out=[]; x1=x2=y1=y2=0.0; mov=callable(fc); c=None
    for i,x in enumerate(s):
        if c is None or (mov and i%48==0):
            w=TAU*(fc(i/SR) if mov else fc)/SR; al=math.sin(w)/(2*q); co=math.cos(w); a0=1+al
            b=((1-co)/2,1-co,(1-co)/2) if kind=="lp" else ((1+co)/2,-1-co,(1+co)/2) if kind=="hp" else (al,0,-al)
            c=(b[0]/a0,b[1]/a0,b[2]/a0,-2*co/a0,(1-al)/a0)
        y=c[0]*x+c[1]*x1+c[2]*x2-c[3]*y1-c[4]*y2
        x2,x1,y2,y1=x1,x,y1,y; out.append(y)
    return out
def shape(s,f): return [v*f(i/SR) for i,v in enumerate(s)]
def hit(dur,fc,d,seed=1,q=1.0,kind="bp"): return edge(shape(filt(noise(dur,seed),kind,fc,q),lambda t:math.exp(-t/d)),.002,.02)
def thud(f0,f1,dur,d): return tone(f0,dur,((1,1,d),(2,.18,d*.5)),.003,.03,f1,dur*.35)
def pluck(f,dur=.5,d=.16): return tone(f,dur,((1,1,d),(2,.22,d*.6),(4,.16,d*.22)),.003,.05)
def brass(f,dur,bright=.32,rel=.09,a=.022,d=1.4,vib=.003,f1=None,glide=None):
    ps=[(m,math.exp(-bright*(m-1))/m**.5,d/m**.5) for m in range(1,12) if f*m<5200]
    x=tone(f*.9985,dur,ps,a,rel,f1,glide,vib); y=tone(f*1.0015,dur,ps,a,rel,f1,glide,vib)
    return [.5*(p+q) for p,q in zip(x,y)]
def chord(names,dur,fn=brass,**k):
    b=buf(dur)
    for n in names: mix(b,0,fn(hz(n),dur,**k),1/len(names)**.7)
    return b
def engine(points,dur,seed=3):
    """Weicher Comic-Motor. points: (Zeit, Zuendfrequenz)."""
    n=int(dur*SR); out=[]; p=0.0; j=0; am=[1,.8,.62,.42,.3,.2,.13,.08]
    for i in range(n):
        t=i/SR
        while j<len(points)-2 and t>points[j+1][0]: j+=1
        (t0,f0),(t1,f1)=points[j],points[j+1]; u=max(0,min(1,(t-t0)/(t1-t0))); u=u*u*(3-2*u)
        f=f0+(f1-f0)*u; p+=TAU*f/SR
        out.append(sum(a*math.sin(p*(k+1)+k*k*.7) for k,a in enumerate(am))*(1+.35*math.sin(p*.5))*.35)
    air=filt(noise(dur,seed),"bp",500,.8); return edge([math.tanh(1.5*a)+.12*b for a,b in zip(out,air)],.03,.12)

# ---------------------------------------------------------------- Klaenge
def Lever():
    b=buf(.42); mix(b,0,hit(.06,1100,.012,1,1.5),1.2); mix(b,0,tone(330,.09,((1,1,.02),(2.7,.4,.012)),.002),.5)
    mix(b,.02,edge(shape(filt(noise(.16,2),"bp",lambda t:1000-3500*t,1.2),lambda t:.5),.05,.07),.35)
    mix(b,.16,thud(190,85,.24,.06),1.0); mix(b,.16,hit(.08,700,.018,4,1.2),1.1); mix(b,.16,tone(247,.18,((1,1,.04),(2.4,.4,.03)),.002),.35); return b
def Drop():
    b=buf(.75)
    for at,g in((0,1),(.21,.36)):
        mix(b,at,thud(150,58,.42,.11),1.1*g); mix(b,at,hit(.3,420,.06,5,.7,"lp"),1.4*g)
        mix(b,at,tone(196,.4,((1,.5,.11),(1.51,.4,.09),(2.27,.3,.07),(3.4,.18,.045)),.002),.5*g)
    return b
def Buy():
    b=buf(.5); mix(b,0,thud(170,90,.12,.035),.55); mix(b,0,hit(.05,900,.012,6),.5)
    mix(b,.03,pluck(hz("G4"),.4,.13),.7); mix(b,.12,pluck(hz("C5"),.38,.15),.9); return b
def Denied():
    b=buf(.36); P=((1,1,.3),(2,.35,.2),(3,.3,.15),(5,.08,.1))
    mix(b,0,tone(208,.12,P,.008,.04),.8); mix(b,.15,tone(165,.2,P,.008,.07,150),.9); return b
def Ready():
    b=buf(.85)
    for at,n,g in((0,"E5",.75),(.15,"C5",.75),(.3,"G5",.9)): mix(b,at,pluck(hz(n),.55,.17),g); mix(b,at,pluck(hz(n)/2,.5,.13),.35*g)
    return b
def GarageOpen():
    b=buf(.95); r=filt(noise(.78,7),"bp",lambda t:350+650*t,.9)
    mix(b,0,edge(shape(r,lambda t:.45+.55*max(0,math.sin(TAU*17*t))**2),.05,.08),1.1)
    mix(b,0,tone(82,.78,((1,1,9),(2,.6,9),(3,.4,9),(4,.2,9)),.06,.08,131),.33)
    mix(b,.72,thud(160,75,.22,.05),.95); mix(b,.72,hit(.1,650,.02,8),.9); return b
def RevealCommon():
    b=buf(.95); mix(b,0,engine([(0,60),(.16,135),(.42,75)],.42),.55)
    for at,n in((.2,"C4"),(.2,"G4"),(.32,"E5")): mix(b,at,pluck(hz(n),.6,.2),.62)
    return b
def RevealRare():
    b=buf(1.5); mix(b,0,engine([(0,60),(.2,165),(.3,110),(.55,190),(.9,85)],.9),.55); mix(b,.42,thud(150,55,.35,.1),.6)
    mix(b,.22,chord(("F3","A3","C4"),.22,rel=.06),.6); mix(b,.44,chord(("C4","E4","G4","C5"),1.0,rel=.4,d=.8),.85)
    mix(b,.62,pluck(hz("G5"),.8,.26),.34); mix(b,.8,pluck(hz("E5"),.7,.26),.3); return b
def RevealMythic():
    b=buf(2.5); mix(b,0,engine([(0,55),(.28,170),(.38,115),(.72,235),(.95,150),(1.5,75)],1.5),.5)
    mix(b,.15,edge(shape(filt(noise(.62,9),"bp",lambda t:300+2200*t*t,.8),lambda t:t*1.4),.1,.04),.55)
    mix(b,.18,chord(("F3","C4","F4"),.27,rel=.07),.5); mix(b,.46,chord(("G3","D4","G4"),.29,rel=.07),.6)
    mix(b,.76,thud(140,46,.6,.17),.95); mix(b,.76,chord(("C3","G3","C4","E4","G4","C5"),1.7,rel=.9,d=.95),1.0)
    for at,n in((1.0,"G5"),(1.24,"E5"),(1.48,"C6")): mix(b,at,pluck(hz(n),.95,.3),.24)
    return b
def Cash():
    b=buf(.36); mix(b,0,tone(330,.07,((1,1,.03),),.003,.02,620),.6); mix(b,.02,pluck(hz("D5"),.28,.07),.65); mix(b,.085,pluck(hz("A5"),.27,.085),.6); return b
def Upgrade():
    b=buf(1.0); r=tone(118,.24,[(m,1/m,9) for m in range(1,9)],.01,.03,150); mix(b,0,shape(r,lambda t:.35+.65*(math.sin(TAU*26*t)>0 and math.sin(TAU*26*t))),.45)
    mix(b,.25,thud(180,90,.14,.04),.6); mix(b,.27,hit(.05,1000,.012,10),.4)
    for at,n,g in((.28,"C4",.6),(.28,"G4",.6),(.4,"E5",.6),(.4,"C5",.5)): mix(b,at,pluck(hz(n),.58,.19),g)
    return b
def Merge():
    b=buf(1.15); P=((1,1,9),(2,.3,9),(3,.12,9)); mix(b,0,tone(196,.4,P,.08,.05,hz("G4")),.4); mix(b,0,tone(784,.4,P,.08,.05,hz("G4")),.28)
    mix(b,.05,edge(shape(filt(noise(.36,11),"bp",lambda t:400+3000*t,.9),lambda t:t*2.2),.06,.03),.4)
    mix(b,.4,thud(170,65,.3,.08),.8); mix(b,.4,chord(("C4","G4","E5"),.72,rel=.35,d=.45),.75); mix(b,.42,pluck(hz("G5"),.6,.18),.28); return b
def Rebirth():
    b=buf(2.9); mix(b,0,edge(shape(filt(noise(.95,12),"bp",lambda t:250+2000*t*t,.8),lambda t:t),.2,.04),.65)
    mix(b,0,tone(131,.95,((1,1,9),(2,.5,9),(3,.25,9)),.35,.05,262),.35); mix(b,.93,thud(150,42,.7,.2),1.0)
    mix(b,.93,chord(("C3","G3","E4","G4","C5"),.75,rel=.12,d=1.2),.85); mix(b,1.55,chord(("F3","C4","F4","A4"),.32,rel=.1),.7)
    mix(b,1.85,thud(130,46,.5,.14),.6); mix(b,1.85,chord(("C3","G3","C4","E4","G4"),1.02,rel=.6,d=.8),.9)
    for at,n in((1.05,"E5"),(1.29,"G5"),(1.9,"C6")): mix(b,at,pluck(hz(n),.9,.28),.24)
    return b
def Gift():
    b=buf(.95); mix(b,0,tone(260,.08,((1,1,.035),),.003,.02,560),.7); mix(b,0,hit(.12,1500,.03,13,.8),.5)
    for at,n in((.08,"G4"),(.2,"D5"),(.38,"C5"),(.38,"E5")): mix(b,at,pluck(hz(n),.56,.17),.62)
    return b
def ConvoyHorn():
    b=buf(1.25)
    for at,d in((0,.2),(.3,.85)): mix(b,at,chord(("C4","E4","A4"),d,bright=.2,rel=.1,a=.03,d=9,vib=0),1.0); mix(b,at,brass(hz("C3"),d,.3,.1,.03,9,0),.4)
    return b
def ConvoyDone():
    b=buf(1.95)
    for at,c,d in((0,("F3","A3","F4"),.16),(.2,("F3","A3","F4"),.16),(.4,("G3","B3","G4"),.3)): mix(b,at,chord(c,d,rel=.05),.75)
    mix(b,.74,thud(150,50,.5,.14),.85); mix(b,.74,chord(("C3","G3","C4","E4","C5"),1.18,rel=.6,d=.9),.95); mix(b,.95,pluck(hz("G5"),.8,.24),.3); return b
BP=((1,1,9),(2,.22,9),(3,.1,9))
def RaceBeep():
    b=buf(.26); mix(b,0,tone(440,.24,BP,.008,.08)); return b
def RaceGo():
    b=buf(.75); mix(b,0,tone(880,.6,((1,1,.6),(2,.12,.3)),.008,.25),.75); mix(b,0,tone(440,.6,BP,.008,.25),.5); mix(b,0,engine([(0,80),(.3,190),(.7,150)],.7),.3); return b
def ShiftPerfect():
    b=buf(.55); mix(b,0,hit(.04,1000,.01,14),.7); mix(b,0,thud(180,95,.12,.035),.7)
    mix(b,.03,edge(shape(filt(noise(.35,15),"bp",lambda t:2400-3500*t,.9),lambda t:math.exp(-t/.11)),.02,.08),.45)
    mix(b,.03,pluck(hz("C5"),.4,.13),.6); mix(b,.1,pluck(hz("G5"),.42,.14),.6); return b
def ShiftBad():
    b=buf(.48); g=filt(noise(.3,16),"bp",620,1.6); mix(b,0,edge(shape(g,lambda t:abs(math.sin(TAU*21*t))**1.5),.01,.06),1.2)
    mix(b,0,tone(175,.42,((1,1,.25),(2,.5,.2),(3,.3,.15)),.01,.1,104),.6); mix(b,.26,thud(140,70,.18,.05),.6); return b
def RaceWon():
    b=buf(2.1)
    for at,n,c,d in((0,"G4",("C3","E4"),.15),(.18,"A4",("F3","C4"),.15),(.36,"C5",("F3","F4"),.26),(.66,"B4",("G3","D4"),.15)): mix(b,at,brass(hz(n),d,rel=.05),.7); mix(b,at,chord(c,d,rel=.05),.45)
    mix(b,.86,thud(150,50,.5,.14),.8); mix(b,.86,brass(hz("E5"),1.2,rel=.6,d=.9),.62); mix(b,.86,chord(("C3","G3","C4","G4"),1.2,rel=.6,d=.9),.8); return b
def RaceLost():
    b=buf(1.45)
    for at,n,d in((0,"A4",.2),(.25,"G4",.2),(.5,"E4",.24)): mix(b,at,brass(hz(n),d,.55,.07),.7); mix(b,at,brass(hz(n)/2,d,.5,.07),.35)
    mix(b,.82,brass(hz("D4"),.6,.55,.3,f1=hz("C4"),glide=.16,d=.6),.75); mix(b,.82,brass(hz("F3"),.6,.5,.3,d=.6),.4); return b
def Music():
    # 4 Takte zu 3 s (80 Schlaege, Sechzehntel). Alles wird im Kreis gemischt, deshalb gibt es keine Naht.
    b=buf(12); S=3/16; rnd=random.Random(5); put=lambda at,s,g: mix(b,at%12,s,g,True)
    kick=thud(120,48,.3,.08); rim=tone(410,.08,((1,1,.018),(2.6,.4,.01)),.002,.02); shk=[hit(.07,4200,.016,20+i,.8) for i in range(4)]
    bars=[("C2",("E4","G4","B4")),("A2",("E4","G4","C5")),("F2",("E4","A4","C5")),("G2",("D4","A4","B4"))]
    lead=[(0,"G4"),(3,"E5"),(6,"D5"),(10,"C5"),(18,"C5"),(22,"E5"),(27,"D5"),(32,"C5"),(35,"A4"),(38,"C5"),(42,"E5"),(50,"D5"),(53,"B4"),(56,"G4"),(60,"A4")]
    for bar,(root,ch) in enumerate(bars):
        t0=bar*3; f=hz(root)
        for st,m,l in((0,1,.42),(3,1,.2),(6,1.5,.3),(8,2,.3),(11,1,.2),(14,1.5,.25)): put(t0+st*S,tone(f*m,l,((1,1,.35),(2,.45,.2),(3,.16,.12)),.008,.07),.42)
        for st in(2,5,10,13): put(t0+st*S,chord(ch,.34,pluck,d=.09),.26)
        mix(b,t0,chord(ch,3.5,tone,parts=((1,1,9),(2,.12,9)),a=.5,rel=.5),.09,True)
        for st in(0,7,8) if bar%2 else (0,8,10): put(t0+st*S,kick,.5)
        for st in(4,12): put(t0+st*S,rim,.2); put(t0+st*S,hit(.12,1300,.035,30,.7),.22)
        for st in range(16): put(t0+st*S+(.018 if st%2 else 0),shk[rnd.randrange(4)],(.13 if st%4==2 else .07)*rnd.uniform(.8,1.1))
    for st,n in lead: put(st*S,pluck(hz(n),.7,.2),.2)
    return b

# Feld: (Wunschlautstaerke gegen den Durchschnitt in dB, wo der Manager ihn abspielt)
SOUNDS=dict(Lever=(-3,"Pull, sobald der Zug zaehlt"),Drop=(-1,"SendBox, nach Box.MoveTo (Container steht in der Garage)"),Buy=(-1,"Buy, Kauf gelungen"),
 Denied=(-3,"jede rote Meldung: zu wenig Geld, gesperrt, Haende voll"),Ready=(-2,"CheckBays, Zustand wird Ready"),GarageOpen=(-2,"OpenBay, Garage geht auf"),
 RevealCommon=(-1,"RevealFor, Seltenheit 0"),RevealRare=(0,"RevealFor, Seltenheit 1 bis 3"),RevealMythic=(1,"RevealFor, Seltenheit 4"),
 Cash=(-4,"CheckPosition, Geld eingesammelt"),Upgrade=(-1,"BuyGarage, UpgradeTruck, UpgradeTrack, UpgradeSeats, BuyLuck gelungen"),Merge=(0,"MergeAll, mindestens ein Auto verschmolzen"),
 Rebirth=(1,"DoRebirth gelungen"),Gift=(-1,"Welcome (Tagesbelohnung) und TakeGift"),ConvoyHorn=(0,"RunConvoy Anfang, fuer alle"),ConvoyDone=(0,"RunConvoy geschafft, fuer jeden Helfer"),
 RaceBeep=(-2,"RunRace, bei 3, 2 und 1"),RaceGo=(0,"RunRace, bei GO"),ShiftPerfect=(-2,"ShiftLoop, PERFECT!"),ShiftBad=(-3,"ShiftLoop, EARLY oder LATE"),
 RaceWon=(0,"RunRace, YOU WIN"),RaceLost=(-1,"RunRace, SO CLOSE"),Music=(-14,"MusicOnFor nach dem Beitritt, MusicOffFor zum Abschalten"))

# ---------------------------------------------------------------- Messen
def kweight(s):
    for b0,b1,b2,a1,a2 in((1.53512485958697,-2.69169618940638,1.19839281085285,-1.69065929318241,.73248077421585),(1,-2,1,-1.99004745483398,.99007225036621)):
        o=[]; x1=x2=y1=y2=0.0
        for x in s: y=b0*x+b1*x1+b2*x2-a1*y1-a2*y2; x2,x1,y2,y1=x1,x,y1,y; o.append(y)
        s=o
    return s
db=lambda v:20*math.log10(max(v,1e-9)); rms=lambda s:math.sqrt(sum(v*v for v in s)/len(s))
def loud(s):
    """Lautester Abschnitt von 200 ms, nach dem Ohr gewichtet (BS.1770-Filter)."""
    w=int(.2*SR); q=[v*v for v in kweight(s+[0.0]*w)]; c=[0.0]
    for v in q: c.append(c[-1]+v)
    return 10*math.log10(max((c[i+w]-c[i])/w for i in range(0,len(q)-w+1,480))+1e-12)
TARGET=-9.0
def master(s,ring=False):
    f=lambda x:filt(filt(x,"hp",35),"lp",6500)
    s=f(s+s)[len(s):] if ring else f(s); k=max(map(abs,s)); s=[v/k for v in s]
    peak=10**((-12 if ring else -3)/20)
    def go(d):
        o=[math.tanh(d*v) for v in s] if d else s[:]
        o=filt(o+o,"lp",6500)[len(o):] if ring else filt(o,"lp",6500)
        m=sum(o)/len(o); o=[v-m for v in o]; o=o if ring else edge(o,.002,.025); p=max(map(abs,o)); return [v*peak/p for v in o]
    o=go(0)
    if not ring:
        for d in(.8,1.2,1.7,2.3): # Leise Klaenge sanft verdichten, bis sie zum Rest passen
            if loud(o)>=TARGET-.5: break
            o=go(d)
    return o
def read(n):
    with wave.open(f"{HERE}/S_{n}.wav","rb") as w: h=(w.getnchannels(),w.getsampwidth(),w.getframerate()); a=array.array("h",w.readframes(w.getnframes()))
    return h,[v/32768 for v in a]
def check():
    bad=0; print(f"{'Klang':14}{'Laenge':>7}{'Spitze':>8}{'RMS':>7}{'Lautst.':>8}{'Gleichst.':>10}{'Anfang':>8}{'Ende':>8}{'>5kHz':>7}  Urteil")
    for n in SOUNDS:
        h,s=read(n); L=len(s)/SR; p=db(max(map(abs,s))); dc=sum(s)/len(s); hi=db(rms(filt(filt(s,"hp",5000),"hp",5000)))-db(rms(s)); e=[]; mus=n=="Music"
        if h!=(1,2,SR): e.append(f"Format {h}")
        if not(-13<p<-11 if mus else -3.6<p<-2.4): e.append("Spitze")
        if abs(dc)>.002: e.append("Gleichstrom")
        if hi>-18: e.append("zu hell")
        if mus:
            st=sorted(abs(s[i+1]-s[i]) for i in range(len(s)-1)); seam=abs(s[0]-s[-1]); curve=abs((s[1]-s[0])-(s[0]-s[-1])); cm=sorted(abs(s[i+1]-2*s[i]+s[i-1]) for i in range(1,len(s)-1))
            print(f"   Naht: Sprung {seam:.5f} (99 % aller Schritte unter {st[int(.99*len(st))]:.5f}), Knick {curve:.5f} (99 % unter {cm[int(.99*len(cm))]:.5f}), Pegel letzte/erste 50 ms {db(rms(s[-2400:])):.1f}/{db(rms(s[:2400])):.1f} dB")
            if len(s)!=12*SR: e.append("Laenge")
            if seam>st[int(.99*len(st))] or curve>cm[int(.99*len(cm))]: e.append("Naht")
        elif max(map(abs,s[:5]+s[-5:]))>.003: e.append("Klick")
        bad+=bool(e); print(f"{n:14}{L:7.2f}{p:8.1f}{db(rms(s)):7.1f}{loud(s):8.1f}{dc:10.5f}{s[0]:8.4f}{s[-1]:8.4f}{hi:7.1f}  {', '.join(e) or 'ok'}")
    print("Fehler:",bad); return bad
def make():
    out=[]
    for n,(want,when) in SOUNDS.items():
        s=master(globals()[n](),n=="Music"); a=array.array("h",(round(v*32767) for v in s))
        with wave.open(f"{HERE}/S_{n}.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
        mus=n=="Music"; vol=round(max(.2,min(1,10**((TARGET-1.5+want-loud(s))/20))),2)
        o={"Volume":vol,"Can Be Heard By":"Instigator Only","Restart Audio When Activated":not mus,"Play On Hit":False,"Enable Spatialization":False,"Enable Volume Attenuation":False,"Visible In Game":False}
        if mus: o|={"FadeInDuration":1.5,"FadeOutDuration":1.0}
        out.append(dict(field=n,wav=f"S_{n}.wav",asset=f"S_{n}",label=f"Snd_{n}",seconds=round(len(s)/SR,2),looping=mus,options=o,when=when))
    info=dict(note="Ein Audio Player je Klang. Optionsnamen wie in ListClassicDeviceOptions (29.12.2026, 44.10). 'Audio' nur per Python: actor.set_editor_property('Audio', wave). looping gehoert an die importierte SoundWave (Eigenschaft looping), das Geraet hat keine Schleifen-Option. Volume gleicht die Lautstaerken an.",
        verse_class="car_sounds",device="/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer",sounds=out)
    json.dump(info,open(HERE+"/devices.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
if __name__=="__main__":
    if sys.argv[1:]!=["check"]: make()
    sys.exit(check())
