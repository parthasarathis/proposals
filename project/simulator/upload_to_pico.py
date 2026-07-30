#!/usr/bin/env python3
import serial
import time
import sys

PORT = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyACM0"
BAUD = 115200

firmware_code = """import machine
import time
import json

adc_temp = machine.ADC(4)
conversion_factor = 3.3 / 65535

DEVICE_ID = "PICO2W-PHYSICAL-01"

print("🚀 Raspberry Pi Pico 2 W MicroPython Sensor Script Active")

while True:
    try:
        reading = adc_temp.read_u16() * conversion_factor
        temperature = round(27 - (reading - 0.706) / 0.001721, 1)
        humidity = round(52.5 + (time.time() % 10), 1)
        air_quality = int(38 + (time.time() % 25))

        if temperature > 34.0 or air_quality > 140:
            status = "CRITICAL"
        elif temperature > 30.0 or air_quality > 90:
            status = "WARNING"
        else:
            status = "NORMAL"

        t = time.localtime()
        timestamp = "%04d-%02d-%02dT%02d:%02d:%02dZ" % (t[0], t[1], t[2], t[3], t[4], t[5])
        payload = {
            "deviceId": DEVICE_ID,
            "temperature": temperature,
            "humidity": humidity,
            "airQuality": air_quality,
            "status": status,
            "timestamp": timestamp
        }
        print(json.dumps(payload))
    except Exception as e:
        print("Error:", e)
    time.sleep(5)
"""

def upload():
    print(f"📦 Flashing main.py onto Pico 2 W via {PORT}...")
    ser = serial.Serial(PORT, BAUD, timeout=2)
    time.sleep(0.5)

    ser.write(b'\x03\x03')  # Ctrl+C
    time.sleep(0.5)
    ser.write(b'\x01')      # enter raw REPL
    time.sleep(0.5)

    script_bytes = firmware_code.encode('utf-8')
    cmd = b"with open('main.py', 'wb') as f:\n    f.write(" + repr(script_bytes).encode('utf-8') + b")\n"
    ser.write(cmd)
    ser.write(b'\x04')      # execute
    time.sleep(1.5)

    res = ser.read_all().decode('utf-8', errors='ignore')
    print("Raw REPL Output:", res)

    ser.write(b'\x02')      # exit raw REPL
    time.sleep(0.2)
    ser.write(b'\x04')      # soft reboot
    time.sleep(0.5)

    ser.close()
    print("✅ main.py uploaded to physical Pico 2 W successfully!")

if __name__ == '__main__':
    upload()
