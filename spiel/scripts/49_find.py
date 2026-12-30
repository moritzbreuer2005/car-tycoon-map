A=al()
for l in("P1_Btn_Auto","P1_Btn_Pull"):
    out.append("== "+l)
    for o in await options(A[l]): out.append(f"{o['name']}={o['currentValue'][:50]}")
for l,a in A.items():
    if "Music" in l or "music" in l:
        out.append("== "+l+" "+a.get_class().get_name())
        for o in await options(a): out.append(f"{o['name']}={o['currentValue'][:60]} [{o['minValue']}..{o['maxValue']}]")
"\n".join(out)
