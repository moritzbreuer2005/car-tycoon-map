for n in("PlotBuild","Car0"):
    m=unreal.load_asset(f"{R}/Meshes/SM_{n}")
    out.append(n+" "+str({k:str(m.get_editor_property(k))[:200] for k in dir(m) if "lod" in k.lower() and not callable(getattr(m,k,None))}))
    for k in("min_lod","quality_level_min_lod","min_quality_level_lod","lod_group"):
        try: out.append(f"{k} {m.get_editor_property(k)}"[:300])
        except Exception as e: out.append(f"{k}: {e}"[:140])
"\n".join(out)
