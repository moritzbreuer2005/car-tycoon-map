# Nachtraege: Werbeplatz am Eingang (Ursprung = Mitte der Plattform, Blick nach -x) und Schilder-Turm ueber dem goldenen Laster.
from world import *
def adstand():
    m=M(); n=28; zrings(m,0,0,6,[(circ(250,n),"yellow"),(circ(226,n),"white"),(circ(210,n),"red"),(circ(190,n),"navy")])
    m.lathe(0,0,6,[(178,0,"white"),(178,14,"white"),(170,20,"gold"),(150,20,"gold")],"white",28,top="steel")
    panel(m,205,0,215,364,206,180,"navy","yellow")
    return m
def tower():
    m=M(); q=292
    for x in(-q,q):
        for y in(-q,q):
            m.lathe(x,y,0,[(34,0,"navy"),(34,26,"navy"),(15,34,"white"),(15,300,"white"),(15,560,"red"),(15,900,"white")],"white",12); m.lathe(x,y,900,[(22,0),(30,18),(20,40)],"gold",10)
    for z in(536,892):
        for s in(-1,1): m.rbox(0,s*q,z,2*q,20,14,"gold",4); m.rbox(s*q,0,z,20,2*q,14,"gold",4)
    m.rbox(0,0,552,2*q-24,2*q-24,338,"navy",8)
    return m
def skinbase():
    # Sockel der Riesenfigur, Ursprung = Standflaeche
    m=M(); m.lathe(0,0,-150,[(200,0,"navy"),(520,60,"navy"),(600,80,"Lyellow"),(600,120,"Lyellow"),(560,150,"navy2")],"navy",32,top="royal",bot="Lyellow"); return m
def skyring():
    # Ring aus vier Tafeln fuer Name und Umsatz, Ursprung = Mitte. Schrift liegt bei 1500 + 24
    m=M(); q,h=1500,420
    for d in(0,1):
        for s in(-1,1):
            B=lambda along,z,l,hh,t,c,off=0:(m.box(s*(q+off),along,z,t,l,hh,c) if d==0 else m.box(along,s*(q+off),z,l,t,hh,c))
            B(0,-h,2*q-60,2*h,30,"navy")
            for z in(-h-30,h-30): B(0,z,2*q+60,60,64,"Lyellow")
    for x in(-q,q):
        for y in(-q,q): m.box(x,y,-h-60,110,110,2*h+120,"red")
    return m
NEW=dict(SkinBase=skinbase,SkyRing=skyring,AdStand=adstand,ConvoyTower=tower)
if __name__=="__main__":
    import os,json; from view import sheet
    os.makedirs("out_extra",exist_ok=True); print({k:f().write(f"out_extra/SM_{k}.obj","SM_"+k)[0] for k,f in NEW.items()})
    sheet([(adstand(),{"yaw":205,"pitch":18}),(tower(),{"yaw":30}),(skinbase(),{"pitch":-15}),(skyring(),{"yaw":30,"pitch":-12})],"extra.png",2)
