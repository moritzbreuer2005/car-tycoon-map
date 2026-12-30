# zwei Seiten uebereinander: py -3.12 pair.py home cars
import sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); L=[Image.open(f"{H}/{n}.png") for n in sys.argv[1:]]; L=[i.crop(((i.width-1440)//2,140,(i.width+1440)//2,1060)) for i in L]
o=Image.new("RGB",(1440,920*len(L))); [o.paste(i,(0,920*k)) for k,i in enumerate(L)]; o.save(H+"/_pair.png")
