drop(["Manager","Sounds"]+[f"Plot_{i}" for i in range(1,7)])
for l,c,loc in [("Manager","car_manager",(0,-9700,50)),("Sounds","car_sounds",(300,-9700,50))]+[(f"Plot_{i+1}","car_plot",(300*(i-2),-9900,50)) for i in range(6)]:
    a=S.spawn_actor_from_object(unreal.load_object(None,f"{ROOT}_Verse.{c}"),V(*loc)); a.set_actor_label(l); a.set_folder_path("Verse"); a.set_actor_hidden_in_game(True); a.set_actor_enable_collision(False); out.append(l+" "+a.get_class().get_name())
" | ".join(out)
