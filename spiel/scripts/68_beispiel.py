A=al()
for l,m in(("P1_Face_Garage_1","garage_countdown"),("P1_Face_Garage_2","garage_price"),("P1_Face_Garage_3","garage_locked")): A[l].static_mesh_component.set_material(0,unreal.load_asset(R+"/Materials/MI_sign_"+(m if ON else "garage_empty")))
"ok"
