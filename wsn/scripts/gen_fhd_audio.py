import asyncio
import os
import subprocess
import edge_tts

narrations = [
    "Welcome to Pagadev DeepTech. We present our Sovereign Industry 5.0 WSN Platform and Vishvasya NBF Lite IoT Blockchain, submitted for the IHFC IIT Delhi Commercialization Grant.",
    "Demonstrating physical Raspberry Pi Pico 1 and Pico 2 W active hardware telemetry nodes, real-time Wi-Fi HTTP streaming, and live Vishvasya NBF Lite blockchain ledger transaction commits.",
    "Scenario 1: Industrial Climate and Environment Monitoring. Displaying real-time temperature, relative ambient humidity, and continuous Air Quality Index monitoring via Pico 2 W active node telemetry.",
    "Scenario 2: Industrial Water Quality and Effluent Domain. Monitoring p H acidity levels, chemical turbidity in N T U, and dissolved oxygen to ensure strict industrial effluent compliance.",
    "Scenario 3: Vishvasya NBF Lite Blockchain Ledger. Providing zero-trust cryptographic verification, block SHA-256 hashes, and instant Q R code verification certificates. Thank you."
]

durations = [4.0, 20.2, 18.0, 18.0, 19.4]

async def build_fullhd_audio():
    with open("d:/proposals/fullhd_concat.txt", "w") as clist:
        for idx, text in enumerate(narrations):
            raw_mp3 = f"d:/proposals/fhd_t_{idx+1}.mp3"
            pad_mp3 = f"d:/proposals/fhd_p_{idx+1}.mp3"
            comm = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
            await comm.save(raw_mp3)
            
            target_dur = durations[idx]
            subprocess.run(
                ["ffmpeg", "-i", raw_mp3, "-af", f"apad=whole_dur={target_dur}", "-c:a", "libmp3lame", "-y", pad_mp3],
                capture_output=True
            )
            clist.write(f"file '{pad_mp3}'\n")

    cmd = [
        "ffmpeg", "-i", "d:/proposals/fhd_p_1.mp3", "-i", "d:/proposals/fhd_p_2.mp3",
        "-i", "d:/proposals/fhd_p_3.mp3", "-i", "d:/proposals/fhd_p_4.mp3",
        "-i", "d:/proposals/fhd_p_5.mp3",
        "-filter_complex", "[0:a][1:a][2:a][3:a][4:a]concat=n=5:v=0:a=1[outa]",
        "-map", "[outa]", "-c:a", "libmp3lame", "-y", "d:/proposals/fhd_narration_prabhat.mp3"
    ]
    subprocess.run(cmd, capture_output=True)
    print("FullHD master narration synthesized!")

if __name__ == "__main__":
    asyncio.run(build_fullhd_audio())
