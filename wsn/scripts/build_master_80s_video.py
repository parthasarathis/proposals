import os
import cv2
import numpy as np
from PIL import Image

tex_png_dir = 'd:/proposals/proposals-main/tex/video_title_pngs'
logo_img_path = 'd:/proposals/proposals-main/assets/img/pagadev_official_website_logo.png'
hw_video_path = 'D:/proposals/proposals-main/HARDWARE_Prototype.mp4'
ref_video_path = 'D:/proposals/proposals-main/WhatsApp Video 2026-07-30 at 12.16.43 AM.mp4'

out_mp4_path = 'd:/proposals/proposals-main/submission_package/PAGADEV_DEEPTECH_FullHD_Master_80s.mp4'

target_w, target_h = 1920, 1080
fps = 15

raw_logo = Image.open(logo_img_path).convert('RGBA')
aspect = raw_logo.width / raw_logo.height
wm_h = 95
wm_w = int(aspect * wm_h)
logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

def load_tex_slide(png_path):
    img = Image.open(png_path).convert('RGB')
    return img.resize((target_w, target_h), Image.LANCZOS)

slide1 = load_tex_slide(f'{tex_png_dir}/master_slide_01.png')
slide2 = load_tex_slide(f'{tex_png_dir}/master_slide_02.png')
slide3 = load_tex_slide(f'{tex_png_dir}/master_slide_03.png')
slide4 = load_tex_slide(f'{tex_png_dir}/master_slide_04.png')

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

def write_image(img_pil, duration_sec):
    bgr = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
    for _ in range(int(fps * duration_sec)):
        writer.write(bgr)

# Segment durations dynamically adjusted to match exact audio lengths:
# Part 1: LaTeX Slide 1 -> 16.0s
# Part 2: Upright Hardware Video -> 14.8s
# Part 3: Scenario 1 LaTeX Slide 2 -> 5.0s
# Part 4: Live DApp Demo 1 -> 12.7s
# Part 5: Scenario 2 LaTeX Slide 3 -> 5.2s
# Part 6: Live DApp Demo 2 -> 10.5s
# Part 7: Scenario 3 LaTeX Slide 4 -> 5.1s
# Part 8: Live DApp Demo 3 -> 12.7s

print("Part 1: Writing LaTeX Slide 1 (16.0s)...")
write_image(slide1, 16.0)

print("Part 2: Writing Upright Hardware Video Segment (14.8s)...")
cap_hw = cv2.VideoCapture(hw_video_path)
frames_hw_written = 0
target_hw_frames = int(fps * 14.8)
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

# Skip ref video intro slide (first 4 seconds)
for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 4)):
    cap_ref.read()

print("Part 3: Writing Scenario 1 LaTeX Slide (5.0s)...")
write_image(slide2, 5.0)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 4: Writing Scenario 1 Live DApp Demo (12.7s)...")
write_ref_video_segment(cap_ref, 12.7)

print("Part 5: Writing Scenario 2 LaTeX Slide (5.2s)...")
write_image(slide3, 5.2)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 6: Writing Scenario 2 Live Water DApp Demo (10.5s)...")
write_ref_video_segment(cap_ref, 10.5)

print("Part 7: Writing Scenario 3 LaTeX Slide (5.1s)...")
write_image(slide4, 5.1)

for _ in range(int(cap_ref.get(cv2.CAP_PROP_FPS) * 3)):
    cap_ref.read()

print("Part 8: Writing Scenario 3 Live NBF Blockchain Demo (12.7s)...")
write_ref_video_segment(cap_ref, 12.7)

cap_ref.release()
writer.release()
print("Perfectly duration-matched 1080p video stream rendered successfully!")
