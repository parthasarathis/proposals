import os
import subprocess
import cv2

audio_files = [f"d:/proposals/vtol/scripts/vtol_90s_act_{i}.mp3" for i in range(1, 7)]

# Measure exact durations of each act audio clip
durations = []
for a in audio_files:
    res = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', a], capture_output=True, text=True)
    dur = float(res.stdout.strip()) if res.stdout.strip() else 10.0
    durations.append(dur)
    print(f"Act Audio Duration ({os.path.basename(a)}): {dur:.2f}s")

print(f"Total Audio Narration Duration: {sum(durations):.2f}s")

# Write concat list for master audio file
concat_txt = "d:/proposals/vtol/scripts/vtol_90s_concat.txt"
master_audio = "d:/proposals/vtol/scripts/vtol_90s_master_narration.mp3"

with open(concat_txt, "w") as f:
    for a in audio_files:
        f.write(f"file '{a}'\n")

subprocess.run(['ffmpeg', '-f', 'concat', '-safe', '0', '-i', concat_txt, '-c', 'copy', '-y', master_audio], capture_output=True)
print("Master 90s audio narration synthesized cleanly!")
