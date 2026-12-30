p=R+"/Textures/T_credit_x"; q=E.find_package_referencers_for_asset(p,False); out.append("benutzt von: "+str([str(x)[-40:] for x in q]))
if not q: out.append("geloescht "+str(E.delete_asset(p)))
"\n".join(out)
