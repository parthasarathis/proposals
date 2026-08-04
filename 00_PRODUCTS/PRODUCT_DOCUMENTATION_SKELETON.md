# Company Product Governance & Freeze Standard (SOP)

This document defines the company standard for maintaining product documentation, engineering release packages, and the design freeze checklist for all hardware products under `00_PRODUCTS`.

---

## 1. Product Master Document Skeleton (`PRODUCT_INFO.md`)

Each product folder (e.g. `PRODUCT_001_1S1P_18650/PRODUCT_INFO.md`) **MUST** maintain a master document using the following standard template:

```markdown
# PRODUCT DOCUMENT: [PRODUCT_NAME] ([PRODUCT_ID])

## 1. General Product Information
- **Product ID:** PRODUCT_XXX_CONFIG
- **Product Name:** [Marketing / Code Name]
- **Category:** [e.g., Battery Management / Sensor Node / Motor Controller]
- **Design Lead / Owner:** [Engineer Name]
- **Current Lifecycle Stage:** [ Concept | Development | Prototyping | Design Freeze | Production ]
- **Latest Frozen Release:** [e.g., RELEASE_R1.1_RC1_2026-08-01]

---

## 2. Technical Specifications & Features
- **Form Factor / Dimensions:** [e.g., 77.0mm x 21.0mm x 1.6mm]
- **Operating Voltage / Current:** [e.g., 3.0V - 4.2V DC / Max 3A]
- **Core Components / ICs:**
  - Battery Cell Type: 18650 Li-Ion (Single Cell)
  - Connector Interface: JST-XH 2-Pin (2.54mm Pitch)
  - Power Switch: 1P2T Slide Switch 3A
- **PCB Stackup & Specs:** 2-Layer FR4, 1.6mm thickness, 1 oz Cu, HASL/ENIG

---

## 3. Engineering Source Assets & CAD References
- **EDA Tool & Version:** [e.g., EasyEDA Pro v2.x]
- **Primary Source File:** `SOURCE/agni_1s1p_R1.1_RC1.epro2`
- **Mechanical CAD File:** `MECHANICAL/agni_1s1p_R1.1_RC1.step`

---

## 4. Release History & Version Log

| Version | Status | Date | Primary Changes | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| **R1.0** | Prototype | 2026-03-20 | Initial PCB layout & proof of concept | Lead Engineer |
| **R1.1_RC1** | Release Candidate | 2026-08-01 | Updated connector silkscreen & slide switch footprint | Hardware Team |

---

## 5. Design Freeze & Production Verification Checklist

Before marking a product revision as **FROZEN** for mass production, complete and verify the following 6 requirements:

- [ ] **1. Electrical Schematic Verification:** Schematic diagram exported as vector PDF, matches PCB layout netlist 1:1, and passes ERC (Electrical Rules Check).
- [ ] **2. PCB Layout & DRC Cleanliness:** PCB design passes DRC (Design Rule Check) with 0 errors/warnings.
- [ ] **3. Fabrication Export (Gerbers & Drill):** Gerber files (RS-274X or Gerber X2) and NC Drill files generated and verified via Gerber Viewer in `FABRICATION/`.
- [ ] **4. Assembly Files (BOM & CPL):**
  - **Bill of Materials (BOM):** Verified with active manufacturer part numbers (MPNs), footprints, and supplier links.
  - **Component Placement List (CPL):** Verified X/Y centroid coordinates and rotation angles for automated SMT pick-and-place.
- [ ] **5. Mechanical STEP/STL Export:** 3D STEP file exported and verified in mechanical CAD software for enclosure fit check.
- [ ] **6. Folder Structure Integrity:** All artifacts packaged under `RELEASE_R<Major>.<Minor>_<Status>_<Date>/`.

---

## 6. Official Release Folder Hierarchy

```text
RELEASE_R<Major>.<Minor>_<Status>_<Date>/
├── ASSEMBLY/
│   ├── BOM_[Product_ID]_[Release].xlsx        # Bill of Materials
│   └── CPL_[Product_ID]_[Release].xlsx        # Pick & Place Centroid Data
├── DOCUMENTATION/
│   ├── PCB_Drawing_[Product_ID]_[Release].pdf # Fabrication & Layer Drawing
│   └── Schematic_[Product_ID]_[Release].pdf   # Full Schematic Diagram PDF
├── FABRICATION/
│   └── Gerber_[Product_ID]_[Release].zip      # Gerber + NC Drill Archive
├── MECHANICAL/
│   ├── [Product_ID]_[Release].step            # 3D Mechanical STEP Model
│   └── [Product_ID]_[Release].stl             # 3D Mesh STL File
└── SOURCE/
    └── [Product_ID]_[Release].epro2           # Native EDA Design Project
```
