import os
import cv2
import numpy as np
from PIL import Image

photo_dir = 'd:/proposals/vtol/assets/img/vtol_photos'
logo_img_path = 'd:/proposals/vtol/assets/img/pagadev_official_website_logo.png'
vtol_video_path = 'd:/proposals/vtol/assets/img/vtol_photos/vtol_prototype_flight_demonstration.mp4'

out_avi_path = 'd:/proposals/vtol/vtol_photo_video_stream.avi'

target_w, target_h = 1920, 1080
fps = 15

# Watermark preparation
raw_logo = Image.open(logo_img_path).convert('RGBA')
aspect = raw_logo.width / raw_logo.height
wm_h = 90
wm_w = int(aspect * wm_h)
logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

def apply_watermark(pil_img):
    img = pil_img.copy()
    margin_x, margin_y = 50, 45
    x = img.width - wm_w - margin_x
    y = margin_y
    img.paste(logo_watermark, (x, y), logo_watermark)
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

def create_photo_slide(photo_filename, title_text, subtitle_text=""):
    photo_path = os.path.join(photo_dir, photo_filename)
    photo = Image.open(photo_path).convert('RGB')
    
    # Canvas
    canvas = Image.new('RGB', (target_w, target_h), (15, 23, 42)) # Deep navy background
    
    # Scale photo cleanly to fit left-side / center
    max_pw, max_ph = 1100, 750
    p_w, p_h = photo.width, photo.height
    scale = min(max_pw / p_w, max_ph / p_h)
    new_w, new_h = int(p_w * scale), int(p_h * scale)
    photo_resized = photo.resize((new_w, new_h), Image.LANCZOS)
    
    # Add subtle white border frame around photo
    framed_w, framed_h = new_w + 16, new_h + 16
    frame_img = Image.new('RGB', (framed_w, framed_h), (255, 255, 255))
    frame_img.paste(photo_resized, (8, 8))
    
    # Paste framed photo on left side of canvas
    px = 100
    py = (target_h - framed_h) // 2 + 30
    canvas.paste(frame_img, (px, py))
    
    # Render Overlay Text on Right Side using OpenCV / PIL Draw
    # Convert to OpenCV to overlay styled text boxes
    bgr = cv2.cvtColor(np.array(canvas), cv2.COLOR_RGB2BGR)
    
    # Header Banner (LaTeX style Navy/Gold text)
    cv2.putText(bgr, title_text.upper(), (px, 90), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.line(bgr, (px, 115), (target_w - 100, 115), (233, 165, 14), 3) # IHFC Blue / Gold accent rule
    
    # Right Side Overlay Panel for LaTeX text narration bullets
    rx = px + framed_w + 80
    rw = target_w - rx - 80
    
    if subtitle_text:
        # Overlay semi-transparent card for LaTeX text
        sub_box_y = py
        lines = subtitle_text.split('\n')
        line_y = sub_box_y + 40
        for l in lines:
            if l.startswith('•'):
                cv2.putText(bgr, l, (rx, line_y), cv2.FONT_HERSHEY_SIMPLEX, 0.85, (245, 247, 250), 2, cv2.LINE_AA)
            elif l.startswith('['):
                cv2.putText(bgr, l, (rx, line_y), cv2.FONT_HERSHEY_DUPLEX, 0.95, (233, 165, 14), 2, cv2.LINE_AA)
            else:
                cv2.putText(bgr, l, (rx, line_y), cv2.FONT_HERSHEY_DUPLEX, 1.1, (14, 165, 233), 2, cv2.LINE_AA)
            line_y += 55

    # Convert back to PIL & apply watermark
    canvas_final = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    return apply_watermark(canvas_final)

fourcc = cv2.VideoWriter_fourcc(*'XVID')
writer = cv2.VideoWriter(out_avi_path, fourcc, fps, (target_w, target_h))

def write_photo_segment(photo_file, title, text, duration_sec):
    bgr = create_photo_slide(photo_file, title, text)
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
                
        h, w, _ = frame.shape
        new_h = target_h
        new_w = int(w * (target_h / h))
        resized_frame = cv2.resize(frame, (new_w, new_h))
        
        canvas = np.zeros((target_h, target_w, 3), dtype=np.uint8)
        canvas[:, :] = (15, 23, 42)
        x_offset = (target_w - new_w) // 2
        canvas[:, x_offset:x_offset+new_w] = resized_frame
        
        # Add overlay header
        cv2.putText(canvas, "PHYSICAL VTOL FLIGHT DEMONSTRATION", (100, 90), cv2.FONT_HERSHEY_DUPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA)
        cv2.line(canvas, (100, 115), (target_w - 100, 115), (233, 165, 14), 3)
        
        canvas_pil = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
        bgr_frame = apply_watermark(canvas_pil)
        
        writer.write(bgr_frame)
        written += 1
        
    cap.release()

print("Building Pure Photo + LaTeX Text 90s VTOL Video Stream...")

# ACT 1: Photo 1 - Prototype Airframe Deployment (15.34s)
print("Writing Act 1: Prototype Airframe Photo (15.34s)...")
write_photo_segment(
    'vtol_prototype_airframe_deployment.jpeg',
    'Udyog VTOL Autonomous Aerial Platform',
    "PAGADEV DEEPTECH Private Limited\nIHFC IIT Delhi Grant Call\n• Target Outlay: Rs 1.90 Crore\n• Incubation Hub: IHFC IIT Delhi\n• Payload: 2.5 kg | Endurance: 60 min"
    , 15.34
)

# ACT 2: Photo 2 - Fabricated Structural Parts & Airframe (21.91s)
print("Writing Act 2: Problem & Structural Build Photo (21.91s)...")
write_photo_segment(
    'vtol_fabricated_structural_parts.jpeg',
    'Commercialization Gap & Opportunity',
    "High COTS Import Burden\n• Imported UAVs: >Rs 15-25 Lakhs\n• Foreign Vendor Lock & Lead Times\n• 100% Local Composite Fabrication\n• DGCA & WPC Clearance Pathway"
    , 21.91
)

# ACT 3: Raw Prototype Video Footage (15.53s)
print("Writing Act 3: Live Video Prototype Stream (15.53s)...")
write_video_clip_segment(15.53)

# ACT 4: Photo 3 & 4 - Avionics & Companion Electronics (14.18s)
print("Writing Act 4: Avionics & Telemetry Photos (14.18s)...")
write_photo_segment(
    'vtol_avionics_bay_alignment.jpeg',
    'Technical Novelty & Packaging',
    "Shielded CAD Electronics Bay\n• >60% Maintenance Cost Savings\n• Integrated Flight Controller\n• Dual Companion Telemetry",
    7.09
)
write_photo_segment(
    'vtol_controller_internal_airframe.jpeg',
    'Competitive Benchmarking',
    "Udyog vs Imported COTS UAVs\n• Indigenous Modular Airframe\n• Local R&D Engineering Support\n• Repeatable SMT Component Build",
    7.09
)

# ACT 5: Photo 5 - Refined Prototype Assembly (15.05s)
print("Writing Act 5: Refined Prototype Assembly Photo (15.05s)...")
write_photo_segment(
    'vtol_refined_prototype_assembly.jpeg',
    '24-Month Execution Roadmap',
    "4-Phase Technical Milestones\n• Phase 1: Configuration & CAD Freeze\n• Phase 2: Integrated Ground Testing\n• Phase 3: Flight Transition Trials\n• Phase 4: Pilot Demonstrator Readiness",
    15.05
)

# ACT 6: Photo 6 - Tactical Surveillance Payload (15.02s)
print("Writing Act 6: Payload & Grant Outlay Photo (15.02s)...")
write_photo_segment(
    'vtol_tactical_surveillance_payload.jpeg',
    'Half-Yearly Investment & Outlay',
    "Total Request: Rs 1.90 Crore\n• Equipment & Tooling: 90 Lakhs\n• Consumables & Prototyping: 40L\n• R&D Engineering Manpower: 32L\n• Testing & Certification: 18L\n• 100% IHFC Requirement Compliance",
    15.02
)

writer.release()
print("Pure Photo + LaTeX Text VTOL Video Stream Rendered Successfully!")
