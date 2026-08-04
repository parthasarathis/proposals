import asyncio
import os
import subprocess
import edge_tts

narrations = [
    # Part 1: Main Title Intro Slide (LaTeX Slide 1) -> 4.0s
    "Welcome to Pagadev DeepTech. We present our Next-Generation Cyber-Physical Systems and Vishvasya NBF Lite IoT Blockchain Platform, submitted for the IHFC IIT Delhi Commercialization Grant Application.",
    
    # Part 2: Physical Hardware Prototype Video -> 20.2s
    "Demonstrating physical Raspberry Pi Pico 1 and Pico 2 W hardware telemetry nodes, real-time Wi-Fi HTTP streaming, and live Vishvasya NBF Lite blockchain ledger transaction commits.",
    
    # Part 3: Scenario 1 Card (LaTeX Slide 2) -> 3.0s
    "Scenario 1: Industrial Climate and Environment Monitoring.",
    
    # Part 4: Live DApp Demo 1 -> 15.0s
    "Displaying real-time temperature, relative ambient humidity, and continuous Air Quality Index monitoring via Pico 2 W active node telemetry with real-time trend charts.",
    
    # Part 5: Scenario 2 Card (LaTeX Slide 3) -> 3.0s
    "Scenario 2: Industrial Water Quality and Effluent Monitoring.",
    
    # Part 6: Live DApp Demo 2 -> 15.0s
    "Monitoring p H acidity levels, chemical turbidity in N T U, and dissolved oxygen to ensure strict industrial effluent compliance.",
    
    # Part 7: Scenario 3 Card (LaTeX Slide 4) -> 3.0s
    "Scenario 3: Vishvasya NBF Lite Cryptographic Ledger.",
    
    # Part 8: Live DApp Demo 3 -> 16.8s
    "Providing zero-trust cryptographic verification, block SHA-256 hashes, WebSocket receipts, and instant Q R code verification certificates. Thank you."
]

durations = [4.0, 20.2, 3.0, 15.0, 3.0, 15.0, 3.0, 16.8]

async def build_master_80s_audio():
    with open("d:/proposals/m80_concat.txt", "w") as clist:
        for idx, text in enumerate(narrations):
            raw_mp3 = f"d:/proposals/m80_t_{idx+1}.mp3"
            pad_mp3 = f"d:/proposals/m80_p_{idx+1}.mp3"
            comm = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
            await comm.save(raw_mp3)
            
            target_dur = durations[idx]
            subprocess.run(
                ["ffmpeg", "-i", raw_mp3, "-af", f"apad=whole_dur={target_dur}", "-c:a", "libmp3lame", "-y", pad_mp3],
                capture_output=True
            )
            clist.write(f"file '{pad_mp3}'\n")

    cmd = [
        "ffmpeg", "-i", "d:/proposals/m80_p_1.mp3", "-i", "d:/proposals/m80_p_2.mp3",
        "-i", "d:/proposals/m80_p_3.mp3", "-i", "d:/proposals/m80_p_4.mp3",
        "-i", "d:/proposals/m80_p_5.mp3", "-i", "d:/proposals/m80_p_6.mp3",
        "-i", "d:/proposals/m80_p_7.mp3", "-i", "d:/proposals/m80_p_8.mp3",
        "-filter_complex", "[0:a][1:a][2:a][3:a][4:a][5:a][6:a][7:a]concat=n=8:v=0:a=1[outa]",
        "-map", "[outa]", "-c:a", "libmp3lame", "-y", "d:/proposals/master_80s_narration_prabhat.mp3"
    ]
    subprocess.run(cmd, capture_output=True)
    print("Master 8-part Prabhat narration synthesized successfully!")

if __name__ == "__main__":
    asyncio.run(build_master_80s_audio())
