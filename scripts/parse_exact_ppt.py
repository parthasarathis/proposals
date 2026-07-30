import pptx

prs = pptx.Presentation("IHFC PPT KrishiTech Synapse PPT.pptx")
print(f"Total slides: {len(prs.slides)}")

for i, slide in enumerate(prs.slides):
    print(f"\n==================== SLIDE {i+1} ====================")
    for shape in slide.shapes:
        if shape.has_text_frame:
            text = shape.text_frame.text.strip()
            if text:
                print(f"--- SHAPE ({shape.name}) ---")
                print(text)
        if shape.has_table:
            print(f"--- TABLE ({shape.name}) ---")
            for row in shape.table.rows:
                r = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
                print(" | ".join(r))
