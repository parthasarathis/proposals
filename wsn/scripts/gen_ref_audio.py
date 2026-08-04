import asyncio
import os
import subprocess
import edge_tts

narrations = [
    "Welcome to Pagadev DeepTech. We present our Next-Generation Cyber-Physical Systems and Vishvasya NBF Lite IoT Blockchain Platform, submitted for the IHFC IIT Delhi Commercialization Grant.",
    "Scenario 1: Industrial Climate and Environment Monitoring. Displaying real-time temperature, relative ambient humidity, and continuous Air Quality Index monitoring via Pico 2 W active node telemetry.",
    "Here we see live IoT Blockchain DApp telemetry with incoming Pico 2 W sensor streams and real-time Vishvasya NBF Lite blockchain ledger block transaction history.",
    "Scenario 2: Industrial Water Quality and Effluent Domain. Monitoring p H acidity levels, chemical turbidity in N T U, and dissolved oxygen to ensure strict industrial effluent compliance.",
    "The DApp seamlessly updates water quality telemetry metrics and anchors verified cryptographic block transactions directly to the Vishvasya National Blockchain Framework.",
    "Scenario 3: Vishvasya NBF Lite Blockchain Ledger. Providing zero-trust cryptographic verification, block SHA-256 hashes, and WebSocket receipts for tamper-proof audit trails.",
    "Here the live blockchain inspector demonstrates cryptographic block integrity and generates instant Q R code verification certificates. Thank you."
]

durations = [4.0, 3.0, 15.0, 3.0, 15.0, 3.0, 16.4]

async def build_exact_narrative():
    with open("d:/proposals/ref_concat.txt", "w") as clist:
        for idx, text in enumerate(narrations):
            raw_mp3 = f"d:/proposals/ref_t_{idx+1}.mp3"
            pad_mp3 = f"d:/proposals/ref_p_{idx+1}.mp3"
            comm = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
            await comm.save(raw_mp3)
            
            target_dur = durations[idx]
            subprocess.run(
                ["ffmpeg", "-i", raw_mp3, "-af", f"apad=whole_dur={target_dur}", "-c:a", "libmp3lame", "-y", pad_mp3],
                capture_output=True
            )
            clist.write(f"file '{pad_mp3}'\n")

    cmd = [
        "ffmpeg", "-i", "d:/proposals/ref_p_1.mp3", "-i", "d:/proposals/ref_p_2.mp3",
        "-i", "d:/proposals/ref_p_3.mp3", "-i", "d:/proposals/ref_p_4.mp3",
        "-i", "d:/proposals/ref_p_5.mp3", "-i", "d:/proposals/ref_p_6.mp3",
        "-i", "d:/proposals/ref_p_7.mp3",
        "-filter_complex", "[0:a][1:a][2:a][3:a][4:a][5:a][6:a]concat=n=7:v=0:a=1[outa]",
        "-map", "[outa]", "-c:a", "libmp3lame", "-y", "d:/proposals/ref_narration_prabhat.mp3"
    ]
    subprocess.run(cmd, capture_output=True)
    print("Exact reference video narrative synthesized!")

if __name__ == "__main__":
    asyncio.run(build_exact_narrative())
