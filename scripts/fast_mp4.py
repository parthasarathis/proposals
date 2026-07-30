import os
import glob
from PIL import Image

def process_fast_mp4():
    brain_dir = "/Users/admin/.gemini/antigravity-ide/brain/a42875e8-e104-48a4-b128-d54355507d97"
    intro_img_path = glob.glob(os.path.join(brain_dir, "pagadev_deeptech_intro_slide_*.png"))[0]
    rec1_path = glob.glob(os.path.join(brain_dir, "scenario_1_rec_*.webp"))[0]
    rec2_path = glob.glob(os.path.join(brain_dir, "scenario_2_rec_*.webp"))[0]
    rec3_path = glob.glob(os.path.join(brain_dir, "scenario_3_rec_*.webp"))[0]

    out_dir = "/Users/admin/Desktop/COMPANY/UDYOG/submission_package"
    os.makedirs(out_dir, exist_ok=True)
    out_mp4_path = os.path.join(out_dir, "PAGADEV_DEEPTECH_Submission_Video.mp4")

    target_size = (1280, 720)
    frames = []

    # 1. Intro slide (4 seconds)
    intro_img = Image.open(intro_img_path).convert('RGB').resize(target_size, Image.BILINEAR)
    for _ in range(8): # 2 fps * 4 sec = 8 frames
        frames.append(intro_img)

    def extract_webp_frames(webp_path, max_frames=30):
        extracted = []
        im = Image.open(webp_path)
        total = getattr(im, 'n_frames', 1)
        step = max(1, total // max_frames)
        idx = 0
        while len(extracted) < max_frames:
            try:
                im.seek(idx)
                extracted.append(im.convert('RGB').resize(target_size, Image.BILINEAR))
                idx += step
                if idx >= total:
                    break
            except EOFError:
                break
        return extracted

    print("Extracting frames...")
    frames.extend(extract_webp_frames(rec1_path, 30))
    frames.extend(extract_webp_frames(rec2_path, 30))
    frames.extend(extract_webp_frames(rec3_path, 30))

    print(f"Total frames: {len(frames)}. Saving fast MP4...")
    # Use imageio to write mp4
    import imageio
    writer = imageio.get_writer(out_mp4_path, fps=2)
    for frame in frames:
        import numpy as np
        writer.append_data(np.array(frame))
    writer.close()
    print("MP4 Video successfully compiled!")

if __name__ == '__main__':
    process_fast_mp4()
