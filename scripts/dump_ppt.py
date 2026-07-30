import pptx

prs = pptx.Presentation("IHFC PPT KrishiTech Synapse PPT.pptx")
print(f"Total slides: {len(prs.slides)}")
print(f"Slide width: {prs.slide_width}, height: {prs.slide_height}")

for i, slide in enumerate(prs.slides):
    print(f"\n--- SLIDE {i+1} ---")
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                text = p.text.strip()
                if text:
                    print(f"  [Text]: {text}")
        if shape.has_table:
            print("  [Table]:")
            for row in shape.table.rows:
                row_txt = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
                print("    ", " | ".join(row_txt))

