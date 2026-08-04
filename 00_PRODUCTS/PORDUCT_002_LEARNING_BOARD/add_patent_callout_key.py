from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

SRC = Path(r"C:\Users\pss-41\.codex\generated_images\019fcb39-bba6-75e3-a7b6-d76c117645c9\exec-f8400583-323d-45b4-88a3-d1de7d953b84.png")
OUT = Path(__file__).parent / "FIG_1_DETAILED_PATENT_DRAWING_V3_ANNOTATED.png"

def f(size, bold=False):
    name = r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"
    return ImageFont.truetype(name, size)

source = Image.open(SRC).convert("RGB")
canvas = Image.new("RGB", (1790, source.height), "white")
canvas.paste(source, (0, 0))
d = ImageDraw.Draw(canvas)
d.line((1405, 65, 1405, 1085), fill="black", width=2)
d.text((1440, 85), "REFERENCE NUMERALS", font=f(23, True), fill="black")
d.line((1440, 125, 1740, 125), fill="black", width=2)

items = [
    ("100", "Embedded learning board"),
    ("110", "LED control array"),
    ("120", "Microcontroller module area"),
    ("130", "Display interface header"),
    ("140", "LCD / OLED interface"),
    ("150", "Sensor interface connectors"),
    ("160", "Joystick module"),
    ("170", "User pushbutton array"),
    ("180", "ADC potentiometer controls"),
    ("190", "Keypad, matrix and auxiliary I/O"),
]
y = 165
for number, label in items:
    d.text((1440, y), number, font=f(22, True), fill="black")
    d.text((1515, y+2), label, font=f(19), fill="black")
    y += 78

d.line((1440, 980, 1740, 980), fill="black", width=2)
d.multiline_text((1440, 1005), "FIG. 1 — DETAILED PATENT DRAWING\nAnnotated reference key", font=f(16), fill="black", spacing=5)
canvas.save(OUT, dpi=(300, 300))
print(OUT)
