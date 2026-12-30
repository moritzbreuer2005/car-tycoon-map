# Werbeplaetze in einer Linie und auf gleicher Hoehe mit den Ferraris (x 1500, z 58). Nur Lage, Verkabelung bleibt.
A=al()
for p in range(6):
    for i,y in enumerate((-970,1370)):
        for l,q in((f"P{p+1}_Ad_{i+1}",W(p,-500,y,58)),(f"P{p+1}_AdHull_{i+1}",W(p,-500,y,58)),(f"W_Ad_{p+1}_{i+1}",W(p,-500,y,0)),(f"W_Ad_{p+1}_{i+1}_Bild",W(p,-214,y,353))): A[l].set_actor_location(V(*q),False,False)
"ok"
