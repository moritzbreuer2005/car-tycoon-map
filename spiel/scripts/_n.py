a=al()["P1_Intro_1"]; q=a.get_actor_location(); r=a.get_actor_rotation(); f=r.get_forward_vector(); f"POS {q.x} {q.y} {q.z} {q.x+f.x*1000} {q.y+f.y*1000} {q.z+f.z*1000}"
