from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path(__file__).parent
W, H = 2400, 1800
INK, PAPER = (18, 18, 18), (255, 255, 252)

def font(size, bold=False):
    paths = [r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
             r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"]
    for p in paths:
        if Path(p).exists(): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F18,F24,F30,F40,F52 = font(18),font(24),font(30),font(40,True),font(52,True)

def page():
    im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
    d.rectangle((55,55,W-55,H-55),outline=INK,width=4)
    return im,d
def txt(d, xy, s, f=F24, anchor=None):
    if '\n' in s: d.multiline_text(xy,s,font=f,fill=INK,anchor=anchor,align='center',spacing=4)
    else: d.text(xy,s,font=f,fill=INK,anchor=anchor)
def line(d, pts, w=4): d.line(pts,fill=INK,width=w,joint='curve')
def box(d, r, label, num=None, radius=18):
    d.rounded_rectangle(r,radius=radius,outline=INK,width=5)
    x1,y1,x2,y2=r; txt(d,((x1+x2)//2,(y1+y2)//2),label,F30,'mm')
    if num is not None:
        d.ellipse((x1+16,y1+14,x1+68,y1+66),outline=INK,width=3)
        txt(d,(x1+42,y1+40),str(num),F24,'mm')
def arrow(d,a,b,w=4):
    line(d,[a,b],w); x,y=b; px,py=a; dx,dy=x-px,y-py; L=max((dx*dx+dy*dy)**.5,1); ux,uy=dx/L,dy/L
    p1=(x-24*ux+11*uy,y-24*uy-11*ux); p2=(x-24*ux-11*uy,y-24*uy+11*ux)
    d.polygon([b,p1,p2],fill=INK)
def header(d, fig, title):
    txt(d,(120,110),f'FIG. {fig}',F52); txt(d,(W-120,120),title,F30,'ra')
def footer(d, caption): txt(d,(W//2,H-105),caption,F24,'ma')

def fig1():
    im,d=page(); header(d,1,'EMBEDDED LEARNING BOARD — PERSPECTIVE PLAN VIEW')
    # board outline
    board=(170,250,2230,1500); d.rounded_rectangle(board,40,outline=INK,width=8)
    for x,y in [(215,295),(2185,295),(215,1455),(2185,1455)]: d.ellipse((x-16,y-16,x+16,y+16),outline=INK,width=4)
    # controller
    box(d,(270,420,950,1190),'MICROCONTROLLER\nMODULE RECEPTACLE',110)
    for y in (510,610,710,810,910,1010,1110):
        d.ellipse((315,y,335,y+20),fill=INK); d.ellipse((885,y,905,y+20),fill=INK)
    # display
    box(d,(1280,340,2050,570),'',120)
    txt(d,(1450,405),'DISPLAY\nINTERFACES',F24,'mm')
    d.rectangle((1630,385,1980,520),outline=INK,width=4); txt(d,(1805,455),'LCD / OLED',F18,'mm')
    # sensor area
    box(d,(1120,670,1800,1010),'',130)
    txt(d,(1460,730),'SENSOR INTERFACE CONNECTORS',F24,'ma')
    for x in range(1190,1730,85): d.rectangle((x,780,x+28,935),outline=INK,width=3)
    # joystick
    box(d,(1140,1080,1730,1390),'',140)
    txt(d,(1240,1230),'MANUAL INPUT\nJOYSTICK',F24,'mm')
    d.ellipse((1370,1130,1590,1350),outline=INK,width=4); line(d,[(1480,1160),(1480,1320)],3); line(d,[(1400,1240),(1560,1240)],3)
    # LEDs and buttons
    box(d,(270,270,1040,370),'',150)
    for x in range(330,985,85): d.ellipse((x,285,x+38,323),outline=INK,width=3)
    txt(d,(655,345),'LED OUTPUT ARRAY',F18,'ma')
    for i,x in enumerate(range(265,1040,125),1):
        d.rectangle((x,1285,x+95,1455),outline=INK,width=4); d.ellipse((x+25,1330,x+70,1375),outline=INK,width=3)
        txt(d,(x+48,1475),f'{160+i-1}',F18,'ma')
    txt(d,(650,1250),'USER SWITCHES',F24,'ma')
    # right modules
    box(d,(1870,650,2160,900),'',170); txt(d,(2015,700),'ULTRASONIC\nSENSOR',F18,'mm'); d.ellipse((1900,765,1975,840),outline=INK,width=4); d.ellipse((2045,765,2120,840),outline=INK,width=4)
    box(d,(1870,980,2160,1175),'WIRELESS\nCOMMUNICATION',180)
    box(d,(1870,1240,2160,1410),'',190); txt(d,(2020,1340),'KEYPAD / DOT\nMATRIX INTERFACE',F18,'mm')
    # Pointer reference text
    for a,b,n in [((1010,560),(1110,560),'100'),((1060,1180),(1125,1180),'100')]: arrow(d,a,b,3); txt(d,((a[0]+b[0])//2,a[1]-28),n,F18,'ma')
    footer(d,'PLAN VIEW OF EMBEDDED LEARNING BOARD (100)')
    im.save(OUT/'FIG_1_PATENT_BOARD.png',dpi=(300,300))

def fig2():
    im,d=page(); header(d,2,'FUNCTIONAL BLOCK DIAGRAM')
    box(d,(900,710,1500,1040),'MICROCONTROLLER\nMODULE',120)
    box(d,(190,300,650,510),'POWER INPUT\nAND REGULATION')
    box(d,(190,660,650,870),'USER INPUTS\nBUTTONS 170 • JOYSTICK 160',170)
    box(d,(190,1020,650,1230),'ANALOG INPUTS\nPOTENTIOMETERS',180)
    box(d,(1750,285,2210,495),'VISUAL OUTPUTS\nLED ARRAY • RGB LED',110)
    box(d,(1750,610,2210,820),'DISPLAY HEADER 130\nLCD • OLED INTERFACE 140',130)
    box(d,(1750,935,2210,1145),'SENSOR INTERFACE\nCONNECTORS',150)
    box(d,(1750,1260,2210,1470),'AUXILIARY I/O\nWIRELESS • KEYPAD • MATRIX',190)
    for a,b,label in [((650,405),(900,780),'POWER'),((650,765),(900,830),'DIGITAL I/O'),((650,1125),(900,925),'ANALOG I/O'),((1500,790),(1750,390),'OUTPUT'),((1500,850),(1750,715),'I2C / SERIAL'),((1500,920),(1750,1040),'SENSOR I/O'),((1500,970),(1750,1360),'SPI / UART')]:
        arrow(d,a,b); txt(d,((a[0]+b[0])//2,(a[1]+b[1])//2-28),label,F18,'ma')
    footer(d,'FUNCTIONAL INTERCONNECTIONS OF THE EMBEDDED LEARNING BOARD')
    im.save(OUT/'FIG_2_BLOCK_DIAGRAM.png',dpi=(300,300))

def fig3():
    im,d=page(); header(d,3,'SIMPLIFIED ELECTRICAL SCHEMATIC')
    # controller
    d.rectangle((920,480,1480,1270),outline=INK,width=6); txt(d,(1200,560),'MICROCONTROLLER 120',F40,'ma')
    pinsL=['5V','GND','A0–A5','D2–D7','SDA','SCL']; pinsR=['D8–D13','TX/RX','SPI','I2C','PWM','GND']
    for i,p in enumerate(pinsL):
        y=670+i*85; line(d,[(820,y),(920,y)],4); txt(d,(805,y),p,F24,'ra')
    for i,p in enumerate(pinsR):
        y=670+i*85; line(d,[(1480,y),(1580,y)],4); txt(d,(1595,y),p,F24)
    # Power rail and symbols
    txt(d,(220,250),'POWER SUPPLY',F30); line(d,[(220,330),(730,330)],5); txt(d,(230,300),'+5V',F24); line(d,[(220,390),(730,390)],5); txt(d,(230,425),'GND',F24)
    line(d,[(730,330),(730,670),(820,670)],4); line(d,[(730,390),(730,1095),(820,1095)],4)
    # Outputs right
    for y,label in [(670,'LED ARRAY 110'),(755,'RGB LED 110'),(840,'DISPLAY HEADER 130 / LCD-OLED 140'),(925,'DOT MATRIX 190'),(1010,'BUZZER 190'),(1095,'AUXILIARY / WIRELESS I/O 190')]:
        line(d,[(1580,y),(1810,y)],4); d.rectangle((1810,y-34,2180,y+34),outline=INK,width=4); txt(d,(1995,y),label,F24,'mm')
    # Inputs left
    for y,label in [(755,'BUTTONS 170'),(840,'KEYPAD 190'),(925,'JOYSTICK 160'),(1010,'POTENTIOMETERS 180'),(1095,'SENSOR PORTS 150')]:
        d.rectangle((220,y-34,650,y+34),outline=INK,width=4); txt(d,(435,y),label,F24,'mm'); line(d,[(650,y),(820,y)],4)
    # reference & note
    txt(d,(1200,1420),'Representative connections; individual ports may be selectively coupled.',F24,'ma')
    footer(d,'SIMPLIFIED SCHEMATIC SHOWING POWER, CONTROL, INPUT, OUTPUT AND COMMUNICATION PATHS')
    im.save(OUT/'FIG_3_SIMPLIFIED_SCHEMATIC.png',dpi=(300,300))

if __name__ == '__main__':
    fig1(); fig2(); fig3()
    print('Generated FIG_1_PATENT_BOARD.png, FIG_2_BLOCK_DIAGRAM.png, FIG_3_SIMPLIFIED_SCHEMATIC.png')
