import asyncio
import os
import subprocess
import edge_tts

narrations = [
    "Welcome to Pagadev DeepTech. We present our physical Raspberry Pi Pico 2 W hardware telemetry node and Vishvasya NBF Lite IoT Blockchain Platform.",
    "Demonstrating real-time physical Pico 1 and Pico 2 W hardware board execution, active Wi-Fi HTTP telemetry streaming, and live Vishvasya NBF Lite blockchain ledger transaction commits. Thank you."
]

durations = [4.0, 20.2]

async def build_hw_audio():
    with open("d:/proposals/hw_concat.txt", "w") as clist:
        for idx, text in enumerate(narrations):
            raw_mp3 = f"d:/proposals/hw_t_{idx+1}.mp3"
            pad_mp3 = f"d:/proposals/hw_p_{idx+1}.mp3"
            comm = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
            await comm.save(raw_mp3)
            
            target_dur = durations[idx]
            subprocess.run(
                ["ffmpeg", "-i", raw_mp3, "-af", f"apad=whole_dur={target_dur}", "-c:a", "libmp3lame", "-y", pad_mp3],
                capture_output=True
            )
            clist.write(f"file '{pad_mp3}'\n")

    cmd = [
        "ffmpeg", "-i", "d:/proposals/hw_p_1.mp3", "-i", "d:/proposals/hw_p_2.mp3",
        "-filter_complex", "[0:a][1:a]concat=n=2:v=0:a=1[outa]",
        "-map", "[outa]", "-c:a", "libmp3lame", "-y", "d:/proposals/hw_narration_prabhat.mp3"
    ]
    subprocess.run(cmd, capture_output=True)
    print("Hardware prototype narration synthesized!")

if __name__ == "__main__":
    asyncio.run(build_hw_audio())
