# Nur lesen: welche Knoten es gibt, und ob der Platz im Projekt noch meinem Stand entspricht
for n in "LocalPosition TransformPosition Transform RotateAboutAxis ObjectPositionWS WorldPosition Fresnel If Time Sine Frac Panner Desaturation ComponentMask AppendVector LinearInterpolate Saturate Abs Floor VertexInterpolator Custom Step SmoothStep Dot DotProduct OneMinus Power Distance".split(): out.append(n+" "+str(hasattr(unreal,"MaterialExpression"+n)))
s=unreal.load_asset(R+"/Meshes/SM_Plaza"); b=s.get_bounding_box(); out.append(f"Plaza {s.get_num_triangles(0)} {b.min} {b.max}")
for i in range(10): s=unreal.load_asset(f"{R}/Meshes/SM_Car{i}"); out.append(f"{i} {s.get_num_triangles(0)} {[str(x.material_slot_name) for x in s.static_materials]}")
"\n".join(out)
