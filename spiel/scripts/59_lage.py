# Nur lesen: ist der Umbau da, sind meine Modelle da, was ist neu
import re
s=unreal.load_asset(R+"/Meshes/SM_Plaza"); out.append(f"Plaza {s.get_num_triangles(0)} (alt 13670, neu 11970)")
A=set(x.split(".")[-1] for x in E.list_assets(R,True,False)); out.append(f"Fx-Modelle {sum(x.startswith('SM_Fx') for x in A)} Mini10 {'SM_Mini10' in A} Autolacke {sum(bool(re.match('MI_Car|MI_Fx|MI_Aura|MI_BoxFx|M_Fx|M_Aura|M_CarFx',x)) for x in A)} Bilder {sum(bool(re.match('T_tile_(neon|chrome|lava|galaxy)|T_phone_day|T_phone_card_(neon|ch|la|ga)|T_hud_popup_car_(neon|ch|la|ga)|T_Fx',x)) for x in A)} von 30")
D=al(); out.append(f"Teile {len(D)}"); out.append(str(sorted(l for l in D if l.startswith("P1_"))))
out.append(str([l for l in D if l.startswith(("Final","Probe"))]))
"\n".join(out)
