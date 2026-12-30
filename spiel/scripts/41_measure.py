# Misst ein Billboard bei Groesse 1: Breite, Hoehe, alle Optionen. Danach mit uefn.py shot die Schrifthoehe ablesen.
drop(["Mess_1","Mess_2"])
a,e=await dev("Mess_1","billboard",(0,-5000,300),0,"Mess",{"Text":"0123456789","TextSize":24}); out+=e; b=a.get_actor_bounds(False)[1]; out.append(f"halb {b.x:.1f} {b.y:.1f} {b.z:.1f}")
for o in await options(a): out.append(f"{o['name']}={o['currentValue']} [{o['minValue']}..{o['maxValue']}] {'/'.join(v['value'] for v in o['allowedValues'])[:120]}")
mesh("Mess_2","Cube",(0,-4985,300),(1,.02,1)); "\n".join(out)
