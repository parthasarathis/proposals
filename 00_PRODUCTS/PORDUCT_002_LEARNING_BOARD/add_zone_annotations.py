from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT=Path(__file__).parent
SRC=ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V4_POWER_ANNOTATED.png'
OUT=ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V5_ZONE_ANNOTATED.png'
im=Image.open(SRC).convert('RGB')
d=ImageDraw.Draw(im)
bold=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',22)
small=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',16)

def tag(rect, number, title, target):
    x1,y1,x2,y2=rect
    d.rounded_rectangle(rect,radius=8,fill='white',outline='black',width=2)
    d.ellipse((x1+8,y1+8,x1+40,y1+40),outline='black',width=2)
    d.text((x1+18,y1+10),str(number),font=bold,fill='black')
    d.text((x1+50,y1+14),title,font=bold,fill='black')
    sx=(x1+x2)//2; sy=y2
    d.line([(sx,sy),target],fill='black',width=2)

# Zone labels follow the user's physical PCB zoning: 1 output, 2 input, 3 power, 4 controller.
tag((1030,140,1270,192),1,'OUTPUT ZONE',(1100,290))
tag((850,875,1080,927),2,'INPUT ZONE',(950,785))
tag((575,430,790,482),3,'POWER ZONE',(670,540))
tag((370,500,665,552),4,'MICROCONTROLLER ZONE',(445,465))

im.save(OUT,dpi=(300,300))
print(OUT)
