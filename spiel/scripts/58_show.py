# Probeautos fuer Bilder, SHOW=False raeumt sie weg
out.append(str(drop([f"Probe_{i}" for i in range(20)])))
if SHOW:
    for k,(n) in enumerate(["Fx6_5","Fx6_6","Fx6_7","Fx6_8","Fx3_7","Fx8_8","Fx9_3","Fx5_5","Fx7_6","Fx2_7"]): sm(f"Probe_{k}",n,(-550+1100*(k%2),-4600-900*(k//2),4),90,"Probe")
"\n".join(out)
