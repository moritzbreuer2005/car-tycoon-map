for l in("P1_Sign_Track","P1_Sign_TrackLevel","P1_Sign_Pad"): out+=await set_options(al()[l],{"Outline":"Light"})
"\n".join(out) or "ok"
