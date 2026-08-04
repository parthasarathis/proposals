import os
import asyncio
import edge_tts

# 90-Second Master Narrative Scripts split into 6 precise acts
scripts = {
    "act_1": "Welcome to PAGADEV DEEPTECH's proposal presentation for the Udyog VTOL Autonomous Aerial Platform under the IHFC IIT Delhi Commercialization Grant call for INR 1.90 Crore.",
    "act_2": "Imported COTS unmanned aircraft create severe cost burdens exceeding 20 Lakhs per unit and lock domestic users into vulnerable foreign supply chains. Udyog addresses this gap by converting an indigenous physical prototype into a DGCA compliant 2.5 kilogram payload demonstrator.",
    "act_3": "As demonstrated in our physical airframe testing, the platform features a lightweight composite structure, integrated control surface actuators, and shielded avionics packaging engineered for rapid field deployment.",
    "act_4": "Compared to closed proprietary UAVs, Udyog VTOL delivers over 60 percent maintenance cost savings through modular composite fabrication and direct DGCA type certification readiness.",
    "act_5": "Our 24 month roadmap spans four 6 month phases: moving from CAD optimization and structural bench validation to controlled flight trials and pilot ready commercial demonstrator manufacturing.",
    "act_6": "We request a total grant outlay of INR 1.90 Crore structured across equipment, manpower, and flight certification. All IHFC evaluation criteria are fully satisfied."
}

output_dir = 'd:/proposals/vtol_proposal'
voice = "en-IN-PrabhatNeural"

async def generate_audio():
    files = []
    for key, text in scripts.items():
        out_path = os.path.join(output_dir, f"vtol_90s_{key}.mp3")
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(out_path)
        print(f"Generated: {out_path}")
        files.append(out_path)

if __name__ == "__main__":
    asyncio.run(generate_audio())
