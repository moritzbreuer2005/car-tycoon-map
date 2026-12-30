# Nach JEDEM Import: drei gleiche Stufen in voller Qualitaet (Epic verlangt ab 500 Punkten mehrere Stufen), kein Nanite. Sonst zeigt der Performance-Modus die Stufen mit 25-50 % der Punkte
# (Balken quer ueber Schildern, Knopfsockel als Pyramiden; gesehen im Test 30.12.2026). ONLY="Car" beschraenkt auf Namen.
SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); ONLY=globals().get("ONLY",""); t0=time.time(); left=0
for n in E.list_assets(R+"/Meshes",False,False):
    m=unreal.load_asset(n)
    if not isinstance(m,unreal.StaticMesh) or ONLY not in m.get_name(): continue
    ns=m.get_editor_property("nanite_settings")
    if [SMS.get_number_verts(m,i) for i in range(SMS.get_lod_count(m))]==[SMS.get_number_verts(m,0)]*3 and not ns.get_editor_property("enabled"): continue
    if time.time()-t0>70: left+=1; continue
    m.modify()
    if ns.get_editor_property("enabled"): ns.set_editor_property("enabled",False); SMS.set_nanite_settings(m,ns,False)
    try: m.set_editor_property("lod_group","None")
    except Exception as e: out.append("lod_group "+str(e)[:120])
    o=unreal.StaticMeshReductionOptions(); o.set_editor_property("auto_compute_lod_screen_size",False); o.set_editor_property("reduction_settings",[unreal.StaticMeshReductionSettings(1.0,x) for x in(1.0,.3,.1)])
    SMS.set_lods(m,o); E.save_loaded_asset(m,False)
    out.append(f"{m.get_name()} verts {[SMS.get_number_verts(m,i) for i in range(SMS.get_lod_count(m))]} tris {m.get_num_triangles(0)} nanite {m.get_editor_property('nanite_settings').get_editor_property('enabled')}")
out.append(f"offen: {left}")
"\n".join(out)
