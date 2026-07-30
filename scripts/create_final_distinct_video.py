import os
import glob
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def process_distinct_scenarios():
    logo_img_path = "/Users/admin/Desktop/COMPANY/UDYOG/assets/img/pagadev_official_website_logo.png"
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"

    # Fetch new separate recording webps
    rec1_path = glob.glob(os.path.join(brain_dir, "scen_1_env_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scen_2_water_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scen_3_ledger_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_w, target_h = 1280, 720
    fps = 15

    # Load official Pagadev logo
    raw_logo = Image.open(logo_img_path).convert("RGBA")
    
    # Prepare logo watermark for top-right (height = 65px)
    aspect = raw_logo.width / raw_logo.height
    wm_h = 65
    wm_w = int(aspect * wm_h)
    logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

    # 1. Main Title Intro Slide
    def create_main_intro():
        intro = Image.new('RGB', (target_w, target_h), color=(10, 15, 30))
        draw = ImageDraw.Draw(intro)

        # Gradient border accents
        draw.rectangle([0, 0, target_w, 12], fill=(14, 165, 233))
        draw.rectangle([0, target_h - 12, target_w, target_h], fill=(99, 102, 241))

        # Center Official Pagadev Logo (width ~400px)
        intro_logo_w = 400
        intro_logo_h = int(intro_logo_w / aspect)
        logo_intro = raw_logo.resize((intro_logo_w, intro_logo_h), Image.LANCZOS)
        intro_x = (target_w - intro_logo_w) // 2
        intro.paste(logo_intro, (intro_x, 120), logo_intro if logo_intro.mode == 'RGBA' else None)

        # Clean, centered typography
        draw.text((target_w // 2, 380), "NEXT-GEN CYBER-PHYSICAL SYSTEMS", fill=(255, 255, 255), anchor="mm")
        draw.text((target_w // 2, 440), "Vishvasya NBF Lite IoT Blockchain Platform", fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 510), "Submitted for IHFC IIT Delhi Commercialization Grant", fill=(148, 163, 184), anchor="mm")

        return intro

    # 2. Distinct Title Cards for Each Scenario
    def create_title_card(step_num, title_text, metric_text, desc_text):
        card = Image.new('RGB', (target_w, target_h), color=(10, 15, 30))
        draw = ImageDraw.Draw(card)

        # Accents
        draw.rectangle([0, 0, target_w, 10], fill=(14, 165, 233))
        draw.rectangle([0, target_h - 10, target_w, target_h], fill=(99, 102, 241))

        # Official Logo at Top Center (height ~70px)
        card_logo_h = 70
        card_logo_w = int(aspect * card_logo_h)
        logo_card = raw_logo.resize((card_logo_w, card_logo_h), Image.LANCZOS)
        card_x = (target_w - card_logo_w) // 2
        card.paste(logo_card, (card_x, 80), logo_card if logo_card.mode == 'RGBA' else None)

        # Section Header
        draw.text((target_w // 2, 200), f"SCENARIO {step_num}", fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 270), title_text, fill=(255, 255, 255), anchor="mm")

        # Distinct Metrics Box
        draw.rectangle([140, 340, target_w - 140, 480], fill=(15, 23, 42), outline=(56, 189, 248), width=2)
        draw.text((target_w // 2, 380), metric_text, fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 430), desc_text, fill=(226, 232, 240), anchor="mm")

        draw.text((target_w // 2, 560), "PAGADEV DEEPTECH  |  Raspberry Pi Pico 2 W & Vishvasya NBF Lite", fill=(148, 163, 184), anchor="mm")

        return card

    intro_slide = create_main_intro()

    card1 = create_title_card(
        "1",
        "INDUSTRIAL CLIMATE & ENVIRONMENT MONITORING",
        "Metrics Shown: Temperature (°C)  |  Humidity (%)  |  Air Quality Index (AQI)",
        "Live Raspberry Pi Pico 2 W active sensor node telemetry with real-time trend charts"
    )

    card2 = create_title_card(
        "2",
        "INDUSTRIAL WATER QUALITY & EFFLUENT DOMAIN",
        "Metrics Shown: pH Acidity Level  |  Turbidity (NTU)  |  Dissolved Oxygen (mg/L)",
        "Real-time domain transition showcasing specialized water sensor telemetry charts"
    )

    card3 = create_title_card(
        "3",
        "VISHVASYA NBF LITE BLOCKCHAIN LEDGER",
        "Metrics Shown: Block Height  |  SHA-256 Hashes  |  WebSocket Tx Receipts",
        "Zero-Trust cryptographic verification & immutable audit trail for telemetry blocks"
    )

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

    # Write Main Intro Slide (4 seconds)
    intro_bgr = cv2.cvtColor(np.array(intro_slide), cv2.COLOR_RGB2BGR)
    for _ in range(fps * 4):
        writer.write(intro_bgr)

    def write_scenario(card_img, webp_path, target_duration_sec=15):
        # 1. Title card for 3 seconds
        card_bgr = cv2.cvtColor(np.array(card_img), cv2.COLOR_RGB2BGR)
        for _ in range(fps * 3):
            writer.write(card_bgr)

        # 2. Scenario recording with logo watermark
        im = Image.open(webp_path)
        total_frames = getattr(im, 'n_frames', 1)
        frames_to_write = fps * target_duration_sec
        step = max(1, total_frames // frames_to_write)

        count = 0
        frame_idx = 0
        while count < frames_to_write:
            try:
                im.seek(frame_idx)
                frame_pil = im.convert('RGBA').resize((target_w, target_h), Image.LANCZOS)
                
                # Watermark top-right
                wm_x = target_w - logo_watermark.width - 25
                frame_pil.paste(logo_watermark, (wm_x, 15), logo_watermark if logo_watermark.mode == 'RGBA' else None)
                
                frame_bgr = cv2.cvtColor(np.array(frame_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
                writer.write(frame_bgr)
                count += 1
                frame_idx += step
                if frame_idx >= total_frames:
                    frame_idx = 0
            except EOFError:
                break

    print("Writing Scenario 1 (Environment & Air Quality)...")
    write_scenario(card1, rec1_path, 15)

    print("Writing Scenario 2 (Water Quality Domain & Charts)...")
    write_scenario(card2, rec2_path, 15)

    print("Writing Scenario 3 (NBF Cryptographic Ledger)...")
    write_scenario(card3, rec3_path, 15)

    writer.release()
    print(f"Successfully generated updated MP4 submission video: {out_mp4_path}")

if __name__ == '__main__':
    process_distinct_scenarios()
