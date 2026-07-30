import os
import glob
import cv2
import numpy as np
from PIL import Image

def process_mp4():
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"
    intro_img_path = glob.glob(os.path.join(brain_dir, "pagadev_deeptech_intro_slide_*.png"))[0]
    rec1_path = glob.glob(os.path.join(brain_dir, "scenario_1_rec_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scenario_2_rec_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scenario_3_rec_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_w, target_h = 1280, 720
    fps = 15

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(out_mp4_path, fourcc, fps, (target_w, target_h))

    # 1. Add Intro Slide (4 seconds)
    intro_img = cv2.imread(intro_img_path)
    intro_resized = cv2.resize(intro_img, (target_w, target_h), interpolation=cv2.INTER_AREA)
    for _ in range(fps * 4):
        writer.write(intro_resized)

    # Helper function to write WebP frames
    def write_webp_to_video(webp_path, target_duration_sec=15):
        im = Image.open(webp_path)
        total_frames = getattr(im, 'n_frames', 1)
        frames_to_write = fps * target_duration_sec
        step = max(1, total_frames // frames_to_write)
        
        count = 0
        frame_idx = 0
        while count < frames_to_write:
            try:
                im.seek(frame_idx)
                frame_rgb = im.convert('RGB')
                frame_bgr = cv2.cvtColor(np.array(frame_rgb), cv2.COLOR_RGB2BGR)
                frame_resized = cv2.resize(frame_bgr, (target_w, target_h), interpolation=cv2.INTER_AREA)
                writer.write(frame_resized)
                count += 1
                frame_idx += step
                if frame_idx >= total_frames:
                    frame_idx = 0
            except EOFError:
                break

    print("Writing Scenario 1 (Environment Telemetry)...")
    write_webp_to_video(rec1_path, 15)

    print("Writing Scenario 2 (Water Quality Telemetry)...")
    write_webp_to_video(rec2_path, 15)

    print("Writing Scenario 3 (NBF Blockchain Verification)...")
    write_webp_to_video(rec3_path, 15)

    writer.release()
    print(f"Successfully generated MP4 submission video: {out_mp4_path}")

if __name__ == '__main__':
    process_mp4()
