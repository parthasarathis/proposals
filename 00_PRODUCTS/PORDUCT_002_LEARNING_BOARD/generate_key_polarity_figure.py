from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT=Path(__file__).parent/'FIG_5_KEY_PULLUP_PULLDOWN_EXACT.png'
im=Image.new('RGB',(2400,1500),'white'); d=ImageDraw.Draw(im)
F=lambda n,b=False:ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf' if b else r'C:\Windows\Fonts\arial.ttf',n)
def tx(x,y,s,f,anchor='la'): d.text((x,y),s,font=f,fill='black',anchor=anchor)
def ln(a,b,w=5): d.line([a,b],fill='black',width=w)
def arrow(a,b):
 ln(a,b,4); x,y=b; ax,ay=a; dx=x-ax;dy=y-ay; L=max((dx*dx+dy*dy)**.5,1);ux,uy=dx/L,dy/L;d.polygon([(x,y),(x-22*ux+10*uy,y-22*uy-10*ux),(x-22*ux-10*uy,y-22*uy+10*ux)],fill='black')
def panel(x,title,left,right,idle,pressed):
 d.rounded_rectangle((x,190,x+1000,1220),30,outline='black',width=6);tx(x+500,250,title,F(38,True),'ma')
 # headers
 for xx,label in [(x+130,left),(x+770,right)]:
  d.rectangle((xx,410,xx+90,650),outline='black',width=5)
  for yy in (460,535,610): d.ellipse((xx+34,yy-12,xx+58,yy+12),outline='black',width=3)
  tx(xx+45,370,label,F(28,True),'ma')
 # SIG node, resistor and switch
 tx(x+500,400,'SIG',F(30,True),'ma');d.ellipse((x+480,470,x+520,510),fill='black')
 ln((x+220,535),(x+400,535));
 # resistor
 pts=[(x+400,535),(x+420,515),(x+440,555),(x+460,515),(x+480,555),(x+500,535)];d.line(pts,fill='black',width=5)
 ln((x+500,535),(x+500,490));ln((x+520,490),(x+760,490))
 # switch from node to right
 ln((x+500,490),(x+590,650));ln((x+590,650),(x+770,650));d.ellipse((x+575,635,x+605,665),outline='black',width=4)
 tx(x+450,720,'MOMENTARY KEY SWITCH',F(24),'ma');tx(x+450,570,'BIAS RESISTOR',F(22),'ma')
 tx(x+500,850,f'Idle: SIG = {idle}',F(30,True),'ma');tx(x+500,910,f'Pressed: SIG = {pressed}',F(30,True),'ma')
 tx(x+500,1030,'Move/interchange VCC and GND on the two\nvertical configuration headers to change polarity.',F(24),'ma')
panel(120,'PULL-UP CONFIGURATION', 'VCC','GND','HIGH','LOW')
panel(1280,'PULL-DOWN CONFIGURATION', 'GND','VCC','LOW','HIGH')
tx(1200,1370,'FIG. 5 — RECONFIGURABLE KEY INPUT POLARITY',F(38,True),'ma')
im.save(OUT,dpi=(300,300));print(OUT)
