import os
import cv2
import numpy as np
from PIL import Image

png_dir = 'd:/proposals/vtol_proposal/VTOL/vtol_slides_png'
logo_img_path = 'd:/proposals/vtol_proposal/assets/img/pagadev_official_website_logo.png'
vtol_video_path = 'd:/proposals/vtol_proposal/VTOL/VTOL/vtol_prototype_flight_demonstration.mp4'

out_avi_path = 'd:/proposals/vtol_proposal/vtol_90s_video_stream.avi'

target_w, target_h = 1920, 1080
fps = 15

# Watermark preparation
raw_logo = Image.open(logo_img_path).convert('RGBA')
aspect = raw_logo.width / raw_logo.height
wm_h = 90
wm_w = int(aspect * wm_h)
logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

def load_slide(png_filename):
    img_path = os.path.join(png_dir, png_filename)
    img = Image.open(img_path).convert('RGB')
    return img.resize((target_w, target_h), Image.LANCZOS)

# Slide assets
slide1 = load_slide('slide_01.png') # Act 1: Title
slide2 = load_slide('slide_02.png') # Act 2: Problem & Target Specs
slide4 = load_slide('slide_04.png') # Act 4: Novelty
slide5 = load_slide('slide_05.png') # Act 4: Competitor Matrix
slide7 = load_slide('slide_07.png') # Act 5: 4-Stage Evolution Roadmap
slide10 = load_slide('slide_10.png') # Act 6: Budget Matrix
slide15 = load_slide('slide_15.png') # Act 6: Required Info Checklist

fourcc = cv2.VideoWriter_fourcc(*'XVID')
writer = cv2.VideoWriter(out_avi_path, fourcc, fps, (target_w, target_h))

def apply_watermark(pil_img):
    img = pil_img.copy()
    margin_x, margin_y = 50, 45
    x = img.width - wm_w - margin_x
    y = margin_y
    img.paste(logo_watermark, (x, y), logo_watermark)
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

def write_slide_segment(pil_img, duration_sec):
    bgr = apply_watermark(pil_img)
    for _ in range(int(fps * duration_sec)):
        writer.write(bgr)

def write_video_clip_segment(duration_sec):
    cap = cv2.VideoCapture(vtol_video_path)
    target_frames = int(fps * duration_sec)
    written = 0
    
    while written < target_frames:
        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret, frame = cap.read()
            if not ret:
                break
                
        # Resize vertical phone video to 1080p canvas with blurred side padding
        h, w, _ = frame.shape
        new_h = target_h
        new_w = int(w * (target_h / h))
        resized_frame = cv2.resize(frame, (new_w, new_h))
        
        # Create dark background canvas
        canvas = np.zeros((target_h, target_w, 3), dtype=np.uint8)
        canvas[:, :] = (15, 23, 42) # Deep navy background
        
        # Center the video clip
        x_offset = (target_w - new_w) // 2
        canvas[:, x_offset:x_offset+new_w] = resized_frame
        
        # Apply watermark overlay
        canvas_pil = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
        bgr_frame = apply_watermark(canvas_pil)
        
        writer.write(bgr_frame)
        written += 1
        
    cap.release()

print("Building 90s VTOL Video Stream...")

# ACT 1: Title (15.34s)
print("Writing Act 1: Title Slide (15.34s)...")
write_slide_segment(slide1, 15.34)

# ACT 2: Problem & Target Specs (21.91s)
print("Writing Act 2: Problem & Spec Banner (21.91s)...")
write_slide_segment(slide2, 21.91)

# ACT 3: Live Video Prototype Demonstration (15.53s)
print("Writing Act 3: Live Physical Prototype Video (15.53s)...")
write_video_clip_segment(15.53)

# ACT 4: Technical Novelty & Matrix (14.18s split between Slide 4 and Slide 5)
print("Writing Act 4: Novelty & Competitor Matrix (14.18s)...")
write_slide_segment(slide4, 7.09)
write_slide_segment(slide5, 7.09)

# ACT 5: 4-Stage Evolution Roadmap (15.05s)
print("Writing Act 5: 4-Stage Evolution Roadmap (15.05s)...")
write_slide_segment(slide7, 15.05)

# ACT 6: Budget & Final Compliance (15.02s split between Slide 10 and Slide 15)
print("Writing Act 6: Budget & Required Info Checklist (15.02s)...")
write_slide_segment(slide10, 7.51)
write_slide_segment(slide15, 7.51)

writer.release()
print("Master 90s VTOL Video Stream Rendered Successfully!")
