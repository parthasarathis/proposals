import os
import glob
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def process_video_with_cards_and_logo():
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"
    intro_img_path = glob.glob(os.path.join(brain_dir, "pagadev_deeptech_intro_slide_*.png"))[0]
    logo_img_path = glob.glob(os.path.join(brain_dir, "pagadev_official_logo_*.png"))[0]
    rec1_path = glob.glob(os.path.join(brain_dir, "scenario_1_rec_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scenario_2_rec_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scenario_3_rec_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_w, target_h = 1280, 720
    fps = 15

    # Load Pagadev logo for overlay
    logo_img = Image.open(logo_img_path).convert("RGBA").resize((90, 90), Image.LANCZOS)

    # Function to create custom title cards
    def create_title_card(title_text, subtitle_text):
        card = Image.new('RGB', (target_w, target_h), color=(10, 15, 30))
        draw = ImageDraw.Draw(card)

        # Draw decorative gradient / lines
        draw.rectangle([0, 0, target_w, 8], fill=(14, 165, 233)) # cyan top bar
        draw.rectangle([0, target_h - 8, target_w, target_h], fill=(99, 102, 241)) # indigo bottom bar

        # Paste logo at center top of card
        logo_x = (target_w - 120) // 2
        logo_large = Image.open(logo_img_path).convert("RGBA").resize((120, 120), Image.LANCZOS)
        card.paste(logo_large, (logo_x, 140), logo_large)

        # Title text (draw using default large text estimation)
        # Using PIL default fonts with scaling
        draw.text((target_w // 2, 330), title_text, fill=(255, 255, 255), anchor="mm")
        draw.text((target_w // 2, 400), subtitle_text, fill=(56, 189, 248), anchor="mm")
        draw.text((target_w // 2, 460), "PAGADEV DEEPTECH  |  Pico 2 W & Vishvasya NBF Lite", fill=(148, 163, 184), anchor="mm")

        return card

    card1 = create_title_card("SCENARIO 1: ENVIRONMENT & CLIMATE MONITORING", "Live Temperature, Humidity, and Industrial Air Quality Telemetry")
    card2 = create_title_card("SCENARIO 2: INDUSTRIAL WATER QUALITY DOMAIN", "Live pH Acidity, Turbidity NTU, and Dissolved Oxygen Telemetry")
    card3 = create_title_card("SCENARIO 3: VISHVASYA NBF LITE BLOCKCHAIN LEDGER", "Zero-Trust Cryptographic Verification & Immutable Audit Logs")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

    # 1. Main Intro Slide (4 seconds)
    intro_img = cv2.imread(intro_img_path)
    intro_resized = cv2.resize(intro_img, (target_w, target_h), interpolation=cv2.INTER_AREA)
    for _ in range(fps * 4):
        writer.write(intro_resized)

    # Helper function to overlay logo and write scenario
    def write_scenario(card_img, webp_path, target_duration_sec=15):
        # 1. Write title card for 3 seconds
        card_bgr = cv2.cvtColor(np.array(card_img), cv2.COLOR_RGB2BGR)
        for _ in range(fps * 3):
            writer.write(card_bgr)

        # 2. Write recorded telemetry frames with top-right Pagadev logo overlay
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
                
                # Overlay Pagadev logo in top-right corner
                frame_pil.paste(logo_img, (target_w - 110, 15), logo_img)
                
                frame_bgr = cv2.cvtColor(np.array(frame_pil.convert('RGB')), cv2.COLOR_RGB2BGR)
                writer.write(frame_bgr)
                count += 1
                frame_idx += step
                if frame_idx >= total_frames:
                    frame_idx = 0
            except EOFError:
                break

    print("Writing Scenario 1 with Title Card & Pagadev Logo...")
    write_scenario(card1, rec1_path, 15)

    print("Writing Scenario 2 with Title Card & Pagadev Logo...")
    write_scenario(card2, rec2_path, 15)

    print("Writing Scenario 3 with Title Card & Pagadev Logo...")
    write_scenario(card3, rec3_path, 15)

    writer.release()
    print(f"Successfully generated updated MP4 video: {out_mp4_path}")

if __name__ == '__main__':
    process_video_with_cards_and_logo()
