import asyncio
import os
import subprocess
import edge_tts

narrations = [
    # Part 1: Main Title Intro Slide (15.0s)
    "Welcome to Pagadev DeepTech. We present our Udyog V T O L Autonomous Aerial Platform, submitted for the I H F C I I T Delhi Commercialization Grant under the one point nine crore funding scheme.",
    
    # Part 2: Fabricated Airframe & Controller Prototype Video (17.9s)
    "Here we demonstrate the physical Udyog V T O L prototype build, featuring indigenous lightweight composite airframe geometry, custom fabricated structural mounts, and CAD-packaged avionics enclosure.",
    
    # Part 3: Prototype Subsystems & Integration Intro Slide (5.0s)
    "Demonstrating fabricated carbon fiber structural parts, modular assembly, and integrated embedded flight control electronics.",
    
    # Part 4: Physical Prototype Assembly Video (17.9s)
    "The embedded control bay houses custom avionics with CAD-informed spatial packaging, enabling rapid physical iteration, modular field maintenance, and mission-configurable payload integration.",
    
    # Part 5: Commercialization Roadmap & Grant Target Intro Slide (5.0s)
    "Commercialization roadmap targeting a total grant outlay of one point nine zero Crore Rupees over twenty four months.",
    
    # Part 6: Final Prototype Summary Video (17.9s)
    "Our structured twenty four month execution plan progresses from aerodynamic bench validation to controlled autonomous transition flight trials and D G C A deployment readiness. Thank you."
]

# Durations in seconds matching slide and video segments (Total ~78.7 seconds -> ~1:20 min master)
durations = [15.0, 17.9, 5.0, 17.9, 5.0, 17.9]

async def build_vtol_narrative():
    concat_list_path = "d:/proposals/vtol_master_concat.txt"
    with open(concat_list_path, "w") as clist:
        for idx, text in enumerate(narrations):
            raw_mp3 = f"d:/proposals/vtol_m_t_{idx+1}.mp3"
            pad_mp3 = f"d:/proposals/vtol_m_p_{idx+1}.mp3"
            comm = edge_tts.Communicate(text, "en-IN-PrabhatNeural")
            await comm.save(raw_mp3)
            
            target_dur = durations[idx]
            subprocess.run(
                ["ffmpeg", "-i", raw_mp3, "-af", f"apad=whole_dur={target_dur}", "-c:a", "libmp3lame", "-y", pad_mp3],
                capture_output=True
            )
            clist.write(f"file '{pad_mp3}'\n")

    cmd = [
        "ffmpeg", "-f", "concat", "-safe", "0", "-i", concat_list_path,
        "-c:a", "libmp3lame", "-y", "d:/proposals/vtol_master_narration_prabhat.mp3"
    ]
    subprocess.run(cmd, capture_output=True)
    print("VTOL Master Audio Narration Synthesized Successfully!")

if __name__ == "__main__":
    asyncio.run(build_vtol_narrative())
