# Prueft verse/ mit Epics Sprachserver. Die Modelle gibt es dort nicht, deshalb ein Platzhalter; seine eigenen Fehler zaehlen nicht.
# Auch die Bilder CarArt.Textures.T_... werden hier als Platzhalter angelegt, so wie der Code sie benutzt.
# Aufruf: python check.py [eigener_pruefordner] [quellordner statt verse]   (jeder Agent nimmt einen eigenen Ordner)
import os,shutil,subprocess,sys,glob
B=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(B,sys.argv[1] if len(sys.argv)>1 else "chk"); V=os.path.join(B,sys.argv[2] if len(sys.argv)>2 else "verse")
shutil.rmtree(C,ignore_errors=True); os.makedirs(C)
for f in glob.glob(V+"/*.verse"): shutil.copy(f,C)
if not os.path.exists(V+"/car_phone.verse"): shutil.copy(B+"/phone_stub.txt",C+"/car_phone.verse")  # bis das Handy fertig ist
L=["using { /Verse.org/Assets }","CarArt := module:","    Meshes<public> := module:"]+[f"        SM_Car{i}_asset<public>:mesh = external {{}}" for i in range(10)]+[f"        SM_Mini{i}_asset<public>:mesh = external {{}}" for i in range(11)]+[f"        SM_Fx{c}_{r}_asset<public>:mesh = external {{}}" for c in range(10) for r in(3,5,6,7,8)]+["        SM_Fx10_8_asset<public>:mesh = external {}"]+["    Materials<public> := module:"]
L+=[f"        MI_{n}<public> := class(material){{}}" for n in "WheelStill WheelRoll WheelRace Paint_Common Paint_Rare Paint_Epic Paint_Legendary Paint_Mythic Paint_Golden Paint_Diamond Series_Street Series_Drift Series_Sport sign_garage_empty sign_garage_countdown sign_garage_ready sign_garage_locked sign_garage_price sign_auto_pull_on sign_auto_pull_off CarRare CarEpic CarLegendary CarMythic CarFinal Fx FxRainbow FxEpic FxLegendary FxMythic Aura AuraRainbow AuraEpic AuraLegendary AuraMythic".split()+[f"Car{c}_{r}" for c in range(10) for r in(5,6,7,8)]+[f"BoxFx{r}" for r in(5,6,7,8)]]
L+=["        M_Pal<public> := class(material){}"]
import re
T=sorted({n for f in glob.glob(V+"/*.verse") for n in re.findall(r"CarArt\.Textures\.(T_\w+)",open(f,encoding="utf-8").read())})
L+=["    Textures<public> := module:"]+[f"        {n}<public>:texture = external {{}}" for n in T]
open(C+"/zz_stub.verse","w").write("\n".join(L)+"\n")
o=subprocess.run([sys.executable,"C:/Users/mbreu/.claude/skills/uefn-maps/scripts/verse_check.py","--project","Realistics_4v4","--dir",C],capture_output=True,text=True,encoding="utf-8",errors="replace")
R=[l for l in (o.stdout+o.stderr).splitlines() if l.strip()]; E=[l for l in R if not l.startswith("zz_stub")]
print("\n".join(E)); print("Echte Fehler/Warnungen:",sum(" error " in l or " warning " in l for l in E),"| Platzhalter:",len(R)-len(E))
