# Fuehrt verse/car_phone.verse selbst aus (kleiner Nachbau der benutzten Verse-Teile) und zeichnet jede Seite mit Beispieldaten.
# Aufruf: py -3.12 preview.py  -> <seite>_16x9.png und _4x3.png, dazu Pruefung: Ueberlappung, zu breiter oder zu kleiner Text, Knopfgroesse, Klicks.
# Schrift geschaetzt wie in ui_preview/preview.py: Arial Bold, 1.333 Bildpunkte je Groessenpunkt, 5 Prozent Sicherheit.
import re,os,sys,glob,functools
from fractions import Fraction
from PIL import Image,ImageDraw,ImageFont,ImageChops
sys.setrecursionlimit(9000)
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); P=B+"/design_repo/car-map-design/png/"
rd=lambda n:open(B+"/verse/"+n,encoding="utf-8").read()
FILES={"T_"+os.path.basename(f)[:-4].replace("-","_"):f for f in glob.glob(P+"**/*.png",recursive=True) if "examples" not in f}
FILES.update({os.path.basename(f)[:-4]:f for f in glob.glob(B+"/phone_out/*.png")})
class Fail(Exception): pass
# ================================================================== Lesen
TOK=re.compile(r'\s*(?:(\d+\.\d+|\d+)(?!\.\d)|("(?:[^"\\]|\\.)*")|(\'.\')|([A-Za-z_]\w*)|(:=|\.\.|->|=>|<>|<=|>=|\+=|-=|[-+*/=<>()\[\]{},.:?]))')
def lex(src):
    src=re.sub(r"<(override|transacts|decides|unique|abstract|localizes|suspends)>","",src); out=[]; ind=[0]
    for no,l in enumerate(src.split("\n"),1):
        if not l.strip() or l.strip()[0]=="#" or l.startswith("using"): continue
        n=len(l)-len(l.lstrip())
        if n>ind[-1]: ind.append(n); out.append(("IN",None,no))
        while n<ind[-1]: ind.pop(); out.append(("OUT",None,no))
        i=0; l=l.rstrip()
        while i<len(l):
            m=TOK.match(l,i)
            if not m: raise SyntaxError(f"{no}: {l[i:]}")
            k=m.lastindex; v=m.group(k); i=m.end(); out.append((("num","str","chr","id","op")[k-1],v,no))
        out.append(("NL",None,no))
    return out+[("OUT",None,no)]*(len(ind)-1)+[("END",None,no)]
class Parser:
    def __init__(s,t): s.t=t; s.i=0
    def pk(s,o=0): return s.t[s.i+o]
    def isv(s,v,o=0): return s.t[s.i+o][0] in("op","id") and s.t[s.i+o][1]==v
    def nx(s): s.i+=1; return s.t[s.i-1]
    def ok(s,v):
        if s.isv(v): s.i+=1; return True
        return False
    def ex(s,v):
        if not s.ok(v): raise SyntaxError(f"Zeile {s.pk()[2]}: {v} erwartet, {s.pk()[1]!r}")
    def nl(s):
        while s.pk()[0]=="NL": s.i+=1
    def typ(s,stop):
        d=0
        while not(d==0 and (s.pk()[0]=="NL" or s.pk()[1] in stop)):
            v=s.nx()[1]; d+=v in("(","[","{"); d-=v in(")","]","}")
    def block(s,item):
        s.nl(); r=[]
        if s.pk()[0]!="IN": raise SyntaxError(f"Zeile {s.pk()[2]}: Block")
        s.i+=1
        while s.pk()[0]!="OUT":
            r.append(item()); s.nl()
        s.i+=1; return r
    def body(s):
        if s.pk()[0]=="NL": return ("do",s.block(s.stmt))
        return s.stmt()
    def module(s):
        D={}
        while s.pk()[0]!="END":
            s.nl(); 
            if s.pk()[0]=="END": break
            k,v=s.member(); D[k]=v
        return D
    def member(s):
        s.ok("var"); n=s.nx()[1]
        if s.ok(":="):
            k=s.nx()[1]
            if k=="enum": s.ex("{"); a=[]; [a.append(s.nx()[1]) or s.ok(",") for _ in iter(lambda:s.isv("}"),True)]; s.ex("}"); return n,("enum",a)
            base=None
            if s.ok("("): base=s.nx()[1]; s.ex(")")
            s.ex(":"); return n,("class",n,base,dict(s.block(s.member)))
        if s.ok("("):
            a=[]
            while not s.ok(")"): a.append(s.nx()[1]); s.ex(":"); s.typ((",",")")); s.ok(",")
            s.ex(":"); s.typ(("=",))
            return n,("func",a,s.body() if s.ok("=") else None,n)
        s.ex(":"); s.typ(("=",)); return n,("field",s.expr() if s.ok("=") else None)
    def stmt(s):
        if s.ok("var"): n=s.nx()[1]; s.ex(":"); s.typ(("=",)); s.ex("="); return ("let",n,s.expr())
        if s.isv("set"): return s.setx()
        if s.pk()[0]=="id" and s.isv(":=",1): n=s.nx()[1]; s.i+=1; return ("let",n,s.expr())
        return s.expr()
    def setx(s):
        s.ex("set"); t=s.post(); o=s.nx()[1]; return ("set",t,o,s.expr())
    def conds(s):
        s.ex("("); r=[]
        while not s.ok(")"):
            if s.isv("->",1): i=s.nx()[1]; s.i+=1; v=s.nx()[1]; s.ex(":"); r.append(("each",i,v,s.expr()))
            elif s.isv("set"): r.append(s.setx())
            elif s.pk()[0]=="id" and s.isv(":=",1): n=s.nx()[1]; s.i+=1; r.append(("let",n,s.expr()))
            elif s.pk()[0]=="id" and s.isv(":",1): n=s.nx()[1]; s.i+=1; r.append(("each",None,n,s.expr()))
            else: r.append(s.expr())
            s.ok(",")
        return r
    def expr(s):
        if s.isv("if"): return s.ifx()
        if s.ok("for"): c=s.conds(); s.ex(":"); return ("for",c,s.body())
        if s.ok("case"):
            s.ex("("); v=s.expr(); s.ex(")"); s.ex(":"); return ("case",v,s.block(lambda:((None if s.pk()[1]=="_" else s.pk()) and s.arm()) or s.arm()))
        l=s.cmp0()
        while s.ok("or"): l=("or",l,s.cmp0())
        return l
    def arm(s): k=s.nx()[1]; s.ex("=>"); return (None if k=="_" else int(k),s.expr())
    def ifx(s):
        s.ex("if"); c=s.conds()
        if s.ok("then"): a=s.expr(); return ("if",c,a,s.expr() if s.ok("else") else None)
        if s.isv("{"): s.i+=1; s.ex("}"); return ("if",c,("do",[]),None)
        s.ex(":"); a=s.body(); j=s.i; s.nl()
        if s.ok("else"):
            if s.isv("if"): return ("if",c,a,s.ifx())
            s.ex(":"); return ("if",c,a,s.body())
        s.i=j; return ("if",c,a,None)
    def cmp0(s):
        if s.ok("not"): return ("not",s.cmp0())
        l=s.rng()
        if s.pk()[1] in("=","<>","<",">","<=",">=") and s.pk()[0]=="op": o=s.nx()[1]; return ("cmp",o,l,s.rng())
        return l
    def rng(s):
        l=s.add(); return ("rng",l,s.add()) if s.ok("..") else l
    def add(s):
        l=s.mul()
        while s.pk()[0]=="op" and s.pk()[1] in("+","-"): o=s.nx()[1]; l=("bin",o,l,s.mul())
        return l
    def mul(s):
        l=s.un()
        while s.pk()[0]=="op" and s.pk()[1] in("*","/"): o=s.nx()[1]; l=("bin",o,l,s.un())
        return l
    def un(s): return ("bin","-",("k",0),s.un()) if s.ok("-") else s.post()
    def args(s,end):
        r=[]
        while not s.ok(end):
            if s.pk()[0]=="id" and s.isv(":=",1): n=s.nx()[1]; s.i+=1; r.append((n,s.expr()))
            else:
                e=s.expr(); r.append((("map",e),s.expr()) if s.ok("=>") else (None,e))
            s.ok(",")
        return r
    def field(s): n=s.nx()[1]; s.ex(":="); return (n,s.expr())
    def post(s):
        k,v,no=s.nx()
        if k=="num": e=("k",float(v) if "." in v else int(v))
        elif k=="str": e=("str",v[1:-1])
        elif k=="chr": e=("k",v[1])
        elif v=="(": e=s.expr(); s.ex(")")
        elif k=="id":
            e=("id",v,no)
            if s.isv("{"): s.i+=1; e=("new",v,s.args("}"))
            elif s.isv(":") and s.pk(1)[0]=="NL": s.i+=1; e=("new",v,[(None,x) for x in s.block(s.expr)] if v=="array" else s.block(s.field))
        else: raise SyntaxError(f"Zeile {no}: {v!r}")
        while 1:
            if s.ok("."): e=("dot",e,s.nx()[1])
            elif s.isv("("): s.i+=1; e=("call",e,[a for _,a in s.args(")")])
            elif s.isv("["): s.i+=1; e=("idx",e,[a for _,a in s.args("]")])
            elif s.ok("?"): e=("q",e)
            elif s.isv("{") and e[0]=="call": s.i+=1; s.ex("}"); e=("new",e[1][1],[])
            else: return e
# ================================================================== Ausfuehren
class Obj:
    def __init__(s,c): s.c=c; s.f={}
class Meth:
    def __init__(s,o,f): s.o,s.fn=o,f
class Ev:
    def __init__(s): s.h=[]
    def Subscribe(s,m): s.h.append(m)
    def Signal(s,*a): [call(m,a) for m in s.h]
WRITES=[0]
class W:
    # Epics Widgets, nur was gebraucht wird
    def __init__(s,kind,**f): s.kind=kind; s.vis="Visible"; s.__dict__.update(f); s.click,s.hi,s.lo=Ev(),Ev(),Ev()
    def OnClick(s): return s.click
    def HighlightEvent(s): return s.hi
    def UnhighlightEvent(s): return s.lo
    def SetText(s,t): s.text=t; WRITES[0]+=1
    def SetTextColor(s,c): s.tone=c
    def SetImage(s,i): s.img=i; WRITES[0]+=1
    def SetTint(s,c): s.tint=c; WRITES[0]+=1
    def SetColor(s,c): s.tone=c
    def SetOpacity(s,o): s.op=o
    def SetDesiredSize(s,v): s.w,s.h=v["X"],v["Y"]
    def AddWidget(s,q): s.Slots=s.Slots+[q]
def slot(w,ax,ay,x,y,ww,hh,px=0,py=0,fit=False): return dict(w=w,ax=ax,ay=ay,x=x,y=y,W=ww,H=hh,px=px,py=py,fit=fit)
def layer(w,e): return dict(Widget=w,HorizontalAlignment="Fill",VerticalAlignment="Fill",Padding=dict(Left=e,Top=e,Right=e,Bottom=e))
class Ui:
    def __init__(s): s.root=None; s.focus=None
    def AddWidget(s,w,o=None): s.root=w; s.slot=o
    def RemoveWidget(s,w): s.root=None
    def SetFocus(s,w): s.focus=w
SCREEN=Ui()
class Names:
    def __init__(s,n=""): s.n=n
def div(a,b):
    if b==0: raise Fail
    return a//b
def show(w,on): w.vis="Visible" if on else "Collapsed"; WRITES[0]+=1
arr=lambda n:re.findall(r"T_\w+",re.search(n+r"\(\)<transacts>:\[\]texture = array:\n((?:    CarArt.*\n)+)",rd("car_hud.verse")).group(1))
tab=lambda n:re.findall(r'"([^"]*)"',re.search(r"^"+n+r":\[\]string = array\{(.*)\}",rd("car_tables.verse"),re.M).group(1))
NAT=dict(UiPicture=lambda i,w,h:W("tex",img=i,w=w,h=h,tint="FFFFFF"),UiLabel=lambda t,z,c:W("text",text=t,size=z,tone=c),UiFill=lambda c,o:W("col",tone=c,op=o,w=0,h=0),
 UiPinned=lambda w,ax,ay,x,y,a,b:slot(w,ax,ay,x,y,a,b),UiArea=lambda w,x,y,a,b:slot(w,0,0,x,y,a,b),UiFree=lambda w,ax,ay,x,y,px,py:slot(w,ax,ay,x,y,0,0,px,py,True),UiText=lambda w,x,y,p:slot(w,0,0,x,y,0,0,p,.5,True),
 UiLayer=layer,UiShow=show,UiCarArt=lambda:arr("UiCarArt"),UiTileArt=lambda:arr("UiTileArt"),CarText=lambda t:t,MakeColorFromHex=lambda h:h,Max=max,Min=min,Ceil=lambda a:-((-a)//1),Mod=lambda a,b:a-b*div(a,b),Quotient=div,GetPlayerUI=lambda p:SCREEN,
 CarNames=tab("CarNames"),RarityNames=tab("RarityNames"),RarityHex=tab("RarityHex"),true=True,false=False,CarArt=Names(),NextTab="NextTab",PreviousTab="PreviousTab",NextPage="NextPage",PreviousPage="PreviousPage",Back="Back",ui_input_mode=Names(),horizontal_alignment=Names(),vertical_alignment=Names())
MOD=Parser(lex(rd("car_phone.verse"))).module(); CON={}
def glob_(n,no=0):
    if n in MOD:
        d=MOD[n]
        if d[0]=="field":
            if n not in CON: CON[n]=ev(d[1],{},None)
            return CON[n]
        return d
    if n in NAT: return NAT[n]
    raise NameError(f"Zeile {no}: {n}")
def chain(c):
    while c: yield c; c=MOD.get(c[2]) if c[2] else None
def member(o,n):
    if n in o.f: return o.f[n]
    for c in chain(o.c):
        m=c[3].get(n)
        if m and m[0]=="func" and m[2]: return Meth(o,m)
    raise KeyError(n)
def look(n,E,me,no=0):
    if n in E: return E[n]
    if n=="Self": return me
    if me:
        try: return member(me,n)
        except KeyError: pass
    return glob_(n,no)
def call(f,a):
    if isinstance(f,Meth): return ev(f.fn[2],dict(zip(f.fn[1],a)),f.o)
    if isinstance(f,tuple): return ev(f[2],dict(zip(f[1],a)),None)
    return f(*a)
def text(v): return str(int(v)) if isinstance(v,Fraction) else str(v)
def new(n,a,E,me):
    if n=="array": return [ev(e,E,me) for _,e in a]
    if n=="map": return {ev(k[1],E,me):ev(e,E,me) for k,e in a}
    if n=="option": return ev(a[0][1],E,me)
    if n=="event": return Ev()
    v={k:ev(e,E,me) for k,e in a}
    if n in MOD and MOD[n][0]=="class":
        o=Obj(MOD[n])
        for c in chain(o.c):
            for k,d in c[3].items():
                if d[0]=="field" and k not in v and k not in o.f:
                    if d[1] is None: raise TypeError(f"{n}.{k} fehlt")
                    o.f[k]=ev(d[1],{},None)
        o.f.update(v); return o
    if n in("canvas","overlay"): return W(n,Slots=v.get("Slots",[]))
    if n=="button": return W("button",Slot=v["Slot"],TriggeringInputAction=None)
    return v
def walk(cs,E,me,fn,i=0):
    # for-Schleife: jede Kombination, bei der alle Bedingungen gelingen
    if i==len(cs): return fn(E)
    c=cs[i]
    it=None
    if c[0]=="each": s=ev(c[3],E,me); it=[({c[2]:v,**({c[1]:k} if c[1] else {})}) for k,v in(s.items() if isinstance(s,dict) else enumerate(s))]
    elif c[0]=="let" and c[2][0]=="rng": it=[{c[1]:v} for v in range(ev(c[2][1],E,me),ev(c[2][2],E,me)+1)]
    if it is not None:
        for d in it: E2=Env(E); E2.d.update(d); walk(cs,E2,me,fn,i+1)
    else:
        try: ev(c,E,me)
        except Fail: return
        walk(cs,E,me,fn,i+1)
class Env:
    # Gueltigkeitsbereich: neue Namen lokal, set aendert den aeusseren
    def __init__(s,up): s.up=up; s.d={}
    def __contains__(s,k): return k in s.d or k in s.up
    def __getitem__(s,k): return s.d[k] if k in s.d else s.up[k]
    def __setitem__(s,k,v): s.d[k]=v
    def put(s,k,v):
        if k in s.d: s.d[k]=v
        elif isinstance(s.up,Env): s.up.put(k,v)
        else: s.up[k]=v
def ev(e,E,me):
    k=e[0]
    if k=="k": return e[1]
    if k=="str":
        def rep(m): return text(ev(Parser(lex(m.group(1))).expr(),E,me))
        return re.sub(r"\{([^}]*)\}",rep,e[1]).replace("\\n","\n")
    if k=="id": return look(e[1],E,me,e[2])
    if k=="new": return new(e[1],e[2],E,me)
    if k=="do":
        E=Env(E); r=None
        for x in e[1]: r=ev(x,E,me)
        return r
    if k=="let":
        if e[1] in E and False: pass
        v=ev(e[2],E,me); E[e[1]]=v; return v
    if k=="set":
        t,v=e[1],ev(e[3],E,me); old=lambda:ev(t,E,me)
        if e[2]=="+=": v=old()+v
        elif e[2]=="-=": v=old()-v
        if t[0]=="id":
            if t[1] in E: E.put(t[1],v) if isinstance(E,Env) else E.__setitem__(t[1],v)
            else: me.f[t[1]]=v
        elif t[0]=="dot": o=ev(t[1],E,me); (o.f.__setitem__(t[2],v) if isinstance(o,Obj) else setattr(o,t[2],v))
        else: ev(t[1],E,me)[ev(t[2][0],E,me)]=v
        return v
    if k=="dot":
        if e[1][0]=="id" and e[1][1] in MOD and MOD[e[1][1]][0]=="enum" and e[1][1] not in E: return e[1][1]+"."+e[2]
        o=ev(e[1],E,me)
        if isinstance(o,Obj): return member(o,e[2])
        if isinstance(o,Names): return e[2] if e[2]!="Textures" else o
        if e[2]=="Length": return len(o)
        if e[2]=="Find":
            def find(c):
                if c not in o: raise Fail
                return o.index(c)
            return find
        if e[2]=="Slice": return lambda a,b=None:o[a:b]
        return o[e[2]] if isinstance(o,dict) else getattr(o,e[2])
    if k=="call": return call(ev(e[1],E,me),[ev(a,E,me) for a in e[2]])
    if k=="idx":
        o=ev(e[1],E,me); a=[ev(x,E,me) for x in e[2]]
        if isinstance(o,list):
            if not 0<=a[0]<len(o): raise Fail
            return o[a[0]]
        if isinstance(o,dict):
            if a[0] not in o: raise Fail
            return o[a[0]]
        return call(o,a)
    if k=="q":
        v=ev(e[1],E,me)
        if v is False or v is None: raise Fail
        return v
    if k=="not":
        try: ev(e[1],E,me)
        except Fail: return True
        raise Fail
    if k=="or":
        try: return ev(e[1],E,me)
        except Fail: return ev(e[2],E,me)
    if k=="cmp":
        a,b=ev(e[2],E,me),ev(e[3],E,me)
        if not {"=":a==b,"<>":a!=b}.get(e[1],None) if e[1] in("=","<>") else not {"<":lambda:a<b,">":lambda:a>b,"<=":lambda:a<=b,">=":lambda:a>=b}[e[1]](): raise Fail
        return a
    if k=="bin":
        a,b=ev(e[2],E,me),ev(e[3],E,me)
        return a+b if e[1]=="+" else a-b if e[1]=="-" else a*b if e[1]=="*" else Fraction(a,b) if isinstance(a,int) and isinstance(b,int) else a/b
    if k=="if":
        E2=Env(E)
        try: [ev(c,E2,me) for c in e[1]]
        except Fail: return ev(e[3],E,me) if e[3] else None
        return ev(e[2],E2,me)
    if k=="for": r=[]; walk(e[1],Env(E),me,lambda F:r.append(ev(e[2],Env(F),me))); return r
    if k=="case":
        v=ev(e[1],E,me); return ev(next(b for a,b in e[2] if a==v or a is None),E,me)
    raise ValueError(k)
# ================================================================== Zeichnen
PT=4/3; SAFE=1.05; LINE=1.2
F=functools.lru_cache(None)(lambda s:ImageFont.truetype("arialbd.ttf",round(s*PT))); rgb=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
tw=lambda t,s:F(s).getlength(t)*SAFE
@functools.lru_cache(160)
def pic(n,w,h,t):
    i=Image.open(FILES[n]).convert("RGBA").resize((w,h),Image.LANCZOS); return i if t=="FFFFFF" else ImageChops.multiply(i,Image.new("RGBA",i.size,rgb(t)+(255,)))
def want(w):
    if w.kind=="text": return (tw(w.text,w.size),w.size*PT*LINE)
    if w.kind in("tex","col"): return (w.w,w.h)
    if w.kind=="overlay":
        S=[(want(q["Widget"]),q["Padding"]) for q in w.Slots if q["Widget"].vis=="Visible"]; return (max(a+p["Left"]+p["Right"] for (a,b),p in S),max(b+p["Top"]+p["Bottom"] for (a,b),p in S))
    raise ValueError(w.kind)
class Draw:
    def __init__(s,W_):
        s.im=Image.new("RGBA",(W_,1080),(120,150,180,255)); s.boxes=[]; s.bad=[]; d=ImageDraw.Draw(s.im); d.rectangle([0,480,W_,1080],fill=(92,98,108))
        for n,x,y,w,h in (("MONEY",72,36,362,99),("MESSAGE",W_/2-211,36,422,104),("MINIMAP",W_-340,30,310,310),("HEALTH",30,920,480,130),("HOTBAR",W_-550,920,520,130)): d.rectangle([x,y,x+w,y+h],outline=(255,60,200),width=3); d.text((x+8,y+6),n,font=F(14),fill=(255,60,200))
    def go(s,w,x,y,W_,H_,inside=False):
        if w.vis!="Visible": return
        if w.kind=="canvas":
            for q in w.Slots:
                if q["w"].vis!="Visible": continue
                a,b=want(q["w"]) if q["fit"] else (q["W"],q["H"]); s.go(q["w"],x+q["ax"]*W_+q["x"]-q["px"]*a,y+q["ay"]*H_+q["y"]-q["py"]*b,a,b,inside)
        elif w.kind=="button": s.boxes.append(("KNOPF",x+5,y+5,W_-10,H_-10)); s.go(w.Slot["Widget"],x,y,W_,H_,True); (min(W_,H_)-10<89.9) and s.bad.append(f"Knopf nur {W_-10:.0f} x {H_-10:.0f}")
        elif w.kind=="overlay":
            if not inside: s.boxes.append(("SCHILD",x,y,W_,H_))
            for q in w.Slots:
                p=q["Padding"]; c=q["Widget"]; a,b=(W_-p["Left"]-p["Right"],H_-p["Top"]-p["Bottom"]) if q["HorizontalAlignment"]=="Fill" else want(c); X=x+p["Left"] if q["HorizontalAlignment"]=="Fill" else x+(W_-a)/2; Y=y+p["Top"] if q["HorizontalAlignment"]=="Fill" else y+(H_-b)/2; s.go(c,X,Y,a,b,True)
        elif w.kind=="col":
            if w.op and W_>=1: s.im.alpha_composite(Image.new("RGBA",(round(W_),round(H_)),rgb(w.tone)+(round(255*w.op),)),(round(x),round(y)))
        elif w.kind=="tex": s.im.alpha_composite(pic(w.img,round(W_),round(H_),w.tint),(max(0,round(x)),max(0,round(y))))
        elif w.kind=="text" and w.text:
            d=ImageDraw.Draw(s.im); X=x+(W_-W_/SAFE)/2; f=F(w.size); [d.text((X,y+H_/2+o),w.text,font=f,fill=c,anchor="lm") for o,c in((3,(0,0,0)),(0,rgb(w.tone)))]
            if not inside: s.boxes.append((w.text,x,y+H_*.12,W_,H_*.76))
            if w.size*PT<26: s.bad.append(f"zu klein: {w.text!r}")
    def check(s,L):
        for i,(n,x,y,w,h) in enumerate(s.boxes):
            if L is not None and (x<L+68 or x+w>L+1342): s.bad.append(f"ausserhalb: {n!r} {x-L:.0f} bis {x+w-L:.0f}")
            for m,a,b,c,d in s.boxes[i+1:]:
                if min(x+w,a+c)-max(x,a)>1 and min(y+h,b+d)-max(y,b)>1: s.bad.append(f"ueberlappt: {n!r} und {m!r}")
        return s.bad
# ================================================================== Beispieldaten
def struct(n,**f): return new(n,[(k,("k",v)) for k,v in f.items()],{},None)
def state(big=True):
    C=[struct("phone_car",Car=(9-i)%10,Rarity=(4-i)%5,Level=(2-i)%3,Count=(1,128,12,3)[i%4],Driving=(1,128,5,0)[i%4] if i<14 else 0,Income="$99.9Qa/s" if big else "$215/s") for i in range(31 if big else 5)]
    U=[struct("phone_upgrade",Level=l,Effect=e,Price=p,CanBuy=c) for l,e,p,c in(("6","LUCK x15 > x30","$999.9Qa",True),("4","40 > 50 CARS","REBIRTH 3",False),("8","+5% CASH","MAX",False),("5","ONE MORE CONTAINER","$100K",True))]
    O=["Street  88.8%","Drift  88.8%","Sport  88.8%","Common  88.8%","Rare  88.8%","Epic  88.8%","Legendary  88.8%","Mythic  88.8%"]
    n=lambda i:(i*7+i//5*3)%4-1
    return struct("phone_state",Cash="$999.9Qa",Income="$999.9Qa/s",Luck="x120.5",Found=48,ToLegendary=50,ToMythic=100,Slots="60/60",Parked=9999,Cars=C,Best=[n(i) for i in range(50)],Counts=[0 if n(i)<0 else(1,2,12,128,0)[i%5] for i in range(50)],Upgrades=U,RebirthNumber=5 if big else 1,RebirthPrice="$999.9Qa",RebirthShare=.42 if big else 1.0,RebirthLines=["Only your cash is reset","Cars and upgrades stay","+25% cash and luck forever"],Streak=365,GiftText="9:59" if big else "READY",GiftReady=not big,Auto=big,Music=not big,RaceWins=9999,RaceText="WAITING FOR A RIVAL",Odds=O)
def shot(tag,Ws,phone):
    n=0
    for W_,t in Ws:
        d=Draw(W_); d.go(SCREEN.root,0,0,W_,1080); b=sorted(set(d.check((W_-1400)/2))); n+=len(b); [print(f"  {tag}_{t}: {x}") for x in b[:12]]
        if tag: d.im.convert("RGB").save(f"{H}/{tag}_{t}.png")
    return n
if __name__=="__main__":
    V=((1920,"16x9"),(1440,"4x3")); st=state(); ph=new("car_phone",[("Player",("k",1))],{},None); m=lambda n,*a:call(member(ph,n),a); log=[]; ph.f["Pressed"].h.append(lambda a:log.append(a)); shut=[]; ph.f["Closed"].h.append(lambda:shut.append(1))
    m("Refresh",st); m("Close"); assert not shut and SCREEN.root is None; m("Open",st); names=[p.split(".")[1] for p in call(glob_("PhonePages"),())]; bad=0; sh=lambda:ph.f["Shell"]
    for i,n in enumerate(names):
        if i: member(sh(),"Tabs")[i].f["Body"].click.Signal(None)
        assert ph.f["At"]==i; WRITES[0]=0; m("Refresh",st); print(n,"Schreibvorgaenge ohne Aenderung:",WRITES[0]); bad+=shot(n.lower(),V,ph)
    m("Refresh",state(False)); 
    for i,n in enumerate(names):
        m("OpenAt","phone_page."+n,state(False)); x=shot(n.lower()+"_b",V[:1],ph); bad+=x
    m("OpenAt","phone_page.Cars",st); v=ph.f["Views"][1]; seen=set()
    for _ in range(3): seen.add(v.f["PageText"].f["Shown"]); v.f["Later"].f["Body"].click.Signal(None); bad+=shot("cars_"+str(_+2),V[:1],ph)
    print("Autoseiten:",sorted(seen),"danach wieder",v.f["PageText"].f["Shown"])
    c=state(); c.f.update(Odds=[f"{a} {b} 88.8%" for a in("Street","Drift","Sport") for b in NAT["RarityNames"]],RebirthPrice="",Cars=c.f["Cars"][:1])
    for n in("Odds","Rebirth","Cars"): m("OpenAt","phone_page."+n,c); bad+=shot(n.lower()+"_c",V[:1],ph)
    k=member(sh(),"Tabs")[1].f["Body"]; k.hi.Signal(None); v.f["Later"].f["Body"].hi.Signal(None); shot("focus",V[:1],ph)
    o=member(ph,"Views"); 
    for vw in o.values():
        def clicks(w):
            if w.kind=="button":
                k=len(log)
                [call(h,(None,)) for h in w.click.h if isinstance(h,Meth) and h.o.c[1]=="phone_tap"]
            elif w.kind=="canvas": [clicks(q["w"]) for q in w.Slots]
        clicks(vw.f["Root"])
    want_={"phone_action."+a for a in MOD["phone_action"][1]}; print("Aktionen gemeldet:",len(set(log)),"von",len(want_),"fehlen",want_-set(log)); m("Close"); m("Close"); assert len(shut)==1 and SCREEN.root is None
    for t in("MENU","B"):
        d=Draw(1920); d.go(call(glob_("UiPhoneHint"),(t,)),72,480,120,150); bad+=len(d.check(None)); d.im.crop((0,420,420,700)).convert("RGB").save(f"{H}/hint_{t}.png")
    print("Probleme:",bad)
