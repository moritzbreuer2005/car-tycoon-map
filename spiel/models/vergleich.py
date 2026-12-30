# Vorher/nachher nebeneinander: py -3.12 vergleich.py ziel.png
import sys,importlib.util
from PIL import Image,ImageDraw,ImageFont
from view2 import *; from cars import CARS
sys.path.insert(0,"src_v3"); sp=importlib.util.spec_from_file_location("alt","src_v3/cars.py"); alt=importlib.util.module_from_spec(sp); sp.loader.exec_module(alt)
F=ImageFont.truetype("../design_repo/car-map-design/fonts/Kanit-BlackItalic.ttf",38); pc=[(242,244,250),(63,169,255),(163,73,255),(255,180,0),(255,59,59)]; L=(1,3,6,9); W,H=640,380; S=Image.new("RGB",(W*3,H*4+60),(11,26,60)); d=ImageDraw.Draw(S)
for x,t in enumerate(("VORHER","NACHHER","NACHHER, HINTEN")): d.text((W*x+W/2,30),t,font=F,fill=(255,207,74),anchor="mm")
for k,i in enumerate(L):
    for x,(c,y) in enumerate(((alt.CARS[i],35),(CARS[i],35),(CARS[i],212))): S.paste(around(c,y,14,W=W,H=H,paint=pc[i%5],dist=1.45,ss=1.5),(x*W,60+k*H))
S.save(sys.argv[1])
