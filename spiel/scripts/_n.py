for n in("hands_on","hands_off","phone_on","phone_off"):
    p=f"{R}/Textures/T_slot_{n}"; q=E.find_package_referencers_for_asset(p,False); out.append(f"{n} benutzt {len(q)} "+("bleibt" if q else "geloescht "+str(E.delete_asset(p))))
"\n".join(out)
