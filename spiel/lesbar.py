# Schildbilder so gross zeigen, wie sie bei 1080p (Spielkamera 80 Grad breit) aus der typischen Entfernung ankommen
from PIL import Image,ImageDraw
import math
S=[("truck_luck",240,650),("rebirth",270,650),("bigger_track",270,650),("seats",270,650),("luck_x2",162,650),("auto_pull_off",172,650),("cash_pad",214,900),("car_counter",190,1100),("parking",190,1100),("free_gift",190,650),("legendary_in",124,650),("mythic_in",124,650),("garage_empty",210,900),("garage_price",210,900),("golden_convoy",300,900),("drag_race",370,900)]
k=960/math.tan(math.radians(40)); W=Image.new("RGB",(1500,1500),(150,190,220)); d=ImageDraw.Draw(W); x=y=8; hm=0
for n,h,dist in S:
    H=int(k*h/dist); im=Image.open(f"signs_out/T_sign_{n}.png").resize((H*16//9,H),Image.LANCZOS)
    if x+im.width>1490: x=8; y+=hm+22; hm=0
    W.paste(im,(x,y),im); d.text((x,y+H+2),f"{n} {H}px {dist/100}m",fill=(0,0,0)); x+=im.width+12; hm=max(hm,H)
W.crop((0,0,1500,min(1500,y+hm+24))).save("lesbar.png")
