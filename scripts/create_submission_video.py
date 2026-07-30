import os
import glob
from PIL import Image

def process_video():
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"
    intro_img_path = glob.glob(os.path.join(brain_dir, "pagadev_deeptech_intro_slide_*.png"))[0]
    rec1_path = glob.glob(os.path.join(brain_dir, "scenario_1_rec_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scenario_2_rec_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scenario_3_rec_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_gif_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.gif")

    print(f"Intro: {intro_img_path}")
    print(f"Rec1: {rec1_path}")
    print(f"Rec2: {rec2_path}")
    print(f"Rec3: {rec3_path}")

    target_size = (1280, 720)
    frames = []

    # 1. Add Intro Slide (Hold for ~4 seconds = 20 frames at 200ms per frame)
    intro_img = Image.open(intro_img_path).convert('RGB')
    intro_resized = intro_img.resize(target_size, Image.LANCZOS)
    for _ in range(20):
        frames.append(intro_resized.copy())

    # Helper function to extract and resize frames from WebP animation
    def extract_webp_frames(webp_path, max_duration_sec=15, fps=5):
        extracted = []
        im = Image.open(webp_path)
        frame_idx = 0
        total_frames = getattr(im, 'n_frames', 1)
        # Sample frames to fit 15 seconds at 5 fps (~75 frames max)
        step = max(1, total_frames // 75)
        
        while True:
            try:
                im.seek(frame_idx)
                frame_rgb = im.convert('RGB').resize(target_size, Image.LANCZOS)
                extracted.append(frame_rgb)
                frame_idx += step
                if len(extracted) >= 75:
                    break
            except EOFError:
                break
        return extracted

    print("Extracting Scenario 1 frames...")
    s1_frames = extract_webp_frames(rec1_path)
    print(f"Scenario 1 extracted {len(s1_frames)} frames.")

    print("Extracting Scenario 2 frames...")
    s2_frames = extract_webp_frames(rec2_path)
    print(f"Scenario 2 extracted {len(s2_frames)} frames.")

    print("Extracting Scenario 3 frames...")
    s3_frames = extract_webp_frames(rec3_path)
    print(f"Scenario 3 extracted {len(s3_frames)} frames.")

    frames.extend(s1_frames)
    frames.extend(s2_frames)
    frames.extend(s3_frames)

    print(f"Total compiled frames: {len(frames)}. Saving animated GIF...")
    frames[0].save(
        out_gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=200, # 5 fps
        loop=0
    )
    print(f"Successfully created submission video GIF: {out_gif_path}")

if __name__ == '__main__':
    process_video()
