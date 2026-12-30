# Effekt-Materialien: M_Fx (leuchtende Anbauteile), M_Aura (Boden), M_CarFx (Lack), dazu alle Instanzen. Wiederholbar, REMAKE=True baut die drei Grundmaterialien neu.
import json,time
at=unreal.AssetToolsHelpers.get_asset_tools(); L=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty; B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/models/out_fx/"; REMAKE=globals().get("REMAKE",False)
T=[]
for n in("T_FxPal","T_FxPattern"):
    t=unreal.AssetImportTask()
    for k,v in dict(filename=B+n+".png",destination_path=R+"/Textures",destination_name=n,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,v)
    T.append(t)
at.import_asset_tasks(T); pal,pat=[unreal.load_asset(f"{R}/Textures/{n}") for n in("T_FxPal","T_FxPattern")]
for k,v in dict(filter=unreal.TextureFilter.TF_NEAREST,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS).items(): pal.set_editor_property(k,v)
def mat(n):
    p=f"{R}/Materials/{n}"
    if E.does_asset_exist(p):
        m=unreal.load_asset(p)
        if not REMAKE: return m,False
        L.delete_all_material_expressions(m); return m,True
    return at.create_asset(n,R+"/Materials",unreal.Material,unreal.MaterialFactoryNew()),True
class G:
    # kleine Schreibhilfe fuer Knoten; ein Wert ist (Knoten, Ausgang) oder eine Zahl
    def __init__(s,m): s.m=m; s.i=0
    def ex(s,c,**k):
        s.i+=1; e=L.create_material_expression(s.m,getattr(unreal,"MaterialExpression"+c),-2400+180*(s.i%12),-600+130*(s.i//12))
        for a,b in k.items(): e.set_editor_property(a,b)
        return e
    def v(s,x): return x if isinstance(x,tuple) else (s.ex("Constant",r=float(x)),"")
    def op(s,c,*a,pins=("A","B"),**k):
        e=s.ex(c,**k)
        for p,x in zip(pins,a):
            x=s.v(x)
            if not L.connect_material_expressions(x[0],x[1],e,p): out.append(f"KEINE VERBINDUNG {s.m.get_name()} {c}.{p}")
        return (e,"")
    def mul(s,*a):
        r=a[0]
        for b in a[1:]: r=s.op("Multiply",r,b)
        return r
    def add(s,*a):
        r=a[0]
        for b in a[1:]: r=s.op("Add",r,b)
        return r
    def sub(s,a,b): return s.op("Subtract",a,b)
    def one(s,c,x_,pin_="",**k): return s.op(c,x_,pins=(pin_,),**k)
    def sin(s,a): return s.one("Sine",a,period=1.0)
    def frac(s,a): return s.one("Frac",a)
    def sat(s,a): return s.one("Saturate",a)
    def lerp(s,a,b,t): return s.op("LinearInterpolate",a,b,t,pins=("A","B","Alpha"))
    def ch(s,a,c): return s.one("ComponentMask",a,**{k:k in c for k in "rgba"})
    def par(s,n,d): return (s.ex("ScalarParameter",parameter_name=n,default_value=float(d)),"")
    def col(s,n,d): return (s.ex("VectorParameter",parameter_name=n,default_value=unreal.LinearColor(*d,1)),"")
    def vec(s,x,y): return s.op("AppendVector",x,y)
    def tex(s,t,uv): e=s.op("TextureSample",uv,pins=("UVs",),texture=t)[0]; return e
    def kind(s,b,c): return s.sat(s.mul(s.sub(.1,s.one("Abs",s.sub(b,c))),1000))
    def out(s,x,p):
        if not L.connect_material_property(x[0],x[1],p): out.append(f"KEIN AUSGANG {s.m.get_name()} {p}")
def setup(g):
    uv=(g.ex("TextureCoordinate"),""); f=g.frac(g.mul(uv,8)); c=(g.tex(pal,uv),"RGB"); tm=(g.ex("Time"),""); tint=g.col("Tint",(1,1,1)); c=g.lerp(c,tint,g.par("TintAmount",0)); return c,g.ch(f,"r"),g.ch(f,"g"),tm
def rain(g,c,a,tm,use):
    # Regenbogen aus drei versetzten Wellen
    p=g.add(g.mul(tm,.35),g.mul(a,.9)); w=lambda o:g.add(.55,g.mul(.5,g.sin(g.add(p,o)))); return g.lerp(c,g.vec(g.vec(w(0),w(.333)),w(.667)),use)
m,new=mat("M_Fx")
if new:
    m.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_MASKED); g=G(m); c,a,b,tm=setup(g)
    fl,orb,bo,sl=[g.kind(b,x) for x in(.3,.5,.7,.9)]; c=rain(g,c,a,tm,g.mul(g.par("Rainbow",0),g.sat(g.add(fl,orb))))
    gain=g.add(1.15,g.mul(.18,g.sin(g.mul(tm,.5))),g.mul(fl,g.mul(.7,g.sin(g.sub(g.mul(a,1.5),g.mul(tm,2.6))))),g.mul(orb,g.mul(.45,g.sin(g.add(a,g.mul(tm,.9))))),g.mul(bo,1.6)); g.out(g.mul(c,gain,g.par("Glow",1.6)),MP.MP_EMISSIVE_COLOR)
    # Blitze zucken: an, wenn die Phase kurz ist. Show* blenden Teile aus
    on=g.sat(g.mul(g.sub(.3,g.frac(g.add(g.mul(tm,1.4),g.mul(a,3.7)))),1000)); vis=g.sub(1,g.sat(g.add(g.mul(bo,g.sub(1,g.mul(on,g.par("ShowBolt",1)))),g.mul(sl,g.sub(1,g.par("ShowStars",1)))))); g.out(vis,MP.MP_OPACITY_MASK)
    # Bewegung: kreisen, schweben, Flamme laenger und kuerzer
    piv=(g.ex("ObjectPositionWS"),""); wp=(g.ex("WorldPosition"),""); up=(g.ex("Constant3Vector",constant=unreal.LinearColor(0,0,1,0)),"")
    ang=g.add(g.mul(orb,g.mul(tm,.16)),g.mul(sl,g.mul(tm,.05))); rot=g.op("RotateAboutAxis",up,ang,piv,wp,pins=("NormalizedRotationAxis","RotationAngle","PivotPoint","Position"),period=1.0)
    bob=g.mul(up,g.mul(sl,g.mul(11,g.sin(g.add(g.mul(tm,.4),a))))); lx=g.mul((g.ex("Constant3Vector",constant=unreal.LinearColor(-1,0,0,0)),""),g.mul(fl,g.mul(g.mul(a,a),g.mul(24,g.sin(g.add(g.mul(tm,3.3),g.mul(a,.3)))))))
    tr=g.ex("Transform",transform_source_type=unreal.MaterialVectorCoordTransformSource.TRANSFORMSOURCE_LOCAL,transform_type=unreal.MaterialVectorCoordTransform.TRANSFORM_WORLD); L.connect_material_expressions(lx[0],"",tr,"")
    g.out(g.mul(g.add(rot,bob,(tr,"")),g.par("Move",1)),MP.MP_WORLD_POSITION_OFFSET); L.recompile_material(m); out.append("M_Fx neu")
q,new=mat("M_Aura")
if new:
    q.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_UNLIT); q.set_editor_property("blend_mode",unreal.BlendMode.BLEND_TRANSLUCENT); g=G(q); c,a,b,tm=setup(g); ring=g.kind(b,.75) if 0 else g.sat(g.mul(g.sub(b,.5),1000))
    p=g.frac(g.mul(tm,.55)); band=g.mul(g.sat(g.sub(1,g.mul(g.one("Abs",g.sub(a,p)),9))),g.sub(1,p)); fade=g.sub(1,a); glow=g.mul(g.mul(fade,fade),g.add(.7,g.mul(.16,g.sin(g.mul(tm,.6)))))
    g.out(g.mul(rain(g,c,a,tm,g.par("Rainbow",0)),1.5),MP.MP_EMISSIVE_COLOR); g.out(g.sat(g.lerp(glow,band,ring)),MP.MP_OPACITY); L.recompile_material(q); out.append("M_Aura neu")
w,new=mat("M_CarFx")
if new:
    g=G(w); lp=(g.ex("LocalPosition"),""); x,y,z=[g.ch(lp,k) for k in "rgb"]; tm=(g.ex("Time"),""); A,B_=g.col("ColorA",(.5,.5,.5)),g.col("ColorB",(1,1,1)); sc=g.par("Scale",.0062)
    uv=g.mul(g.vec(x,g.add(z,g.mul(y,.7))),sc); t1=g.tex(pat,uv); t2=g.tex(pat,g.add(g.mul(uv,.45),g.mul(g.vec(1,.35),g.mul(tm,.035))))
    crack=g.mul((t1,"R"),g.add(.8,g.mul(.45,g.sin(g.add(g.mul(tm,.45),g.mul((t2,"B"),2)))))); star=g.mul((t1,"G"),g.add(.75,g.mul(.6,g.sin(g.add(g.mul(tm,.7),g.mul((t2,"B"),5))))))
    # zwei Lichtlinien, die ueber das Auto laufen
    f=g.frac(g.add(g.mul(x,.0045),g.mul(z,.0022),g.mul(tm,.32))); line=g.sat(g.sub(1,g.mul(g.one("Abs",g.sub(f,.5)),22)))
    fr=(g.ex("Fresnel",exponent=2.0),""); wave=g.add(.5,g.mul(.5,g.sin(g.add(g.mul(tm,.22),g.mul(x,.0022),g.mul(fr,.6)))))
    low=g.sat(g.mul(g.sub(g.par("Split",0),z),.6)); mix=g.sat(g.add(g.mul(wave,g.par("Shift",0)),g.mul((t2,"B"),g.par("Cloud",0)),low)); body=g.lerp(A,B_,mix)
    lit=g.add(g.mul(crack,g.par("Crack",0)),g.mul(line,g.par("Line",0))); em=g.add(g.mul(body,g.par("Glow",.1)),g.mul(B_,lit),g.mul(star,g.par("Star",0)),g.mul(B_,g.mul(fr,g.par("Rim",0))))
    g.out(body,MP.MP_BASE_COLOR); g.out(em,MP.MP_EMISSIVE_COLOR); g.out(g.par("Rough",.3),MP.MP_ROUGHNESS); g.out(g.par("Metal",0),MP.MP_METALLIC); L.recompile_material(w); out.append("M_CarFx neu")
FXP=dict(white="FFFFFF",red="FF2A2A",orange="FF7A1A",yellow="FFD83A",gold="FFB81F",lime="9CFF3A",green="2BFF7A",mint="4DFFD0",cyan="2FE6FF",blue="3A7BFF",violet="8A3DFF",purple="C04DFF",pink="FF5FD0",magenta="FF2FA0",rose="FFA8D8",ice="BFF3FF")
THEME=[("cyan","pink","yellow"),("red","orange","gold"),("blue","orange","ice"),("yellow","orange","red"),("purple","rose","pink"),("magenta","mint","cyan"),("green","lime","gold"),("magenta","gold","white"),("violet","cyan","purple"),("magenta","orange","cyan")]
def lin(h,k=1,mix=0):
    o=[]
    for i in(0,2,4): v=int(h[i:i+2],16)/255; v=v/12.92 if v<.04 else ((v+.055)/1.055)**2.4; o.append((v+(1-v)*mix)*k)
    return unreal.LinearColor(*o,1)
have=set(x.split(".")[-1] for x in E.list_assets(R+"/Materials",False,False)); cnt=0
def inst(n,par,vec={},**sc):
    global cnt; p=f"{R}/Materials/{n}"; i=unreal.load_asset(p) if n in have else at.create_asset(n,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); L.set_material_instance_parent(i,par)
    for k,v in vec.items(): L.set_material_instance_vector_parameter_value(i,k,v)
    for k,v in sc.items(): L.set_material_instance_scalar_parameter_value(i,k,float(v))
    L.update_material_instance(i); E.save_loaded_asset(i,False); cnt+=1
def paint(n,st,a,b,c):
    if st==5: inst(n,w,dict(ColorA=lin(FXP[a],.09),ColorB=lin(FXP[b])),Line=2.6,Rim=1.3,Glow=.5,Rough=.25,Split=30)
    if st==6: inst(n,w,dict(ColorA=lin(FXP[a],1,.35),ColorB=lin(FXP[b],1,.1)),Shift=1,Rim=.5,Glow=.22,Metal=.55,Rough=.12,Line=.35)
    if st==7: inst(n,w,dict(ColorA=lin(FXP[a],.03),ColorB=lin(FXP[a if a not in("magenta","violet") else b])),Crack=3.2,Rim=.5,Glow=.4,Rough=.7,Cloud=.1)
    if st==8: inst(n,w,dict(ColorA=lin(FXP[a],.12),ColorB=lin(FXP[b],.8)),Cloud=.75,Shift=.2,Star=4,Rim=1.6,Glow=.55,Rough=.2,Line=.6)
if PART==0:
    f3=lambda h:dict(Tint=lin(h)); inst("MI_Fx",m); inst("MI_FxRainbow",m,Rainbow=1); inst("MI_Aura",q); inst("MI_AuraRainbow",q,Rainbow=1)
    for n,h,bo,st in(("Epic","B45CFF",0,0),("Legendary","FFC21A",1,0),("Mythic","FF4A3A",1,1)): inst("MI_Fx"+n,m,f3(h),TintAmount=.85,ShowBolt=bo,ShowStars=st); inst("MI_Aura"+n,q,f3(h),TintAmount=1)
    inst("MI_CarRare",w,dict(ColorA=lin("3FA9FF"),ColorB=lin("BFE6FF")),Star=.9,Shift=.25,Glow=.14,Metal=.3,Rough=.18); inst("MI_CarEpic",w,dict(ColorA=lin("A349FF"),ColorB=lin("1E0B52")),Split=50,Glow=.2,Rim=.35,Rough=.22,Star=.4)
    inst("MI_CarLegendary",w,dict(ColorA=lin("FFB400"),ColorB=lin("FFF0B0")),Shift=.9,Metal=.5,Rough=.12,Glow=.22,Line=.45,Rim=.4); inst("MI_CarMythic",w,dict(ColorA=lin("FF1F2E",.55),ColorB=lin("FF5A2A")),Cloud=.8,Star=2.2,Rim=1,Glow=.4,Rough=.2,Line=.5)
    for st,t in zip((5,6,7,8),(("cyan","magenta","white"),("cyan","pink","white"),("orange","red","gold"),("violet","pink","cyan"))): paint(f"MI_BoxFx{st}",st,*t)
    inst("MI_CarFinal",w,dict(ColorA=lin("FF0A1E",.6),ColorB=lin("FFB81F")),Shift=.5,Cloud=.35,Star=4,Line=2.2,Crack=1.2,Rim=1.5,Glow=.45,Metal=.3,Rough=.12)
else:
    for i in range((PART-1)*5,PART*5):
        for st in(5,6,7,8): paint(f"MI_Car{i}_{st}",st,*THEME[i])
for z in(m,q,w,pal,pat): E.save_loaded_asset(z,False)
out.append(f"{cnt} Instanzen"); "\n".join(out)
