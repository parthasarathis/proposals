from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / 'Embedded_Learning_Board_Patent_Working_Note_Complete_V3.docx'
FIG1 = ROOT / 'FIG_1_DETAILED_PATENT_DRAWING_V3_ANNOTATED.png'
FIG2 = ROOT / 'FIG_2_BLOCK_DIAGRAM.png'
FIG3 = ROOT / 'FIG_3_SIMPLIFIED_SCHEMATIC.png'

def shade(cell, color='1F4E78'):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),color); tcPr.append(shd)
def set_cell_text(cell, text, bold=False, color=None, size=8.5):
    cell.text=''; p=cell.paragraphs[0]; r=p.add_run(text); r.bold=bold; r.font.size=Pt(size)
    if color: r.font.color.rgb=RGBColor(*color)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
def caption(doc, text):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(text); r.italic=True; r.font.size=Pt(9)
def bullet(doc, text):
    p=doc.add_paragraph(style='List Bullet'); p.add_run(text)
def setup(doc):
    sec=doc.sections[0]; sec.top_margin=Inches(.7); sec.bottom_margin=Inches(.7); sec.left_margin=Inches(.72); sec.right_margin=Inches(.72)
    styles=doc.styles; styles['Normal'].font.name='Arial'; styles['Normal'].font.size=Pt(10); styles['Normal'].paragraph_format.space_after=Pt(5)
    for name,size,col in [('Heading 1',15,(31,78,121)),('Heading 2',12,(31,78,121))]:
        st=styles[name]; st.font.name='Arial'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor(*col); st.paragraph_format.space_before=Pt(12); st.paragraph_format.space_after=Pt(5)
    h=sec.header.paragraphs[0]; h.text='EMBEDDED LEARNING BOARD | PATENT TECHNICAL WORKING NOTE'; h.runs[0].font.size=Pt(8); h.runs[0].font.color.rgb=RGBColor(80,80,80)
    f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=f.add_run('Technical working draft — verify final jumper map against production netlist before filing.'); r.font.size=Pt(8); r.font.color.rgb=RGBColor(90,90,90)

doc=Document(); setup(doc)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('Embedded Learning Board\nPatent Technical Working Note'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(22); r.font.color.rgb=RGBColor(31,78,121)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('Questions 1–10: operation, connections, and signal flow').italic=True
doc.add_paragraph('Purpose. This document describes the configurable embedded-learning board shown in the attached patent figures. The platform exposes inputs, outputs, displays, communications and sensor terminals through labelled headers so that a user may select and jumper-connect a learning experiment to a compatible microcontroller module.')
doc.add_picture(str(FIG1), width=Inches(6.85)); caption(doc,'FIG. 1 — Detailed board drawing and reference-numeral key.')

doc.add_heading('1. Complete working sequence from power-on to output generation', level=1)
for t in ['Apply 5 V or 3.3 V, as required, and connect all used modules to common ground.', 'Mount a compatible controller module in the Arduino-style microcontroller interface zone and load firmware.', 'Select an input/output experiment and install the required power, ground and signal jumpers.', 'At start-up, firmware configures the selected GPIO, ADC, PWM, I2C, SPI and/or UART resources.', 'The controller samples the selected input, applies the programmed logic, and drives the selected output or communication interface.'] : bullet(doc,t)

doc.add_heading('2. Board power and distribution to each zone', level=1)
doc.add_paragraph('Power is distributed through fixed PCB 5 V, 3.3 V and GND header networks. The user completes module power connections manually with jumper wires. The microcontroller interface receives 5 V/3.3 V/GND/VIN as applicable; input modules receive VCC and GND; and output/display/wireless modules receive the voltage required by their respective interfaces. A 3.3 V-only module must not be powered from 5 V without level and supply verification.')
doc.add_picture(str(FIG3), width=Inches(6.55)); caption(doc,'FIG. 3 — Simplified power and signal schematic. Reference numbers match FIG. 1.')

doc.add_heading('3. Microcontroller selection, mounting and operation', level=1)
doc.add_paragraph('The illustrated interface accepts an Arduino Uno R3 form-factor controller through mating header sockets. The controller is made operational by applying a compatible supply, loading firmware through its standard programming interface, and connecting the selected experiment terminals to the relevant controller headers. The zone-level operation remains the same with another compatible controller; however, firmware pin definitions, supply voltage, logic levels, physical fit, and available ADC/PWM/I2C/SPI/UART functions may differ.')
doc.add_paragraph('Available interface groups include: power (VIN, 5 V, 3.3 V, GND, RESET, IOREF); analog A0–A5; digital D0–D13; UART D0/D1; I2C A4/SDA and A5/SCL; and SPI D10–D13.')

doc.add_heading('4. Terminal connection details', level=1)
doc.add_paragraph('Fixed means a terminal is provided by the PCB footprint or local circuit. Manual means the user selects the final controller connection using a jumper/header. Unless stated otherwise, the ultimate controller pin is firmware-selected.')
rows=[
('Power headers','5V, 3.3V, GND','Fixed distribution; manual module hookup','None shown','Controller power or common ground'),
('LED array / RGB LED','LED1–LED8; R, G, B, common','Manual signals','RGB paths include R9–R11 series resistors','Digital/PWM GPIO; PWM preferred for RGB'),
('KEY1–KEY6','SIG, VCC/GND','Manual signal jumper','1 kΩ resistor-associated switch circuit','Selected digital input'),
('ADC1–ADC3 potentiometers','VCC, GND, WIPER','Manual','Potentiometer voltage divider','Wiper to A0–A5'),
('Joystick','GND, VCC, X, Y, SW','Manual','Internal X/Y potentiometers','X/Y to analog; SW to digital'),
('OLED','SDA, SCL, VCC, GND','Manual','Module level circuit','A4/SDA, A5/SCL or compatible I2C'),
('LCD interface','VSS, VCC, VEE, RS, RW, E, D0–D7, LED+, LED−','Manual','Display-specific contrast/backlight circuit','Selected GPIO'),
('TM1637 / dot matrix','CLK, DIO, VCC, GND; or DIN, CS, CLK','Manual','Driver module as fitted','Two GPIO or SPI-compatible pins'),
('Buzzer','+, −, control','Manual control; fixed local circuit','R7 1 kΩ and Q1 BC547 driver','Digital/PWM output'),
('HC-05 / wireless','STATE, RX, TX, GND, VCC, EN; or CE, SCK, MISO, IRQ, MOSI, CSN, 3V3','Manual','Confirm 3.3 V / logic-level requirements','UART or SPI plus selected GPIO'),
('Keypad / encoder / sensor headers','Rows/columns; CLK/DT/SW; signal/VCC/GND','Manual','Depends on attached module','Selected digital/analog/serial pins'),]
tbl=doc.add_table(rows=1, cols=5); tbl.alignment=WD_TABLE_ALIGNMENT.CENTER; tbl.style='Table Grid'
for c,t in zip(tbl.rows[0].cells,['Module','Terminals','Connection','Intermediate','Controller mapping']): shade(c); set_cell_text(c,t,True,(255,255,255),8)
for row in rows:
    cells=tbl.add_row().cells
    for c,t in zip(cells,row): set_cell_text(c,t,size=7.7)

doc.add_heading('5. Sequence of use of the zones', level=1)
doc.add_paragraph('The usual sequence is: (1) power-management zone, (2) microcontroller interface zone, (3) selected input zone, (4) firmware processing, and (5) selected output/communication zone. Outputs may be initialized during power-up, but their operating state is determined by the processed input or programmed routine.')
doc.add_picture(str(FIG2), width=Inches(6.55)); caption(doc,'FIG. 2 — Functional block diagram. Reference numbers match FIG. 1.')

doc.add_heading('6. User input through each input device', level=1)
for t in ['Pushbuttons change a digital signal state.', 'Potentiometers vary a wiper voltage between ground and VCC.', 'Joystick movement varies X/Y analog voltages; pressing the stick changes SW state.', 'A keypad connects a selected row and column; the controller scans the matrix.', 'A rotary encoder generates CLK/DT pulses and a switch state.', 'An external sensor supplies its corresponding analog, digital, pulse, I2C, SPI or UART signal.']: bullet(doc,t)

doc.add_heading('7. Input signal path to the microcontroller', level=1)
doc.add_paragraph('A module output terminal is connected by a jumper wire to a selected Arduino-style header. Analog values travel to A0–A5; switch, keypad and encoder states travel to digital GPIO; OLED/sensor I2C signals travel to SDA/SCL; UART data travels to TX/RX; and SPI devices travel to SCK, MISO, MOSI and chip-select/control GPIO. Local fixed circuitry is retained in the path where provided, including switch resistors and the buzzer driver.')

doc.add_heading('8. Manual jumper-based wiring and guidance', level=1)
for t in ['Power off the board.', 'Connect module GND to a board GND header.', 'Connect module VCC to the required 5 V or 3.3 V header.', 'Connect signal terminals to the controller pins declared in firmware.', 'Use A0–A5 for analog inputs; SDA/SCL for I2C; D10–D13 for SPI; and TX/RX for UART where appropriate.', 'Check voltage compatibility and confirm firmware pin assignments before power-on.']: bullet(doc,t)

doc.add_heading('9. Processing after input reception', level=1)
doc.add_paragraph('The controller may debounce a switch, sample an analog voltage, decode keypad/encoder activity, convert sensor data, compare against a threshold, execute timing/counting/control logic, format display information, or prepare a communication packet. It then writes digital/PWM signals or sends serial/I2C/SPI data to the selected output interface.')

doc.add_heading('10. Output generation and used output devices', level=1)
doc.add_paragraph('Outputs are generated at the LED array, RGB LED, LCD/OLED interface, TM1637/dot-matrix interface, buzzer driver, wireless interfaces, and external output headers. Example: a potentiometer wiper on A0 may be converted to PWM for RGB LED control; a pushbutton may trigger the BC547-driven buzzer; and joystick X/Y values may be formatted and transmitted to an OLED over I2C.')

doc.add_heading('11. Practical input-process-output examples', level=1)
doc.add_heading('Example 1 — Potentiometer-controlled RGB LED', level=2)
doc.add_paragraph('Input: the ADC1 potentiometer is supplied from VCC and GND, and its wiper is jumper-connected to A0. Processing: firmware samples A0, scales the ADC value to a brightness or colour command, and calculates PWM duty cycles. Output: selected PWM pins drive the RGB LED channels through the provided series resistors R9–R11.')
doc.add_heading('Example 2 — Pushbutton-controlled buzzer', level=2)
doc.add_paragraph('Input: KEY1 signal is jumper-connected to a selected digital input. Processing: firmware debounces the button and selects a tone/timing pattern. Output: a selected controller output drives the buzzer control path; R7 limits transistor base current and Q1 (BC547) switches the buzzer current.')
doc.add_heading('Example 3 — Joystick-controlled OLED display', level=2)
doc.add_paragraph('Input: joystick X and Y terminals are jumper-connected to A0 and A1, and SW to a digital input. Processing: firmware converts the two ADC readings into a cursor or menu position and detects the switch press. Output: the controller transmits the display update through SDA and SCL to the OLED interface.')
doc.add_heading('Example 4 — Keypad-triggered wireless message', level=2)
doc.add_paragraph('Input: keypad row and column terminals are connected to selected GPIO. Processing: firmware scans the matrix, identifies a key sequence, and forms a data packet. Output: the packet is sent through TX/RX to a Bluetooth module or through SPI/control lines to a compatible RF module.')

doc.add_heading('12. Pull-up/pull-down reconfigurable circuit', level=1)
doc.add_paragraph('Each key module, represented by KEY1–KEY6, provides a SIG header and adjacent vertical configuration headers. A user changes the vertical-header VCC/GND arrangement to select the active polarity of the switch circuit. In a pull-up configuration, the resistor-associated SIG node is held at logic HIGH and the pressed key drives it to GND, producing an active-LOW input. In a pull-down configuration, the node is held at logic LOW and the pressed key drives it to VCC, producing an active-HIGH input. Thus the same physical key may be connected to the same selected microcontroller GPIO while the user chooses positive/negative switching polarity by the vertical jumper/header arrangement. The associated 1 kΩ resistor network provides the bias/current-limiting function shown in the schematic.')
if (ROOT/'FIG_5_RECONFIGURABLE_KEY_NO_RESISTORS.png').exists():
    doc.add_picture(str(ROOT/'FIG_5_RECONFIGURABLE_KEY_NO_RESISTORS.png'), width=Inches(6.55)); caption(doc,'FIG. 5 — Reconfigurable key input showing pull-up and pull-down header arrangements.')

doc.add_heading('13. Supporting drawings, schematic and signal flow', level=1)
doc.add_paragraph('The drawing set supports the operation described above: FIG. 1 identifies the physical board zones, controller area, inputs, outputs, power headers and interface groups; FIG. 2 shows the functional signal path; and FIG. 3 shows representative power and electrical connections. The separate 2S battery power-board figure supports the power-source embodiment where the learning board is supplied from a dedicated battery/charging board.')
doc.add_paragraph('Signal flow: Power source → 5 V/3.3 V/GND distribution → mounted microcontroller → selected input header → firmware processing → selected output/display/communication header → output device.')
if (ROOT/'FIG_4_2S_BATTERY_POWER_BOARD.png').exists():
    doc.add_picture(str(ROOT/'FIG_4_2S_BATTERY_POWER_BOARD.png'), width=Inches(6.55)); caption(doc,'FIG. 4 — Two-view patent drawing of the 2S battery power board.')

doc.add_heading('Verification note', level=1)
doc.add_paragraph('Before patent filing or production release, verify any claimed fixed pin-to-pin routing against the final EasyEDA PCB connectivity/netlist. This draft intentionally describes peripheral signal selection as jumper-configurable where the board layout provides headers rather than a confirmed fixed trace.')
doc.save(OUT)
print(OUT)
