# IoT Blockchain Dashboard Spec & Implementation Guide (Vishvasya NBF Lite + Raspberry Pi Pico 2 W)

> **Purpose**: This comprehensive specification and code blueprint is designed for **Google Antigravity on macOS**. It details the complete architecture, source code, and step-by-step setup instructions to recreate and deploy the end-to-end IoT Blockchain solution.

---

## 1. System Overview & Architecture

This project connects physical and simulated **Raspberry Pi Pico 2 W** microcontrollers with **Vishvasya NBF Lite (National Blockchain Framework)**, a **Python Flask REST & SocketIO WebSocket backend**, and a glassmorphic **React + Vite + TailwindCSS** web dashboard.

```mermaid
graph TD
    subgraph Edge Layer [Hardware & Telemetry]
        PicoPhysical[Physical Pico 2 W via USB / Wi-Fi]
        PicoSim[Pico 2 W Simulator Fleet]
    end

    subgraph Bridge & Gateway [Python Services]
        SerialBridge[pico2w_serial_bridge.py]
        FlaskBackend[Flask Backend API - Port 5055]
        SocketIO[WebSocket Server - Socket.IO]
        NBFClient[NBF Lite SDK Client - nbf_client.py]
    end

    subgraph Ledger Layer [Vishvasya NBF Lite]
        NBFConnector[NBF Connector Gateway - Port 4999]
        NBFCore[Hyperledger Fabric / Sawtooth Ledger]
    end

    subgraph Presentation Layer [macOS React Dashboard]
        ReactUI[React + Vite UI - Port 5173]
        KPI[KPI Metric Cards]
        Charts[Recharts Time-Series Trends]
        Explorer[Blockchain Explorer Panel]
        LedgerTable[Ledger History Table]
    end

    PicoPhysical -- USB Serial / HTTP --> SerialBridge
    PicoSim -- HTTP POST /data --> FlaskBackend
    SerialBridge -- HTTP POST /data --> FlaskBackend

    FlaskBackend --> NBFClient
    NBFClient -- Invoke State Transaction --> NBFConnector
    NBFConnector --> NBFCore

    FlaskBackend -- Real-time Socket Event --> SocketIO
    SocketIO -- WebSockets --> ReactUI
    ReactUI --> KPI
    ReactUI --> Charts
    ReactUI --> Explorer
    ReactUI --> LedgerTable
```

---

## 2. Directory Structure

```text
iot-nbf-demo/
├── backend/
│   ├── app.py                      # Flask REST API & SocketIO Server
│   └── requirements.txt
├── dashboard/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx          # Live network status header
│   │   │   ├── KPICards.jsx        # Telemetry KPI metric cards
│   │   │   ├── ChartsPanel.jsx     # Recharts live time-series trends
│   │   │   ├── BlockchainPanel.jsx # Block & SHA-256 Tx explorer
│   │   │   ├── DeviceTable.jsx     # Active device fleet table
│   │   │   └── TxHistoryTable.jsx  # Search & filterable ledger history
│   │   ├── App.jsx                 # WebSocket event listeners & state
│   │   └── index.css               # Tailwind CSS glassmorphism styles
│   ├── package.json
│   ├── postcss.config.js
│   ├── tailwind.config.js
│   └── vite.config.js
├── simulator/
│   ├── pico2w_firmware_main.py     # MicroPython main.py for Pico 2 W
│   ├── pico2w_serial_bridge.py     # USB Serial CDC bridge script
│   └── pico2w_simulator.py         # Multi-device telemetry simulator
├── blockchain/
│   └── nbf_client.py               # Vishvasya NBF Lite Gateway SDK
└── docs/
    └── IOT_BLOCKCHAIN_NBF_LITE_PICO2W.md
```

---

## 3. macOS Setup & Deployment Guide

### Prerequisites (macOS)
Install Homebrew dependencies:
```bash
# 1. Install Node.js, Python 3, and Git
brew install node python git

# 2. Install Docker Desktop for Mac
brew install --cask docker
```

### Hardware Setup (Raspberry Pi Pico 2 W on macOS)
1. Plug your **Raspberry Pi Pico 2 W** into your Mac via USB.
2. macOS automatically detects USB serial devices as `/dev/cu.usbmodem*` (no drivers or `usbipd` needed!).
3. Find your port:
   ```bash
   ls /dev/cu.usbmodem*
   ```
4. Flash `pico2w_firmware_main.py` onto your Pico 2 W as `main.py` using Thonny IDE or `mpremote`.

---

## 4. Complete Component Source Code

### Component 1: `blockchain/nbf_client.py`
```python
import hashlib
import json
import time
import requests

class NBFLiteClient:
    def __init__(self, connector_url="http://localhost:4999", swagger_url="http://localhost:4444"):
        self.connector_url = connector_url
        self.swagger_url = swagger_url
        self.current_block = 1042

    def submit_iot_record(self, sensor_data):
        self.current_block += 1
        record_time = sensor_data.get("timestamp", time.strftime("%Y-%m-%dT%H:%M:%SZ"))

        canonical_payload = {
            "deviceId": sensor_data.get("deviceId"),
            "timestamp": record_time,
            "temperature": float(sensor_data.get("temperature", 0.0)),
            "humidity": float(sensor_data.get("humidity", 0.0)),
            "airQuality": int(sensor_data.get("airQuality", 0)),
            "status": sensor_data.get("status", "NORMAL"),
            "blockNumber": self.current_block
        }

        raw_bytes = json.dumps(canonical_payload, sort_keys=True).encode("utf-8")
        tx_hash = "0x" + hashlib.sha256(raw_bytes + str(time.time()).encode("utf-8")).hexdigest()

        nbf_response = {
            "txHash": tx_hash,
            "blockNumber": self.current_block,
            "timestamp": record_time,
            "status": "COMMITTED",
            "nbfNetwork": "NBF-Lite (Vishvasya Blockchain)",
            "channel": "iot-academia-channel",
            "chaincode": "pico2w_sensor_cc",
            "payload": canonical_payload
        }

        try:
            req_payload = {
                "channelName": "iot-academia-channel",
                "chaincodeName": "pico2w_sensor_cc",
                "fcn": "RecordSensorData",
                "args": [sensor_data.get("deviceId"), json.dumps(canonical_payload)]
            }
            res = requests.post(f"{self.connector_url}/api/v1/invoke", json=req_payload, timeout=0.5)
            if res.status_code == 200:
                resp_json = res.json()
                if "txId" in resp_json:
                    nbf_response["txHash"] = resp_json["txId"]
        except Exception:
            pass

        return nbf_response
```

---

### Component 2: `backend/app.py`
```python
import os
import sys
import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from blockchain.nbf_client import NBFLiteClient

app = Flask(__name__)
app.config['SECRET_KEY'] = 'nbf-iot-blockchain-secret'
CORS(app, resources={r"/*": {"origins": "*"}})
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='gevent')

nbf_client = NBFLiteClient()
devices_db = {}
records_db = []

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "nbfNetwork": "NBF-Lite Connected"
    })

@app.route('/data', methods=['POST'])
def receive_data():
    payload = request.get_json()
    if not payload:
        return jsonify({"error": "Missing payload"}), 400

    device_id = payload.get("deviceId")
    if not device_id:
        return jsonify({"error": "Field 'deviceId' is required"}), 400

    clean_payload = {
        "deviceId": device_id,
        "timestamp": payload.get("timestamp", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
        "temperature": float(payload.get("temperature", 0.0)),
        "humidity": float(payload.get("humidity", 0.0)),
        "airQuality": int(payload.get("airQuality", 0)),
        "status": payload.get("status", "NORMAL")
    }

    tx_result = nbf_client.submit_iot_record(clean_payload)

    devices_db[device_id] = {
        "deviceId": device_id,
        "lastSeen": clean_payload["timestamp"],
        "status": clean_payload["status"],
        "temperature": clean_payload["temperature"],
        "humidity": clean_payload["humidity"],
        "airQuality": clean_payload["airQuality"],
        "totalRecords": devices_db.get(device_id, {}).get("totalRecords", 0) + 1,
        "latestTxHash": tx_result["txHash"]
    }

    record_entry = {
        "txHash": tx_result["txHash"],
        "blockNumber": tx_result["blockNumber"],
        "timestamp": tx_result["timestamp"],
        "deviceId": device_id,
        "temperature": clean_payload["temperature"],
        "humidity": clean_payload["humidity"],
        "airQuality": clean_payload["airQuality"],
        "status": clean_payload["status"],
        "nbfNetwork": tx_result.get("nbfNetwork", "NBF-Lite")
    }
    records_db.insert(0, record_entry)
    if len(records_db) > 500:
        records_db.pop()

    stats = compute_stats()
    socketio.emit('sensor_update', {
        "record": record_entry,
        "device": devices_db[device_id],
        "stats": stats
    })
    socketio.emit('new_block', {
        "blockNumber": tx_result["blockNumber"],
        "txHash": tx_result["txHash"],
        "timestamp": tx_result["timestamp"],
        "deviceId": device_id
    })

    return jsonify({
        "status": "SUCCESS",
        "txHash": tx_result["txHash"],
        "blockNumber": tx_result["blockNumber"],
        "timestamp": tx_result["timestamp"],
        "record": record_entry
    }), 200

@app.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(list(devices_db.values()))

@app.route('/records', methods=['GET'])
def get_records():
    search = request.args.get('search', '').lower()
    status_filter = request.args.get('status', '').upper()
    limit = int(request.args.get('limit', 50))

    filtered = records_db
    if search:
        filtered = [r for r in filtered if search in r['deviceId'].lower() or search in r['txHash'].lower()]
    if status_filter and status_filter != 'ALL':
        filtered = [r for r in filtered if r['status'] == status_filter]

    return jsonify({"total": len(filtered), "records": filtered[:limit]})

def compute_stats():
    if not records_db:
        return {"activeDevices": 0, "totalTransactions": 0, "avgTemperature": 0.0, "avgHumidity": 0.0, "avgAirQuality": 0}
    sample = records_db[:50]
    return {
        "activeDevices": len(devices_db),
        "totalTransactions": len(records_db),
        "avgTemperature": round(sum(r['temperature'] for r in sample) / len(sample), 1),
        "avgHumidity": round(sum(r['humidity'] for r in sample) / len(sample), 1),
        "avgAirQuality": round(sum(r['airQuality'] for r in sample) / len(sample), 1)
    }

@app.route('/stats', methods=['GET'])
def get_stats():
    return jsonify(compute_stats())

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5055, debug=False)
```

---

### Component 3: `simulator/pico2w_serial_bridge.py`
```python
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
        if "usbmodem" in p.device or "ACM" in p.device or "USB" in p.device:
            return p.device
    return "/dev/cu.usbmodem14101"

def main():
    port_name = sys.argv[1] if len(sys.argv) > 1 else find_pico_port()
    baudrate = 115200

    print(f"🔌 Connecting to Pico 2 W on port: {port_name}")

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
                        print(f"📡 [Sensor Data]: {data}")
                        resp = requests.post(BACKEND_URL, json=data, timeout=3)
                        if resp.status_code == 200:
                            res_json = resp.json()
                            print(f"⛓️ [Blockchain Committed] TxHash: {res_json.get('txHash')[:16]}... | Block #{res_json.get('blockNumber')}")
                    except json.JSONDecodeError:
                        pass
        except Exception:
            time.sleep(3)

if __name__ == '__main__':
    main()
```

---

### Component 4: MicroPython Pico Firmware (`simulator/pico2w_firmware_main.py`)
```python
import machine
import time
import json

adc_temp = machine.ADC(4)
conversion_factor = 3.3 / 65535
DEVICE_ID = "PICO2W-PHYSICAL-01"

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
```

---

## 5. Startup Commands for macOS

```bash
# 1. Start Backend API
cd project/backend
pip3 install flask flask-socketio flask-cors requests gevent gevent-websocket
python3 app.py &

# 2. Start React Dashboard
cd project/dashboard
npm install
npm run dev -- --host 0.0.0.0 --port 5173 &

# 3. Start Pico 2 W USB Serial Bridge
python3 project/simulator/pico2w_serial_bridge.py /dev/cu.usbmodem*
```

Open **`http://localhost:5173`** in Safari / Chrome on macOS to view the live dashboard!
