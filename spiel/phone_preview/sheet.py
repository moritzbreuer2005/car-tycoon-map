# Uebersicht aller Bilder aus phone_out: py -3.12 sheet.py
import os,glob
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); L=sorted(glob.glob(H+"/../phone_out/*.png")); o=Image.new("RGB",(1800,(len(L)+7)//8*170),(120,130,140)); d=ImageDraw.Draw(o)
for i,f in enumerate(L): a=Image.open(f).convert("RGBA"); a.thumbnail((215,145)); x,y=i%8*225,i//8*170; o.paste(a,(x,y),a); d.text((x,y+150),os.path.basename(f)[2:-4],fill=(255,255,255))
o.save(H+"/_sheet.png")
