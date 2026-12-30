# Drehende Raeder: M_Wheel sieht aus wie M_Pal und malt auf die Scheibe vor den Speichen (UV um 1 bis 3 verschoben) drehende Speichen, nur ueber die Farbe: verschobene Punkte (WPO) zeigt der Performance-Modus nicht (Test 30.12.2026). Die Lage zur Radmitte steckt in den UV (cars.py, Platz "Wheel"). REMAKE=True baut neu.
at=unreal.AssetToolsHelpers.get_asset_tools(); L=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty; REMAKE=globals().get("REMAKE",False); pal=unreal.load_asset(R+"/Textures/T_Palette")
if pal.get_editor_property("mip_gen_settings")!=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS: pal.modify(); pal.set_editor_property("mip_gen_settings",unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS); E.save_loaded_asset(pal,False); out.append("Palette ohne Stufen")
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
m,new=mat("M_Wheel")
if new:
    m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_MASKED); g=G(m); uv=(g.ex("TextureCoordinate"),""); f=g.frac(g.mul(uv,8)); t=g.tex(pal,g.frac(uv)); c=(t,"RGB"); tm=(g.ex("Time"),"")
    kl=g.one("Floor",g.ch(uv,"r")); disc=g.sat(kl); a_=g.sat(g.sub(kl,1)); b_=g.sat(g.sub(kl,2)); num=g.add(5,a_,g.mul(b_,2))
    x,z=[g.mul(g.sub(g.ch(f,k),.5),1/.44) for k in "rg"]; r=g.one("SquareRoot",g.add(g.mul(x,x),g.mul(z,z),.00001)); w=g.op("Arctangent2Fast",z,x,pins=("Y","X"))
    # Abstand zur Mitte der naechsten Speiche, 1 = Rand der Scheibe
    q=g.frac(g.mul(num,g.add(g.mul(w,.1591549),g.mul(tm,g.par("Turns",0))))); d=g.mul(g.op("Divide",g.one("Abs",g.sub(q,.5)),num),6.28318,r)
    half=g.mul(g.sub(.2,g.mul(r,.05)),g.op("Divide",6.0,num)); st=lambda a,b,k=45:g.sat(g.mul(g.sub(a,b),k)); sp=g.sat(g.add(st(half,d),st(r,.93),st(.3,r))); kern=g.sat(g.add(st(g.mul(half,.62),d),st(r,.96),st(.24,r)))
    # Luecken: dunkel, Bremsscheibe grau, Sattel rot und fest
    bremse=st(.68,r); w0=g.sub(1,g.sat(g.mul(g.sub(g.one("Abs",g.sub(w,1.0)),.62),20))); sattel=g.mul(w0,st(.86,r),st(r,.46))
    V=lambda *k:(g.ex("Constant3Vector",constant=unreal.LinearColor(*k,1)),""); grund=g.lerp(g.lerp(V(.012,.012,.02),V(.16,.165,.19),bremse),V(.55,.02,.03),sattel)
    rad=g.lerp(grund,g.mul(c,g.lerp(.45,1,kern)),sp); c=g.lerp(c,rad,disc)
    g.out(c,MP.MP_BASE_COLOR); g.out(g.mul(c,g.add(g.mul((t,"A"),2.5),.06)),MP.MP_EMISSIVE_COLOR); g.out(g.v(.7),MP.MP_ROUGHNESS); g.out(g.sub(1,g.mul(disc,g.sub(1,g.par("Show",1)))),MP.MP_OPACITY_MASK)
    L.recompile_material(m); out.append("M_Wheel neu")
for n,v,sh in(("MI_WheelStill",0,0),("MI_WheelRoll",2.2,1),("MI_WheelRace",2.9,1)):
    p=f"{R}/Materials/{n}"; i=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset(n,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    L.set_material_instance_parent(i,m); L.set_material_instance_scalar_parameter_value(i,"Turns",v); L.set_material_instance_scalar_parameter_value(i,"Show",sh); L.update_material_instance(i); E.save_loaded_asset(i,False); out.append(n)
E.save_loaded_asset(m,False); "\n".join(out)
