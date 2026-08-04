import os
import cv2
import numpy as np
from PIL import Image

png_dir = 'd:/proposals/proposals-main/ppt_slides_png'
logo_img_path = 'd:/proposals/proposals-main/assets/img/pagadev_official_website_logo.png'
hw_video_path = 'D:/proposals/proposals-main/HARDWARE_Prototype.mp4'
ref_video_path = 'D:/proposals/proposals-main/WhatsApp Video 2026-07-30 at 12.16.43 AM.mp4'

out_avi_path = 'd:/proposals/bchain_master_temp.avi'

target_w, target_h = 1920, 1080
fps = 15

raw_logo = Image.open(logo_img_path).convert('RGBA')
aspect = raw_logo.width / raw_logo.height
wm_h = 95
wm_w = int(aspect * wm_h)
logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

def load_tex_slide(png_filename):
    img = Image.open(os.path.join(png_dir, png_filename)).convert('RGB')
    return img.resize((target_w, target_h), Image.LANCZOS)

slide1 = load_tex_slide('slide_01.png')
slide2 = load_tex_slide('slide_03.png') # Scenario 1 / details
slide3 = load_tex_slide('slide_06.png') # Scenario 2 / market
slide4 = load_tex_slide('slide_07.png') # Scenario 3 / milestones

fourcc = cv2.VideoWriter_fourcc(*'XVID')
writer = cv2.VideoWriter(out_avi_path, fourcc, fps, (target_w, target_h))

def write_image(img_pil, duration_sec):
    bgr = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
    for _ in range(int(fps * duration_sec)):
        writer.write(bgr)

# 1. Part 1: Main Title Intro Slide 1 (16.0s)
print("Part 1: Writing Master Slide 1 (16.0s)...")
write_image(slide1, 16.0)

# 2. Part 2: Upright Hardware Video Segment (24.2s)
print("Part 2: Writing Upright Hardware Video Segment (24.2s)...")
cap_hw = cv2.VideoCapture(hw_video_path)
frames_hw_written = 0
target_hw_frames = int(fps * 24.2)
while frames_hw_written < target_hw_frames:
    ret, frame = cap_hw.read()
    if not ret:
        break
    rotated = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    h_rot, w_rot = rotated.shape[:2]
    new_h = 1080
    new_w = int((w_rot / h_rot) * new_h)
    resized = cv2.resize(rotated, (new_w, new_h), interpolation=cv2.INTER_CUBIC)
    
    canvas = np.zeros((target_h, target_w, 3), dtype=np.uint8)
    canvas[:, :] = (10, 15, 30)
    
    if new_w >= target_w:
        start_x = (new_w - target_w) // 2
        canvas = resized[:, start_x:start_x + target_w]
    else:
        start_x = (target_w - new_w) // 2
        canvas[:, start_x:start_x + new_w] = resized
        
    canvas_pil = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)).convert('RGBA')
    wm_x = target_w - logo_watermark.width - 35
    canvas_pil.paste(logo_watermark, (wm_x, 25), logo_watermark if logo_watermark.mode == 'RGBA' else None)
    
    canvas_bgr = cv2.cvtColor(np.array(canvas_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
    writer.write(canvas_bgr)
    frames_hw_written += 1
cap_hw.release()

def write_ref_video_segment(cap, target_dur_sec):
    frames_written = 0
    target_frames = int(fps * target_dur_sec)
    while frames_written < target_frames:
        ret, frame = cap.read()
        if not ret:
            break
        h_r, w_r = frame.shape[:2]
        new_h = 1080
        new_w = int((w_r / h_r) * new_h)
        resized_ref = cv2.resize(frame, (new_w, new_h), interpolation=cv2.INTER_CUBIC)
        
        canvas_ref = np.zeros((target_h, target_w, 3), dtype=np.uint8)
        canvas_ref[:, :] = (10, 15, 30)
        
        if new_w >= target_w:
            start_x = (new_w - target_w) // 2
            canvas_ref = resized_ref[:, start_x:start_x + target_w]
        else:
            start_x = (target_w - new_w) // 2
            canvas_ref[:, start_x:start_x + new_w] = resized_ref
            
        canvas_ref_pil = Image.fromarray(cv2.cvtColor(canvas_ref, cv2.COLOR_BGR2RGB)).convert('RGBA')
        wm_x = target_w - logo_watermark.width - 35
        canvas_ref_pil.paste(logo_watermark, (wm_x, 25), logo_watermark if logo_watermark.mode == 'RGBA' else None)
        
        canvas_ref_bgr = cv2.cvtColor(np.array(canvas_ref_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
        writer.write(canvas_ref_bgr)
        frames_written += 1

cap_ref = cv2.VideoCapture(ref_video_path)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 4)):
    cap_ref.read()

print("Part 3: Writing Scenario 1 Slide 3 (5.0s)...")
write_image(slide2, 5.0)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 4: Writing Scenario 1 Live DApp Demo (18.0s)...")
write_ref_video_segment(cap_ref, 18.0)

print("Part 5: Writing Scenario 2 Slide 6 (5.2s)...")
write_image(slide3, 5.2)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 6: Writing Scenario 2 Live Water DApp Demo (16.0s)...")
write_ref_video_segment(cap_ref, 16.0)

print("Part 7: Writing Scenario 3 Slide 7 (5.1s)...")
write_image(slide4, 5.1)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 8: Writing Scenario 3 Live NBF Blockchain Demo (18.8s)...")
write_ref_video_segment(cap_ref, 18.8)

cap_ref.release()
writer.release()
print("1:30 min (90s) 1080p video stream rendered successfully!")
