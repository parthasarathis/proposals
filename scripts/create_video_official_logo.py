import os
import glob
import cv2
import numpy as np
from PIL import Image, ImageDraw

def process_video_with_official_logo():
    logo_img_path = "/Users/admin/Desktop/COMPANY/UDYOG/assets/img/pagadev_official_website_logo.png"
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"
    
    rec1_path = glob.glob(os.path.join(brain_dir, "scenario_1_rec_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scenario_2_rec_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scenario_3_rec_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_w, target_h = 1280, 720
    fps = 15

    # Load official Pagadev logo
    raw_logo = Image.open(logo_img_path).convert("RGBA")
    
    # Resize logo appropriately
    logo_watermark = raw_logo.copy()
    logo_watermark.thumbnail((160, 80), Image.LANCZOS)

    # 1. Build Main Title Intro Slide with Official Logo
    def create_main_intro():
        intro = Image.new('RGB', (target_w, target_h), color=(8, 14, 28))
        draw = ImageDraw.Draw(intro)

        # Decorative top/bottom accents
        draw.rectangle([0, 0, target_w, 10], fill=(14, 165, 233))
        draw.rectangle([0, target_h - 10, target_w, target_h], fill=(99, 102, 241))

        # Center official logo
        logo_intro = raw_logo.copy()
        logo_intro.thumbnail((450, 220), Image.LANCZOS)
        intro_x = (target_w - logo_intro.width) // 2
        intro.paste(logo_intro, (intro_x, 140), logo_intro if logo_intro.mode == 'RGBA' else None)

        draw.text((target_w // 2, 400), "NEXT-GEN CYBER-PHYSICAL SYSTEMS", fill=(255, 255, 255), anchor="mm")
        draw.text((target_w // 2, 460), "Vishvasya NBF Lite IoT Blockchain Platform", fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 520), "Submitted for IHFC IIT Delhi Commercialization Grant", fill=(148, 163, 184), anchor="mm")

        return intro

    # 2. Build Title Cards for each Scenario with Official Logo
    def create_title_card(title_text, subtitle_text):
        card = Image.new('RGB', (target_w, target_h), color=(10, 15, 30))
        draw = ImageDraw.Draw(card)

        draw.rectangle([0, 0, target_w, 8], fill=(14, 165, 233))
        draw.rectangle([0, target_h - 8, target_w, target_h], fill=(99, 102, 241))

        # Official Logo on Card
        logo_card = raw_logo.copy()
        logo_card.thumbnail((260, 130), Image.LANCZOS)
        card_x = (target_w - logo_card.width) // 2
        card.paste(logo_card, (card_x, 130), logo_card if logo_card.mode == 'RGBA' else None)

        draw.text((target_w // 2, 330), title_text, fill=(255, 255, 255), anchor="mm")
        draw.text((target_w // 2, 400), subtitle_text, fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 470), "PAGADEV DEEPTECH  |  Pico 2 W & Vishvasya NBF Lite", fill=(148, 163, 184), anchor="mm")

        return card

    intro_slide = create_main_intro()
    card1 = create_title_card("SCENARIO 1: ENVIRONMENT & CLIMATE MONITORING", "Live Temperature, Humidity, and Industrial Air Quality Telemetry")
    card2 = create_title_card("SCENARIO 2: INDUSTRIAL WATER QUALITY DOMAIN", "Live pH Acidity, Turbidity NTU, and Dissolved Oxygen Telemetry")
    card3 = create_title_card("SCENARIO 3: VISHVASYA NBF LITE BLOCKCHAIN LEDGER", "Zero-Trust Cryptographic Verification & Immutable Audit Logs")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

    # Write Intro Slide (4s)
    intro_bgr = cv2.cvtColor(np.array(intro_slide), cv2.COLOR_RGB2BGR)
    for _ in range(fps * 4):
        writer.write(intro_bgr)

    # Write Scenarios
    def write_scenario(card_img, webp_path, target_duration_sec=15):
        # 3 seconds title card
        card_bgr = cv2.cvtColor(np.array(card_img), cv2.COLOR_RGB2BGR)
        for _ in range(fps * 3):
            writer.write(card_bgr)

        # 15 seconds scenario video with top-right official logo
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
                wm_x = target_w - logo_watermark.width - 20
                frame_pil.paste(logo_watermark, (wm_x, 15), logo_watermark if logo_watermark.mode == 'RGBA' else None)
                
                frame_bgr = cv2.cvtColor(np.array(frame_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
                writer.write(frame_bgr)
                count += 1
                frame_idx += step
                if frame_idx >= total_frames:
                    frame_idx = 0
            except EOFError:
                break

    print("Writing Scenario 1 with Official Pagadev Logo...")
    write_scenario(card1, rec1_path, 15)

    print("Writing Scenario 2 with Official Pagadev Logo...")
    write_scenario(card2, rec2_path, 15)

    print("Writing Scenario 3 with Official Pagadev Logo...")
    write_scenario(card3, rec3_path, 15)

    writer.release()
    print(f"Successfully generated MP4 with Official Website Logo: {out_mp4_path}")

if __name__ == '__main__':
    process_video_with_official_logo()
