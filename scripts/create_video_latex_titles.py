import os
import glob
import cv2
import numpy as np
from PIL import Image

def process_latex_title_video():
    latex_png_dir = "/Users/admin/Desktop/COMPANY/UDYOG/tex/video_title_pngs"
    logo_img_path = "/Users/admin/Desktop/COMPANY/UDYOG/assets/img/pagadev_official_website_logo.png"
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"

    # TeX rendered slide paths
    intro_tex_slide = os.path.join(latex_png_dir, "master_slide_01.png")
    card1_tex_slide = os.path.join(latex_png_dir, "master_slide_02.png")
    card2_tex_slide = os.path.join(latex_png_dir, "master_slide_03.png")
    card3_tex_slide = os.path.join(latex_png_dir, "master_slide_04.png")

    # 3 distinct recording webp paths
    rec1_path = glob.glob(os.path.join(brain_dir, "scen_1_env_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scen_2_water_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scen_3_ledger_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_w, target_h = 1280, 720
    fps = 15

    # Prepare top-right watermark logo from official website logo
    raw_logo = Image.open(logo_img_path).convert("RGBA")
    aspect = raw_logo.width / raw_logo.height
    wm_h = 60
    wm_w = int(aspect * wm_h)
    logo_watermark = raw_logo.resize((wm_w, wm_h), Image.LANCZOS)

    # Function to resize LaTeX slide to video 1280x720 target
    def load_tex_slide_frame(slide_path):
        img = Image.open(slide_path).convert('RGB')
        img_resized = img.resize((target_w, target_h), Image.LANCZOS)
        return cv2.cvtColor(np.array(img_resized), cv2.COLOR_RGB2BGR)

    intro_bgr = load_tex_slide_frame(intro_tex_slide)
    card1_bgr = load_tex_slide_frame(card1_tex_slide)
    card2_bgr = load_tex_slide_frame(card2_tex_slide)
    card3_bgr = load_tex_slide_frame(card3_tex_slide)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

    # 1. Main Title TeX Intro Slide (4 seconds)
    for _ in range(fps * 4):
        writer.write(intro_bgr)

    # Helper function to write scenario with TeX title slide & watermark logo
    def write_scenario(title_card_bgr, webp_path, target_duration_sec=15):
        # Write LaTeX title card for 3.5 seconds
        for _ in range(int(fps * 3.5)):
            writer.write(title_card_bgr)

        # Write recording frames with top-right logo watermark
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

    print("Writing Scenario 1 (Environment) with LaTeX Title Slide...")
    write_scenario(card1_bgr, rec1_path, 15)

    print("Writing Scenario 2 (Water Quality) with LaTeX Title Slide...")
    write_scenario(card2_bgr, rec2_path, 15)

    print("Writing Scenario 3 (NBF Cryptographic Ledger) with LaTeX Title Slide...")
    write_scenario(card3_bgr, rec3_path, 15)

    writer.release()
    print(f"Successfully generated Video with LaTeX Title Slides: {out_mp4_path}")

if __name__ == '__main__':
    process_latex_title_video()
