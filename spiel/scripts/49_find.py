A=al(); T=globals().get("T",1)
for l,t in(("P2_Sign_Container","READY\nPULL THE LEVER"),("Convoy_Sign_4","GOLDEN CONVOY\n12/30  0:45"),("Convoy_Sign_5","GOLDEN CONVOY\n12/30  0:45")): out+=await set_options(A[l],{"Text":t if T else ("PULL THE LEVER" if "Con" in l and "P2" in l else "GOLDEN CONVOY")})
"\n".join(out)
