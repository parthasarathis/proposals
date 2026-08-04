# Product Ecosystem Governance & Directory Knowledge

## Organization Standards
- Base Product Path: `/Users/admin/Desktop/COMPANY/00_PRODUCTS`
- Standard Product SOP Template: `PRODUCT_DOCUMENTATION_SKELETON.md`
- Every product directory MUST contain a `PRODUCT_INFO.md` file following the master skeleton.
- Naming convention: `PRODUCT_<ID>_<CONFIG>` (e.g., `PRODUCT_001_1S1P_18650`).
- Official release packages must be placed in `RELEASE_R<Major>.<Minor>_<Status>_<Date>/` with subfolders:
  - `DOCUMENTATION/`
  - `ASSEMBLY/`
  - `FABRICATION/`
  - `MECHANICAL/`
  - `SOURCE/`

## Tracked Products

### 1. PRODUCT_001_1S1P_18650 (1S1P 18650 Battery Holder)
- **Description:** 1S1P 18650 Lithium-Ion Battery Management & Cell Holder Board.
- **EDA Suite:** EasyEDA Pro (`.epro2`).
- **Master Doc:** `PRODUCT_001_1S1P_18650/PRODUCT_INFO.md`
- **Latest Release:** `RELEASE_R1.1_RC1_2026-08-01`
- **Component Highlights (BOM):**
  - JST-XH 2-pin Male Connector (`B-2100S02P-A110`)
  - 1P2T Slide Switch 3A Straight (`CHRG/LOAD`)
  - 18650 SMD Battery Holder (`BH-18650-B6AA008`)
- **Design Freeze Status:** 5/6 Items Verified (Pending Gerber export into `FABRICATION/`).
