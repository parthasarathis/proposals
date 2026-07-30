#!/usr/bin/env python3
import time
import random
import datetime
import requests
import sys

BACKEND_URL = "http://localhost:5055/data"

ENV_DEVICES = [
    {"id": "PICO2W-ENV-001", "base_temp": 24.0, "base_hum": 55.0, "base_aqi": 35},
    {"id": "PICO2W-ENV-002", "base_temp": 28.5, "base_hum": 62.0, "base_aqi": 85},
    {"id": "PICO2W-WATER-001", "base_ph": 7.3, "base_turb": 3.8, "base_do": 8.1, "base_flow": 14.2},
    {"id": "PICO2W-WATER-002", "base_ph": 6.4, "base_turb": 12.5, "base_do": 5.2, "base_flow": 8.5},
]

def generate_telemetry(device):
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if "WATER" in device["id"]:
        ph = round(max(0.0, min(14.0, device["base_ph"] + random.uniform(-0.3, 0.3))), 2)
        turb = round(max(0.0, device["base_turb"] + random.uniform(-1.0, 1.5)), 2)
        do = round(max(0.0, device["base_do"] + random.uniform(-0.4, 0.4)), 2)
        flow = round(max(0.0, device["base_flow"] + random.uniform(-0.8, 0.8)), 1)

        if ph < 6.5 or ph > 8.5 or turb > 10.0 or do < 6.0:
            status = "WARNING" if turb < 15.0 else "CRITICAL"
        else:
            status = "NORMAL"

        return {
            "deviceId": device["id"],
            "domain": "water_quality",
            "timestamp": ts,
            "ph": ph,
            "turbidity": turb,
            "dissolvedOxygen": do,
            "flowRate": flow,
            "status": status
        }
    else:
        temp_var = round(random.uniform(-1.5, 1.5), 1)
        hum_var = round(random.uniform(-2.0, 2.0), 1)
        aqi_var = random.randint(-5, 5)

        temp = round(device["base_temp"] + temp_var, 1)
        hum = round(max(20.0, min(95.0, device["base_hum"] + hum_var)), 1)
        aqi = max(10, min(300, device["base_aqi"] + aqi_var))

        if temp > 34.0 or aqi > 140:
            status = "CRITICAL"
        elif temp > 30.0 or aqi > 90:
            status = "WARNING"
        else:
            status = "NORMAL"

        return {
            "deviceId": device["id"],
            "domain": "environment",
            "timestamp": ts,
            "temperature": temp,
            "humidity": hum,
            "airQuality": aqi,
            "status": status
        }

def main():
    interval = 4
    if len(sys.argv) > 1:
        try:
            interval = int(sys.argv[1])
        except ValueError:
            pass

    print(f"🚀 [Raspberry Pi Pico 2 W Multi-Industrial Simulator] Streaming telemetry every {interval}s to {BACKEND_URL}")
    print("Press Ctrl+C to stop.")

    while True:
        for device in ENV_DEVICES:
            payload = generate_telemetry(device)
            try:
                resp = requests.post(BACKEND_URL, json=payload, timeout=3)
                if resp.status_code == 200:
                    data = resp.json()
                    metric_str = f"pH:{payload['ph']} Turb:{payload['turbidity']} NTU" if "ph" in payload else f"Temp:{payload['temperature']}°C AQI:{payload['airQuality']}"
                    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] ✅ {device['id']} | {metric_str} | TxHash: {data.get('txHash', 'N/A')[:14]}... | Block #{data.get('blockNumber')}")
                else:
                    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] ❌ {device['id']} | Server Error: {resp.status_code}")
            except requests.exceptions.ConnectionError:
                print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] ⚠️ {device['id']} | Backend not reachable at {BACKEND_URL}")
            except Exception as e:
                print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] ⚠️ {device['id']} | Error: {e}")

        time.sleep(interval)

if __name__ == "__main__":
    main()
