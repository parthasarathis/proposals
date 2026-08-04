from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT=Path(__file__).parent
SRC=ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V3_ANNOTATED.png'
OUT=ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V4_POWER_ANNOTATED.png'
im=Image.open(SRC).convert('RGB')
d=ImageDraw.Draw(im)
font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',20)
bold=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',22)

def arrow(a,b):
    d.line([a,b],fill='black',width=3)
    x,y=b; ax,ay=a; dx=x-ax; dy=y-ay; L=max((dx*dx+dy*dy)**.5,1); ux,uy=dx/L,dy/L
    d.polygon([(x,y),(x-15*ux+7*uy,y-15*uy-7*ux),(x-15*ux-7*uy,y-15*uy+7*ux)],fill='black')

# These leaders identify the 5 V and 3.3 V two-pin power headers shown at the upper and lower left of the controller zone.
d.rounded_rectangle((55,485,280,550),radius=8,fill='white',outline='black',width=2)
d.text((68,494),'200  5 V SUPPLY',font=bold,fill='black')
arrow((280,518),(304,351))
d.rounded_rectangle((55,620,315,685),radius=8,fill='white',outline='black',width=2)
d.text((68,629),'210  3.3 V SUPPLY',font=bold,fill='black')
arrow((315,652),(276,670))

# Extend the reference-numeral key at right without crossing the footer rule.
d.rectangle((1435,900,1745,977),fill='white')
keynum=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',18)
keytext=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',16)
d.text((1440,905),'200',font=keynum,fill='black'); d.text((1515,907),'5 V supply header',font=keytext,fill='black')
d.text((1440,940),'210',font=keynum,fill='black'); d.text((1515,942),'3.3 V supply header',font=keytext,fill='black')
im.save(OUT,dpi=(300,300))
print(OUT)
