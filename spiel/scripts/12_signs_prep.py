# py -3.12 12_signs_prep.py : verkleinert die Schilderbilder auf 1024x512 und schreibt die Bildflaeche SM_SignFace.obj
import glob,os
from PIL import Image,ImageDraw
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"; O=B+"signs_out/"; os.makedirs(O,exist_ok=True)
for f in glob.glob(B+"design_repo/car-map-design/png/signs/sign_*.png"):
    n=os.path.basename(f)[:-4].replace("-","_"); im=Image.open(f).convert("RGBA")
    if n=="sign_luck_x2": ImageDraw.Draw(im).rectangle((885,768,1360,862),fill=(14,30,77,255)) # "TIME LEFT" weg: dort steht auch der Preis
    im.resize((1024,512),Image.LANCZOS).save(O+f"T_{n}.png")
# 100 breit, 56.25 hoch, schaut nach +X. UE spiegelt Y beim Import; Spiegelschrift im Editor pruefen, sonst u tauschen
for i in range(1,7): Image.open(B+f"design_repo/car-map-design/png/signs/numbers/garage_number_{i}.png").convert("RGBA").resize((256,256),Image.LANCZOS).save(O+f"T_sign_number_{i}.png")
w,h=50,28.125; v=[(0,w,-h),(0,-w,-h),(0,-w,h),(0,w,h)]
open(O+"SM_SignFace.obj","w").write("o SignFace\nusemtl Face\n"+"".join("v 0 %g %g\n"%(-y,z) for _,y,z in v)+"vt 0 0\nvt 1 0\nvt 1 1\nvt 0 1\nvn 1 0 0\nf 1/1/1 2/2/1 3/3/1 4/4/1\n")
print(len(os.listdir(O)),"Dateien")
