import os
import cv2
import numpy as np
from PIL import Image

png_dir = 'd:/proposals'
logo_img_path = 'd:/proposals/proposals-main/assets/img/pagadev_official_website_logo.png'
vtol_video_path = 'd:/proposals/proposals-main/VTOL/VTOL/WhatsApp Video 2026-04-05 at 1.52.45 AM.mp4'

out_mp4_path = 'd:/proposals/proposals-main/submission_package/PAGADEV_DEEPTECH_VTOL_Master_Video.mp4'

target_w, target_h = 1920, 1080
fps = 15

raw_logo = Image.open(logo_img_path).convert('RGBA')
aspect = raw_logo.width / raw_logo.height
wm_h = 95
wm_w = int(aspect * wm_h)
logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

def load_title_slide(png_filename):
    img = Image.open(os.path.join(png_dir, png_filename)).convert('RGB')
    return img.resize((target_w, target_h), Image.LANCZOS)

slide1 = load_title_slide('vtol_title_png-1.png')
slide2 = load_title_slide('vtol_title_png-2.png')
slide3 = load_title_slide('vtol_title_png-3.png')

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out_avi_path = 'd:/proposals/vtol_master_temp.avi'
writer = cv2.VideoWriter(out_avi_path, fourcc, fps, (target_w, target_h))

def write_image(img_pil, duration_sec):
    bgr = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
    for _ in range(int(fps * duration_sec)):
        writer.write(bgr)

def write_vtol_video_segment(target_dur_sec):
    cap = cv2.VideoCapture(vtol_video_path)
    frames_written = 0
    target_frames = int(fps * target_dur_sec)
    while frames_written < target_frames:
        ret, frame = cap.read()
        if not ret:
            # Loop video if needed
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret, frame = cap.read()
            if not ret:
                break
        
        h_r, w_r = frame.shape[:2]
        new_h = 1080
        new_w = int((w_r / h_r) * new_h)
        resized_ref = cv2.resize(frame, (new_w, new_h), interpolation=cv2.INTER_CUBIC)
        
        canvas = np.zeros((target_h, target_w, 3), dtype=np.uint8)
        canvas[:, :] = (15, 23, 42) # darkbg matching theme
        
        if new_w >= target_w:
            start_x = (new_w - target_w) // 2
            canvas = resized_ref[:, start_x:start_x + target_w]
        else:
            start_x = (target_w - new_w) // 2
            canvas[:, start_x:start_x + new_w] = resized_ref
            
        canvas_pil = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)).convert('RGBA')
        wm_x = target_w - logo_watermark.width - 35
        canvas_pil.paste(logo_watermark, (wm_x, 25), logo_watermark if logo_watermark.mode == 'RGBA' else None)
        
        canvas_bgr = cv2.cvtColor(np.array(canvas_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
        writer.write(canvas_bgr)
        frames_written += 1
    cap.release()

# 1. Part 1: Main Title Intro Slide (15.0s)
print("Part 1: Writing VTOL Title Slide 1 (15.0s)...")
write_image(slide1, 15.0)

# 2. Part 2: Fabricated Airframe Prototype Video (17.9s)
print("Part 2: Writing VTOL Prototype Video Segment 1 (17.9s)...")
write_vtol_video_segment(17.9)

# 3. Part 3: Prototype Subsystems Intro Slide (5.0s)
print("Part 3: Writing VTOL Subsystems Slide 2 (5.0s)...")
write_image(slide2, 5.0)

# 4. Part 4: Physical Assembly Video (17.9s)
print("Part 4: Writing VTOL Prototype Video Segment 2 (17.9s)...")
write_vtol_video_segment(17.9)

# 5. Part 5: Commercialization Roadmap Intro Slide (5.0s)
print("Part 5: Writing VTOL Roadmap Slide 3 (5.0s)...")
write_image(slide3, 5.0)

# 6. Part 6: Final Summary Prototype Video (17.9s)
print("Part 6: Writing VTOL Prototype Video Segment 3 (17.9s)...")
write_vtol_video_segment(17.9)

writer.release()
print("VTOL Master Video Stream Rendered Successfully!")
