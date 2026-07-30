# MicroPython Firmware for Raspberry Pi Pico 2 W
# Flash this file as 'main.py' onto your Pico 2 W board

import machine
import time
import json

# Setup onboard ADC for internal temperature sensor (ADC 4)
adc_temp = machine.ADC(4)
conversion_factor = 3.3 / (65535)

DEVICE_ID = "PICO2W-PHYSICAL-01"

print("🚀 Raspberry Pi Pico 2 W Firmware Started")

while True:
    # Read onboard temperature sensor voltage
    reading = adc_temp.read_u16() * conversion_factor
    # Convert voltage to Celsius (approximate for RP2040/RP2350 onboard sensor)
    temperature = round(27 - (reading - 0.706) / 0.001721, 1)
    
    # Read simulated/analog humidity & AQI values
    humidity = round(50.0 + (time.time() % 15), 1)
    air_quality = int(40 + (time.time() % 30))

    if temperature > 34.0 or air_quality > 140:
        status = "CRITICAL"
    elif temperature > 30.0 or air_quality > 90:
        status = "WARNING"
    else:
        status = "NORMAL"

    payload = {
        "deviceId": DEVICE_ID,
        "temperature": temperature,
        "humidity": humidity,
        "airQuality": air_quality,
        "status": status,
        "timestamp": time.time()
    }

    # Print JSON line over USB Serial CDC
    print(json.dumps(payload))
    time.sleep(5)
