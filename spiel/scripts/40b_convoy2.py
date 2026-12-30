# Zweiter Knopf am Goldlaster, genau gegenueber, mit denselben Werten wie Convoy_Btn
drop(["Convoy_Btn2"]); K={"VisibleDuringGame":"False","InteractTime":"0.0","InteractionRadius":"2.5","Interaction Text":"Pull together"}
a,e=await dev("Convoy_Btn2","button",(420,520,100),0,"Mitte",K); out+=e
x=al()["Convoy_Btn"]; q={o["name"]:o["currentValue"] for o in await options(x,"")}; r={o["name"]:o["currentValue"] for o in await options(a,"")}
out.append("Unterschied: "+str({k:(q[k],r.get(k)) for k in q if q[k]!=r.get(k)})); "\n".join(out)
