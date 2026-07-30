import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

pdf_filename = "/Users/admin/Desktop/COMPANY/UDYOG/UDYOGTECH_SYNAPSE_2026_MASTER_PROPOSAL.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=letter, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=18,
    leading=22,
    textColor=colors.HexColor('#0E7490'),
    alignment=1,
    spaceAfter=6
)

subtitle_style = ParagraphStyle(
    'DocSubTitle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=10,
    leading=14,
    textColor=colors.HexColor('#334155'),
    alignment=1,
    spaceAfter=12
)

h1_style = ParagraphStyle(
    'Heading1_Custom',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=16,
    textColor=colors.HexColor('#0F172A'),
    spaceBefore=10,
    spaceAfter=6
)

h2_style = ParagraphStyle(
    'Heading2_Custom',
    parent=styles['Heading3'],
    fontName='Helvetica-Bold',
    fontSize=10.5,
    leading=13,
    textColor=colors.HexColor('#0E7490'),
    spaceBefore=8,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'Body_Custom',
    parent=styles['BodyText'],
    fontName='Helvetica',
    fontSize=9,
    leading=12.5,
    textColor=colors.HexColor('#1E293B'),
    spaceAfter=5
)

bullet_style = ParagraphStyle(
    'Bullet_Custom',
    parent=body_style,
    leftIndent=12,
    bulletIndent=4,
    spaceAfter=3
)

table_text = ParagraphStyle(
    'TableText',
    parent=body_style,
    fontSize=8,
    leading=10.5,
    spaceAfter=0
)

table_header = ParagraphStyle(
    'TableHeader',
    parent=body_style,
    fontName='Helvetica-Bold',
    fontSize=8,
    leading=10.5,
    textColor=colors.white,
    spaceAfter=0
)

elements = []

# Title Block
elements.append(Paragraph("UdyogTech Synapse 2026 -- Master Proposal", title_style))
elements.append(Paragraph("<b>Sovereign Industry 5.0 Cyber-Physical WSN Platform</b><br/>Hardware-Encrypted (HSM) Multi-Protocol Edge Nodes (LoRaWAN / nRF24L01+ / Private 5G URLLC) with Vishvasya NBF Lite Blockchain & Enterprise DApp", subtitle_style))
elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0E7490'), spaceAfter=10))

# Metadata Box
meta_data = [
    [Paragraph("<b>Proposal ID:</b> UDYOG-SYNAPSE-2026-199", table_text), Paragraph("<b>Grant Ask:</b> ₹1.99 Crore (₹199 Lakhs)", table_text)],
    [Paragraph("<b>Target Category:</b> AI-Based Inspection & Smart Factories", table_text), Paragraph("<b>Duration:</b> 2 Years (24 Months)", table_text)],
    [Paragraph("<b>Sponsoring Agency:</b> DST / NM-ICPS / IHFC (IIT Delhi)", table_text), Paragraph("<b>Target TRL:</b> TRL 5 (Validated Prototype)", table_text)]
]
t_meta = Table(meta_data, colWidths=[270, 270])
t_meta.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F1F5F9')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
    ('PADDING', (0,0), (-1,-1), 5),
]))
elements.append(t_meta)
elements.append(Spacer(1, 10))

# Section 1: Executive Summary
elements.append(Paragraph("1. Executive Summary & Industry 5.0 Vision", h1_style))
elements.append(Paragraph("While Industry 4.0 prioritized hyper-connectivity, central data aggregation, and basic machine-to-machine (M2M) automation, it introduced critical vulnerabilities in industrial control systems: (1) <i>Cyber-Physical Spoofing</i> due to unencrypted edge sensors; (2) <i>Prohibitive Gateway Costs</i> ($1,500+ x86 gateways pricing out MSMEs); and (3) <i>Central Database Tampering</i> of audit logs for environmental emissions and machinery safety.", body_style))
elements.append(Paragraph("<b>Industry 5.0</b> shifts focus from pure automation to <b>Human-Centricity, Environmental Resilience, Sustainability, and Safe Human-Robot Collaboration (Cobotics)</b>. This project delivers a 100% indigenous, sovereign zero-trust solution combining hardware encryption chips, tri-protocol wireless stacks, National Blockchain Framework integration, and an enterprise glassmorphic React DApp UI.", body_style))

# Section 2: Technical Images
elements.append(Paragraph("2. System Hardware & Smart Factory DApp Visuals", h1_style))
img_pcb_path = "/Users/admin/.gemini/antigravity-ide/brain/8c8c1fd5-c4c1-42bd-a129-259bec27e0ee/indigenous_wsn_pcb_node.png"
img_factory_path = "/Users/admin/.gemini/antigravity-ide/brain/8c8c1fd5-c4c1-42bd-a129-259bec27e0ee/industry_50_smart_factory_dapp.png"

if os.path.exists(img_pcb_path) and os.path.exists(img_factory_path):
    img_pcb = Image(img_pcb_path, width=3.5*inch, height=3.5*inch)
    img_factory = Image(img_factory_path, width=3.5*inch, height=3.5*inch)
    t_imgs = Table([[img_pcb, img_factory], [Paragraph("<b>Fig 1. Custom IP67 Industrial PCB Node</b><br/>Features RP2040 MCU, ATECC608B HSM, SX1262 LoRaWAN, nRF24L01+, & Quectel 5G URLLC.", table_text), Paragraph("<b>Fig 2. Industry 5.0 Factory Floor & DApp</b><br/>Human-Cobot collaboration with live <1ms 5G URLLC latency & NBF transaction stream.", table_text)]], colWidths=[270, 270])
    t_imgs.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t_imgs)

elements.append(Spacer(1, 10))

# Section 3: Non-Chinese BOM
elements.append(Paragraph("3. Non-Chinese Hardware Bill of Materials (BOM)", h1_style))
bom_data = [
    [Paragraph("Component Type", table_header), Paragraph("Part Number", table_header), Paragraph("Manufacturer & Fab Location", table_header), Paragraph("Function", table_header)],
    [Paragraph("Main MCU", table_text), Paragraph("RP2040 / SAM E54", table_text), Paragraph("Raspberry Pi (UK) / Microchip (USA)", table_text), Paragraph("Core sensor execution & MicroPython HAL", table_text)],
    [Paragraph("Hardware Security Module", table_text), Paragraph("ATECC608B", table_text), Paragraph("Microchip Technology (USA)", table_text), Paragraph("Hardware ECDSA P-256 signing & SHA-256", table_text)],
    [Paragraph("LoRaWAN Transceiver", table_text), Paragraph("SX1262", table_text), Paragraph("Semtech Corporation (USA)", table_text), Paragraph("Long-range telemetry up to 15 km", table_text)],
    [Paragraph("2.4GHz RF Transceiver", table_text), Paragraph("nRF24L01+", table_text), Paragraph("Nordic Semiconductor (Norway)", table_text), Paragraph("Ultra-low-power local machine mesh", table_text)],
    [Paragraph("Private 5G URLLC Module", table_text), Paragraph("RM500Q-GL", table_text), Paragraph("Quectel / Qualcomm (USA Fab)", table_text), Paragraph("Sub-millisecond human-cobot safety", table_text)],
]
t_bom = Table(bom_data, colWidths=[100, 110, 150, 180])
t_bom.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0E7490')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#0E7490')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('PADDING', (0,0), (-1,-1), 4),
]))
elements.append(t_bom)
elements.append(Spacer(1, 10))

# Section 4: Tri-Protocol Communications
elements.append(Paragraph("4. Tri-Protocol Industrial Wireless Communications", h1_style))
elements.append(Paragraph("• <b>LoRaWAN (Semtech SX1262)</b>: Long-range remote monitoring (865-867 MHz India Band) up to 15 km for environmental effluent and storage tanks.", bullet_style))
elements.append(Paragraph("• <b>nRF24L01+ Mesh</b>: 2.4 GHz ultra-low-power high-speed local intra-factory sensor mesh operating at up to 2 Mbps.", bullet_style))
elements.append(Paragraph("• <b>Private 5G URLLC</b>: Connected to on-premise 5G Private Network (Open5GS UPF core) delivering sub-millisecond (<1 ms) round-trip latency and 99.999% reliability for human-robot emergency safety interlocks.", bullet_style))

elements.append(Spacer(1, 10))

# Section 5: Rebalanced Budget
elements.append(Paragraph("5. Rebalanced DST-Compliant Budget Breakdown (₹1.99 Crore Ask)", h1_style))
elements.append(Paragraph("The financial plan strictly aligns with DST Office Memorandum manpower ceilings (prohibiting PI salaries) and PAMC evaluation benchmarks prioritizing capital equipment and pilot deployment:", body_style))

budget_data = [
    [Paragraph("Budget Head", table_header), Paragraph("Y1-H1", table_header), Paragraph("Y1-H2", table_header), Paragraph("Y2-H1", table_header), Paragraph("Y2-H2", table_header), Paragraph("Total Ask (₹)", table_header), Paragraph("% Share", table_header)],
    [Paragraph("1. Equipment & Capital Testbeds", table_text), Paragraph("₹50.0 L", table_text), Paragraph("₹25.0 L", table_text), Paragraph("₹15.0 L", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹98.0 Lakhs", table_text), Paragraph("49.2%", table_text)],
    [Paragraph("2. Consumables & Field Pilots", table_text), Paragraph("₹12.0 L", table_text), Paragraph("₹13.0 L", table_text), Paragraph("₹12.0 L", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹45.0 Lakhs", table_text), Paragraph("22.6%", table_text)],
    [Paragraph("3. Manpower (DST Norms)", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹8.0 L", table_text), Paragraph("₹32.0 Lakhs", table_text), Paragraph("16.1%", table_text)],
    [Paragraph("4. Testing & CERT-In Audit", table_text), Paragraph("₹2.0 L", table_text), Paragraph("₹3.0 L", table_text), Paragraph("₹4.5 L", table_text), Paragraph("₹4.5 L", table_text), Paragraph("₹14.0 Lakhs", table_text), Paragraph("7.0%", table_text)],
    [Paragraph("5. Travel, Admin & Contingency", table_text), Paragraph("₹2.5 L", table_text), Paragraph("₹2.5 L", table_text), Paragraph("₹2.5 L", table_text), Paragraph("₹2.5 L", table_text), Paragraph("₹10.0 Lakhs", table_text), Paragraph("5.1%", table_text)],
    [Paragraph("<b>TOTAL HALF-YEARLY ASK</b>", table_header), Paragraph("<b>₹74.5 L</b>", table_header), Paragraph("<b>₹51.5 L</b>", table_header), Paragraph("<b>₹42.0 L</b>", table_header), Paragraph("<b>₹31.0 L</b>", table_header), Paragraph("<b>₹1.99 Crore</b>", table_header), Paragraph("<b>100.0%</b>", table_header)],
]
t_budget = Table(budget_data, colWidths=[150, 60, 60, 60, 60, 90, 60])
t_budget.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F172A')),
    ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor('#0E7490')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#0F172A')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('PADDING', (0,0), (-1,-1), 4),
]))
elements.append(t_budget)

elements.append(Spacer(1, 10))

# Section 6: Slide 15 Matrix
elements.append(Paragraph("6. Portal Master Summary Matrix (Slide 15 Template)", h1_style))
matrix_data = [
    [Paragraph("S.No.", table_header), Paragraph("Portal Parameter", table_header), Paragraph("Response / Value", table_header)],
    [Paragraph("1", table_text), Paragraph("No. of Inventors", table_text), Paragraph("3", table_text)],
    [Paragraph("2", table_text), Paragraph("Total Market Size", table_text), Paragraph("$350+ Billion Global Industry 5.0 & Cyber-Physical Systems Market", table_text)],
    [Paragraph("3", table_text), Paragraph("Novelty in Idea", table_text), Paragraph("Hardware-Encrypted (HSM) multi-protocol telemetry natively linked to Vishvasya NBF Lite for sub-millisecond human-cobot safety & zero-trust auditability.", table_text)],
    [Paragraph("4", table_text), Paragraph("Funding Till Now", table_text), Paragraph("₹0 (Self-funded TRL 5 functional prototype)", table_text)],
    [Paragraph("5", table_text), Paragraph("Patent Filed / Granted", table_text), Paragraph("Drafted / Pending Submission | Patent Granted: No", table_text)],
    [Paragraph("6", table_text), Paragraph("Expectation from IHFC", table_text), Paragraph("<b>199 Lacs (₹1.99 Crore)</b>", table_text)],
    [Paragraph("7", table_text), Paragraph("Mentor & Affiliation", table_text), Paragraph("[IIT Delhi Faculty / Domain Expert Name & Email]", table_text)],
    [Paragraph("8", table_text), Paragraph("Mentor Contribution", table_text), Paragraph("Technical guidance on Cyber-Physical System safety protocols & NBF architecture.", table_text)],
]
t_matrix = Table(matrix_data, colWidths=[35, 145, 360])
t_matrix.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0E7490')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#0E7490')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('PADDING', (0,0), (-1,-1), 4),
]))
elements.append(t_matrix)

# Build Document
doc.build(elements)
print("PDF generated successfully:", pdf_filename)
