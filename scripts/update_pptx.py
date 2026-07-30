import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = pptx.Presentation("IHFC PPT KrishiTech Synapse PPT.pptx")
print(f"Loaded presentation with {len(prs.slides)} slides.")

# Slide 1: Cover slide
s1 = prs.slides[0]
for shape in s1.shapes:
    if shape.has_text_frame:
        txt = shape.text_frame.text
        if "Inventors Names" in txt:
            shape.text_frame.text = "Inventors: [Applicant Name], [Co-Founders / Co-PIs]\nDesignation: Founder / Lead Architect\nOrganization: UdyogTech Synapse Innovators"
        elif "Title of Prototype" in txt:
            shape.text_frame.text = "Tamper-Proof Cyber-Physical IoT Sensing Platform for Smart Factories Powered by Vishvasya NBF Lite Blockchain & Raspberry Pi Pico 2 W"

# Slide 2: Problem
s2 = prs.slides[1]
for shape in s2.shapes:
    if shape.has_text_frame:
        txt = shape.text_frame.text
        if "Problem" in txt:
            pass
        else:
            tf = shape.text_frame
            tf.text = "1. Critical Cyber-Physical Vulnerabilities in Smart Factories:\n   • Industrial IoT sensors stream unencrypted telemetry vulnerable to tampering and rogue data insertion.\n   • Retroactive database tampering compromises safety, quality, and environmental compliance.\n\n2. High Cost of Secure Gateways:\n   • Existing secure gateways rely on expensive x86 industrial PCs ($1,500+ / ₹1.2+ Lakhs per node), pricing out MSMEs.\n\n3. Audit & Regulatory Compliance Friction:\n   • Environmental discharge logs (water effluent pH, turbidity) and safety records are stored in editable databases without cryptographic verification."

# Slide 3: Technology details
s3 = prs.slides[2]
for shape in s3.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        txt = tf.text
        if "TRL:" in txt or "Status of Patent" in txt or "Details of Technology" in txt:
            tf.text = "Details of Technology / Product / Prototype\n\n• Current TRL: TRL 5 (Validated end-to-end prototype on testbed streaming Pico 2 W telemetry to NBF Lite)\n• Status of Patent: Applied / Draft Pending\n• Patent No.: Draft Phase (Indian Patent Office)\n• Application Domain: AI-Based Inspection, Quality, Safety & Smart Factories / Smart Manufacturing\n• Previous funding received / Applied: ₹0 (100% Self-Funded R&D)\n• Core Architecture: MicroPython Raspberry Pi Pico 2 W edge node + Flask Socket.IO gateway + Vishvasya NBF Lite Blockchain + Glassmorphic React Dashboard"

# Slide 4: Novelty
s4 = prs.slides[3]
for shape in s4.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        if "Novelty" in tf.text or len(tf.text) > 0:
            tf.text = "Novelty of Technology Over Available Market Options\n\n1. Microcontroller Zero-Trust Hashing: SHA-256 state digest creation directly on the $6 Raspberry Pi Pico 2 W chip before network transmission.\n2. Native Vishvasya NBF Integration: Built-in compliance with MeitY National Blockchain Framework (NBF Lite).\n3. Dual-Domain Industrial Adaptability: Dynamic runtime switching between Factory Air Quality and Industrial Water Discharge metrics.\n4. Disruptive Cost Advantage: Replaces $1,500 enterprise gateways with ultra-low-power ₹1,500 edge nodes."

# Slide 5: Competitors
s5 = prs.slides[4]
for shape in s5.shapes:
    if shape.has_text_frame and "Competitors" in shape.text_frame.text:
        tf = shape.text_frame
        tf.text = "National and International Competitors\n\n• Our Solution (Pico2W + NBF): Cryptographic Immutable Ledger | Low Cost (~₹1,500) | Vishvasya NBF Lite | Edge SHA-256 Hashing\n• Siemens MindSphere / AWS IoT: Cloud Database Only | High Cost (>₹1.2 Lakhs) | Foreign Cloud | Gateway Layer Hashing\n• Legacy PLC / SCADA: Centralized Editable SQL | Moderate Cost (~₹45,000) | Proprietary Protocol | No Edge Hashing"

# Slide 6: Commercial Potential
s6 = prs.slides[5]
for shape in s6.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        if "Commercial Potential" in tf.text or "Applications" in tf.text:
            tf.text = "Commercial Potential and Market Demand\n\n• Target Beneficiaries: Automotive Component Manufacturers, MSME Machine Shops, Textile & Dyeing Mills, Chemical Plants, Regulatory Bodies.\n• Market Size: Global Industry 4.0 IoT Market projected to exceed $350 Billion by 2030 (22% CAGR in India).\n• Potential Takers: Industrial OEMs, Factory Automation Integrators, Smart City Developers.\n• Different Applications: Toxic Effluent Logging, Quality Inspection, Cold Chain Telemetry, Smart Grid Audit.\n• Duration to reach TRL 9: 18–24 Months."

# Slide 7: Milestones
s7 = prs.slides[6]
for shape in s7.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Milestone with Timelines (24 Months Total)\n\n• Milestone 1 (Months 1–6): Industrial IP67 Enclosure Engineering, Dual-Core Pico 2 W Hardware Security Module Firmware Optimization.\n• Milestone 2 (Months 7–12): Pilot Field Deployments in 3 Partner Manufacturing Units (CMTI / Tech Mahindra Testbeds).\n• Milestone 3 (Months 13–18): High-Throughput NBF Chaincode Optimization (5,000+ tx/sec) & ISO 27001 Cybersecurity Audit.\n• Milestone 4 (Months 19–24): Commercial Software Licensing Roll-out, OEM Integration & Full Commercialization (TRL 9)."

# Slide 8: Collaborating Partner
s8 = prs.slides[7]
for shape in s8.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        if "Collaborating Partner" in tf.text or "No external" in tf.text:
            tf.text = "Details of Collaborating Partner and Investment Strategy\n\n• Funding History: No external private investment, venture capital, or corporate funding has been raised till now. Development progressed through self-funding & internal R&D.\n• Testbed Partnerships: Collaborating with CMTI (Central Manufacturing Technology Institute) & Tech Mahindra innovation labs for field trials.\n• Scale-Up Synergy: Seeking IHFC IIT Delhi grant support for pilot field deployment, technical validation, and commercial scale-up without equity dilution."

# Slide 9: Team Details
s9 = prs.slides[8]
for shape in s9.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Team Details\n\n• Principal Investigator / Founder: Lead Architect & Systems Specialist (10+ Yrs CPS & Embedded Firmware experience).\n• Co-PI / Embedded Lead: Microcontroller Firmware Specialist (MicroPython & ARM Cortex-M expert).\n• Blockchain / Full-Stack Developer: Distributed Ledger Specialist (Hyperledger Fabric & NBF Lite developer).\n• Domain Advisory Board: IIT Delhi faculty and industrial automation mentors in CPS safety compliance."

# Slide 10: Budget Table
s10 = prs.slides[9]
for shape in s10.shapes:
    if shape.has_table:
        table = shape.table
        data = [
            ["Budget Heads", "6 months", "6 months", "6 months", "6 months"],
            ["Equipment", "₹35.0 L", "₹15.0 L", "₹10.0 L", "₹5.0 L"],
            ["Manpower", "₹18.0 L", "₹18.0 L", "₹18.0 L", "₹18.0 L"],
            ["Consumables", "₹8.0 L", "₹10.0 L", "₹10.0 L", "₹8.0 L"],
            ["Contingency", "₹2.5 L", "₹2.5 L", "₹2.5 L", "₹2.5 L"],
            ["Travel & Testing", "₹3.5 L", "₹4.5 L", "₹4.0 L", "₹4.0 L"],
            ["Total", "₹67.0 L", "₹50.0 L", "₹44.5 L", "₹37.5 L"]
        ]
        # Check table size
        for r_idx, row in enumerate(table.rows):
            if r_idx < len(data):
                for c_idx, cell in enumerate(row.cells):
                    if c_idx < len(data[r_idx]):
                        cell.text = data[r_idx][c_idx]

# Slide 11: Business Plan
s11 = prs.slides[10]
for shape in s11.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Business Plan / Commercialization Strategy\n\n• Revenue Models:\n  1. Hardware Kit Sales: Turnkey IP67 Pico 2 W sensor node boxes.\n  2. SaaS Subscriptions: Monthly NBF Lite transaction verification fee.\n  3. OEM Integration: Custom chaincode and sensor interface development.\n\n• Go-To-Market (GTM) Roadmap:\n  • Phase 1 (Months 1–12): Pilot deployments across 3 major industrial clusters (NCR, Pune, Bengaluru).\n  • Phase 2 (Months 13–18): Strategic partnership with industrial automation integrators.\n  • Phase 3 (Months 19–24): Commercial scale-up to 50+ manufacturing plants across India."

# Slide 12: Expectation from IHFC
s12 = prs.slides[11]
for shape in s12.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Expectation from IHFC\n\n• Funds Requirement: Grant support of ₹199 Lakhs (₹1.99 Crore) over 24 months for equipment, manpower, field trials, and certifications.\n• Mentorship Required: Technical mentorship from IIT Delhi faculty in Cyber-Physical Security & Industry 4.0 standards.\n• Space and Ecosystem Required: Incubation support at IHFC IIT Delhi, access to testing labs and prototyping facilities.\n• Commercialisation Role: Industry matchmaking, OEM customer introductions, and technology licensing assistance."

# Slide 13: Legal Framework
s13 = prs.slides[12]
for shape in s13.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Legal Framework Required for Commercialization\n\n• Regulatory Requirements: Compliance with ISO 27001 cybersecurity standards and CPCB/SPCB industrial effluent monitoring protocols.\n• CERT-In Audit: Cybersecurity certification for secure data transmission to Vishvasya NBF Lite nodes.\n• Status of MoU or Agreement: Initial discussions in progress with partner testbeds (CMTI / MSME manufacturing units).\n• Agreement with Investors: Clean equity structure (100% founder-owned); IP owned by startup with standard grant framework with IHFC IIT Delhi."

# Slide 14: Publications
s14 = prs.slides[13]
for shape in s14.shapes:
    if shape.has_text_frame:
        tf = shape.text_frame
        tf.text = "Publications from this Technology / Prototype / Patent\n\n1. Journal Manuscript (In Preparation):\n   'Lightweight SHA-256 Edge Hashing on Microcontrollers for National Blockchain Telemetry' (Targeting IEEE Transactions on Industrial Informatics).\n\n2. Conference Presentation:\n   Presented conceptual architecture at the National Cyber-Physical Systems & Industry 4.0 Innovation Symposium.\n\n3. Patent Filings:\n   Core patent application drafted covering dual-domain edge telemetry state hashing & zero-trust NBF chaincode linkage."

# Slide 15: Matrix Table
s15 = prs.slides[14]
for shape in s15.shapes:
    if shape.has_table:
        table = shape.table
        matrix_data = [
            ["S.No.", "Questions", "Answers"],
            ["1", "No. of Inventors", "3"],
            ["2", "Total Market Size", "$350+ Billion Global Industry 4.0 Market"],
            ["3", "Novelty in this Idea", "Microcontroller SHA-256 edge hashing linked natively with Vishvasya NBF Lite Blockchain"],
            ["4", "Funding till now", "₹0 (Self-funded TRL 5 prototype)"],
            ["5", "Patent Filed(Date and Number)", "Drafted / In Process"],
            ["6", "Patent Granted", "No"],
            ["7", "Category: General/SC/ST/OBC", "General / MSME / Startup"],
            ["8", "Expectation from IHFC(in lacs)", "199 Lacs (₹1.99 Crore)"],
            ["9", "Mentor; Name, Designation, Affiliation...", "IIT Delhi / Domain Expert Mentor"],
            ["10", "Contribution of Mentor in Product", "Technical guidance on CPS safety protocols & NBF design"],
            ["11", "Video Attached(Yes/No)", "Yes (Demo video showcasing live dashboard & Pico 2 W telemetry)"]
        ]
        for r_idx, row in enumerate(table.rows):
            if r_idx < len(matrix_data):
                for c_idx, cell in enumerate(row.cells):
                    if c_idx < len(matrix_data[r_idx]):
                        cell.text = matrix_data[r_idx][c_idx]

output_pptx = "IHFC_PPT_KrishiTech_Synapse_FILLED.pptx"
prs.save(output_pptx)
print(f"Successfully updated and saved PPT to {output_pptx}")
