# Prueft die Modelle: (1) Flaechen, die fast in derselben Ebene uebereinander liegen (flimmern im Spiel), (2) Normalen nach aussen.
# py -3.12 zcheck.py [Modellnamen]   Gemeldet werden nur Paare mit verschiedener Farbe, gleiche Farbe sieht man nicht.
import sys
from collections import defaultdict,Counter
from geo import *
TOL=.5; MINA=2.0
def clip(p,q):
    # Schnittflaeche zweier Dreiecke (2D), q gegen den Uhrzeigersinn
    for i in range(3):
        a,b=q[i],q[(i+1)%3]; s=lambda v:(b[0]-a[0])*(v[1]-a[1])-(b[1]-a[1])*(v[0]-a[0]); o=[]
        for j in range(len(p)):
            u,v=p[j-1],p[j]; x,y=s(u),s(v)
            if (x>=0)!=(y>=0): t=x/(x-y); o.append((u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t))
            if y>=0: o.append(v)
        p=o
        if len(p)<3: return 0
    return abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))/2
def coplanar(t):
    B=defaultdict(list); mid=[tuple(sum(v[k] for v in x[:3])/3 for k in range(3)) for x in t]
    for i,x in enumerate(t): B[tuple(round(v*50) for v in x[3])].append(i)
    out=[]; seen=set()
    for key in list(B):
        L=[j for x in(0,1) for y in(0,1) for z in(0,1) for j in B.get((key[0]+x,key[1]+y,key[2]+z),())]
        n=t[L[0]][3]; ax=max(range(3),key=lambda i:abs(n[i])); e=[i for i in range(3) if i!=ax]; R=[]
        for i in L:
            p=[tuple(v[k] for k in e) for v in t[i][:3]]; X=[v[0] for v in p]; Y=[v[1] for v in p]; R.append((min(X),max(X),min(Y),max(Y),i,p))
        R.sort(); act=[]
        for r in R:
            act=[q for q in act if q[1]>r[0]+.05]; i=r[4]; a=t[i]
            for q in act:
                if q[3]<=r[2]+.05 or r[3]<=q[2]+.05: continue
                j=q[4]; b=t[j]; k=(min(i,j),max(i,j))
                if a[3][2]<-.98 and mid[i][2]<110: continue  # Unterseiten dicht am Boden sieht niemand
                if a[4:]==b[4:] or k in seen or dot(a[3],b[3])<.9995: continue
                if abs(dot(b[3],sub(mid[i],b[0])))>=TOL and abs(dot(a[3],sub(mid[j],a[0])))>=TOL: continue
                P,Q=r[5],q[5]
                if (Q[1][0]-Q[0][0])*(Q[2][1]-Q[0][1])-(Q[1][1]-Q[0][1])*(Q[2][0]-Q[0][0])<0: Q=Q[::-1]
                A=clip(P,Q)
                if A>MINA: seen.add(k); out.append((A,a[4],b[4],tuple(round(x) for x in mid[i]),tuple(round(x,1) for x in a[3])))
            act.append(r)
    return sorted(out,reverse=True)
def normals(t):
    # zusammenhaengende Teile: geschlossene muessen positiven Rauminhalt haben
    K=lambda v:tuple(round(x,2) for x in v); par={}
    def f(a):
        while par.setdefault(a,a)!=a: par[a]=par[par[a]]; a=par[a]
        return a
    T=[]
    for a,b,c,n,col,sl in t:
        if dot(cross(sub(b,a),sub(c,a)),n)<0: b,c=c,b
        k=[K(v) for v in(a,b,c)]; T.append((k,col)); par[f(k[0])]=f(k[1]); par[f(k[1])]=f(k[2])
    G=defaultdict(list); bad=[]
    for k,col in T: G[f(k[0])].append((k,col))
    for g in G.values():
        E=Counter((k[i],k[(i+1)%3]) for k,_ in g for i in range(3)); o=g[0][0][0]
        closed=all(E[(b,a)]==n for (a,b),n in list(E.items())); vol=sum(dot(sub(k[0],o),cross(sub(k[1],o),sub(k[2],o))) for k,_ in g)/6
        if closed and vol<-1: bad.append(("innen/aussen vertauscht",len(g),g[0][1],o))
        if not closed and any(n>1 and E[(b,a)]==0 for (a,b),n in list(E.items())): bad.append(("Kante doppelt in gleicher Richtung",len(g),g[0][1],o))
    return bad
def check(name,m,show=9):
    c,b=coplanar(m.t),normals(m.t); print(f"{name}: {len(m.t)} Dreiecke, {len(c)} fast gleiche Ebenen, {len(b)} Normalenfehler")
    for x in c[:show]: print("   ","%.0f cm2 %s/%s bei %s Normale %s"%x)
    for x in b[:show]: print("   ",*x)
    return len(c)+len(b)
if __name__=="__main__":
    import world as w; from cars import CARS
    A={n:f() for n,f in w.ALL.items()}; A.update({f"Car{i}":c for i,c in enumerate(CARS)}); A["Platz"]=w.floor().add(w.build()).add(w.parking())
    for i in range(8): A["Platz"].add(w.stand(),7260,-2310+i*660,0)
    A["Rennen"]=w.plaza().add(w.lobby(),0,10500).add(w.strip(),0,13000)
    print("Summe",sum(check(n,m) for n,m in A.items() if not sys.argv[1:] or n in sys.argv[1:]))
