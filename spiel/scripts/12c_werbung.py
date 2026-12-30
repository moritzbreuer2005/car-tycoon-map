# py -3.12 12c_werbung.py : Schildbild fuer die Werbeplaetze am Eingang
from PIL import Image,ImageDraw,ImageFont
B="D:/Users/mbreu/Documents/UEFN_Arbeitsdateien/CarRoll/"; im=Image.new("RGBA",(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(im)
o=lambda i,c=110:[(i+c,i),(1920-i-c,i),(1920-i,i+c),(1920-i,1080-i-c),(1920-i-c,1080-i),(i+c,1080-i),(i,1080-i-c),(i,i+c)]
d.polygon(o(6),fill=(14,20,52,255)); d.polygon(o(34),fill=(255,255,255,255)); d.polygon(o(66),fill=(196,32,64,255))
F=lambda s:ImageFont.truetype(B+"design_repo/car-map-design/fonts/Kanit-BlackItalic.ttf",s)
for t,y,s,c in(("YOUR BEST CAR",250,205,(255,255,255,255)),("+5% CASH",555,330,(255,214,64,255)),("PAID ADVERTISING",860,140,(255,255,255,255))): d.text((960,y),t,font=F(s),fill=c,anchor="mm",stroke_width=16,stroke_fill=(14,20,52,255))
im.resize((2048,1024),Image.LANCZOS).save(B+"signs_out/T_sign_werbung.png"); im.resize((800,450)).save(B+"g1.png")
