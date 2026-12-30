# Zeigt, ob Modelle vereinfacht werden (Nanite-Ersatznetz, LODs)
SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
for n in E.list_assets(R+"/Meshes",False,False):
    m=unreal.load_asset(n)
    if not isinstance(m,unreal.StaticMesh): continue
    ns=m.get_editor_property("nanite_settings"); t=[SMS.get_number_verts(m,i) for i in range(SMS.get_lod_count(m))]
    x=f"{m.get_name()} tris {m.get_num_triangles(0)} verts {t} nanite {ns.get_editor_property('enabled')}"
    for k in("fallback_percent_triangles","fallback_relative_error","fallback_target","keep_percent_triangles"):
        try: x+=f" {k}={ns.get_editor_property(k)}"
        except Exception as e: pass
    try: r=SMS.get_lod_reduction_settings(m,0); x+=f" red {r.percent_triangles} {r.max_deviation}"
    except Exception as e: x+=" "+str(e)[:60]
    out.append(x)
"\n".join(out)
