# Drehende Raeder: M_Wheel sieht aus wie M_Pal und dreht die Punkte um die Radmitte. Die Lage zur Radmitte steckt in den UV (cars.py, Platz "Wheel"). REMAKE=True baut neu.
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
    g=G(m); uv=(g.ex("TextureCoordinate"),""); f=g.frac(g.mul(uv,8)); t=g.tex(pal,uv); c=(t,"RGB"); tm=(g.ex("Time"),"")
    g.out(c,MP.MP_BASE_COLOR); g.out(g.mul(c,g.add(g.mul((t,"A"),2.5),.06)),MP.MP_EMISSIVE_COLOR); g.out(g.v(.7),MP.MP_ROUGHNESS)
    x,z=[g.mul(g.sub(g.ch(f,k),.5),46/.44) for k in "rg"]; p=g.frac(g.mul(tm,g.par("Turns",0))); si,co=g.sin(p),g.sin(g.add(p,.25))
    dx=g.sub(g.add(g.mul(x,co),g.mul(z,si)),x); dz=g.sub(g.sub(g.mul(z,co),g.mul(x,si)),z)
    tr=g.ex("Transform",transform_source_type=unreal.MaterialVectorCoordTransformSource.TRANSFORMSOURCE_LOCAL,transform_type=unreal.MaterialVectorCoordTransform.TRANSFORM_WORLD); v=g.vec(g.vec(dx,0),dz); L.connect_material_expressions(v[0],"",tr,"")
    g.out((tr,""),MP.MP_WORLD_POSITION_OFFSET); L.recompile_material(m); out.append("M_Wheel neu")
for n,v in(("MI_WheelRoll",2.2),("MI_WheelRace",2.9)):
    p=f"{R}/Materials/{n}"; i=unreal.load_asset(p) if E.does_asset_exist(p) else at.create_asset(n,R+"/Materials",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew())
    L.set_material_instance_parent(i,m); L.set_material_instance_scalar_parameter_value(i,"Turns",v); L.update_material_instance(i); E.save_loaded_asset(i,False); out.append(n)
E.save_loaded_asset(m,False); "\n".join(out)
