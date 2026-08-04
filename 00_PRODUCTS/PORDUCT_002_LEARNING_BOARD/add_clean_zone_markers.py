from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT=Path(__file__).parent
src=Image.open(ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V4_POWER_ANNOTATED.png').convert('RGB')
im=Image.new('RGB',(src.width,src.height+105),'white'); im.paste(src,(0,0))
d=ImageDraw.Draw(im)
bold=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',22)
text=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',18)

def marker(x,y,n):
    d.ellipse((x,y,x+42,y+42),fill='white',outline='black',width=3)
    d.text((x+13,y+8),str(n),font=bold,fill='black')

# Uniform circled markers; each is positioned in spare space within the corresponding PCB zone.
marker(1050,300,1)  # output zone
marker(1015,780,2)  # input zone
marker(650,550,3)   # power/header zone
marker(455,520,4)   # microcontroller zone

d.line((55,1155,1735,1155),fill='black',width=2)
d.text((70,1170),'ZONE IDENTIFICATION:',font=bold,fill='black')
legend=[('1','Output zone'),('2','Input zone'),('3','Power zone'),('4','Microcontroller zone')]
x=340
for n,label in legend:
    marker(x,1162,n); d.text((x+52,1173),label,font=text,fill='black'); x += 340
im.save(ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V6_CLEAN_ZONE_MARKERS.png',dpi=(300,300))
print(ROOT/'FIG_1_DETAILED_PATENT_DRAWING_V6_CLEAN_ZONE_MARKERS.png')
