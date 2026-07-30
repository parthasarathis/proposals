#!/usr/bin/env python3
import serial
import serial.tools.list_ports
import json
import requests
import time
import sys

BACKEND_URL = "http://localhost:5055/data"

def find_pico_port():
    ports = serial.tools.list_ports.comports()
    for p in ports:
        if "Pico" in p.description or "ACM" in p.device or "USB" in p.device:
            return p.device
    if ports:
        return ports[0].device
    return "/dev/ttyACM0"

def main():
    port_name = sys.argv[1] if len(sys.argv) > 1 else find_pico_port()
    baudrate = 115200

    print(f"🔌 [Physical Pico 2 W Bridge] Attempting connection on port: {port_name} @ {baudrate} baud")

    while True:
        try:
            with serial.Serial(port_name, baudrate, timeout=2) as ser:
                print(f"✅ Connected to physical Raspberry Pi Pico 2 W on {port_name}!")
                while True:
                    line = ser.readline().decode('utf-8', errors='ignore').strip()
                    if not line:
                        continue
                    try:
                        data = json.loads(line)
                        print(f"📡 [Physical Sensor Data Received]: {data}")
                        
                        # Forward payload to NBF Lite Flask Backend
                        resp = requests.post(BACKEND_URL, json=data, timeout=3)
                        if resp.status_code == 200:
                            res_json = resp.json()
                            print(f"⛓️ [NBF Lite Blockchain Committed] TxHash: {res_json.get('txHash')[:16]}... | Block #{res_json.get('blockNumber')}")
                    except json.JSONDecodeError:
                        # Raw text debug output from MicroPython console
                        print(f"📟 [Pico 2 W Console Output]: {line}")
                    except Exception as e:
                        print(f"⚠️ Error forwarding to backend: {e}")
        except (serial.SerialException, FileNotFoundError):
            print(f"⌛ Waiting for physical Pico 2 W to connect on {port_name}... (Retrying in 3s)")
            time.sleep(3)

if __name__ == '__main__':
    main()
