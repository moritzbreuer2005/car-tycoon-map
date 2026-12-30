# Bilder fuer die Sonderfarben: Mythic-Rot wird umgefaerbt. Dazu Kacheln fuer den Kalender.
from PIL import Image,ImageDraw,ImageFilter; import colorsys
D="../design_repo/car-map-design/png/"; C=dict(neon="39FF9C",chrome="BFEFFF",lava="FF6A1F",galaxy="FF5FE0")
def recol(im,h):
    t=tuple(int(h[k:k+2],16) for k in(0,2,4)); im=im.convert("RGBA"); q=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=q[x,y]
            if a and r>90 and r>g*1.55 and r>b*1.55 and abs(g-b)<40:
                k=r/255; w=min(g,b)/255; w=max(0,(w-.23)/.77); q[x,y]=tuple(int((c*(1-w)+255*w)*k) for c in t)+(a,)
    return im
O=[]
for n,h in C.items():
    for k in("locked","owned","golden","diamond"): i=recol(Image.open(D+f"menus/tiles/tile_mythic_{k}.png"),h); i.save(f"T_tile_{n}_{k}.png"); O.append(i)
    i=recol(Image.open("../phone_out/T_phone_card_mythic.png"),h); i.save(f"T_phone_card_{n}.png"); O.append(i); i=recol(Image.open(D+"hud/hud_popup_car_mythic.png"),h); i.save(f"T_hud_popup_car_{n}.png"); O.append(i)
# Kalenderblatt 232 x 236: wartet, heute, geholt, Tag 10
S=3
def day(n,top,body,edge,big=False):
    W,H=232,236; im=Image.new("RGBA",(W*S,H*S)); d=ImageDraw.Draw(im); q=lambda *v:[k*S for k in v]
    d.rounded_rectangle(q(0,0,W-1,H-1),26*S,fill="#0B1A3C"); d.rounded_rectangle(q(6,6,W-7,H-9),21*S,fill=edge); d.rounded_rectangle(q(12,12,W-13,H-15),16*S,fill=body)
    d.rounded_rectangle(q(12,12,W-13,66),16*S,fill=top); d.rectangle(q(12,44,W-13,66),fill=top); d.rectangle(q(12,66,W-13,70),fill="#0B1A3C")
    if n=="done": d.line(q(80,136,106,162,156,104),fill="#0B1A3C",width=26*S,joint="curve"); d.line(q(82,138,106,161,154,106),fill="#6BE58A",width=14*S,joint="curve")
    im=im.resize((W,H),Image.LANCZOS); im.save(f"T_phone_day_{n}.png"); O.append(im)
day("wait","#2B4AA8","#182C6B","#4A6BD0"); day("today","#FFB400","#2A56D8","#FFFFFF"); day("done","#149345","#123A3A","#1E8F4E"); day("final","#FF3B8A","#4A1C7A","#FFC93A")
im=Image.new("RGB",(1500,1300),(60,80,120)); x=y=h=0
for i in O:
    i=i.copy(); i.thumbnail((230,230)); 
    if x+i.width>1500: x=0;y+=h+6;h=0
    im.paste(i,(x,y),i); x+=i.width+6; h=max(h,i.height)
im.save("sheet.jpg")
