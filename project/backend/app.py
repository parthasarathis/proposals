import os
import sys
import time
import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit

# Add parent and blockchain directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from blockchain.nbf_client import NBFLiteClient

app = Flask(__name__)
app.config['SECRET_KEY'] = 'nbf-iot-blockchain-secret-key'
CORS(app, resources={r"/*": {"origins": "*"}})
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='gevent')

nbf_client = NBFLiteClient()

# In-memory storage for IoT devices and blockchain transaction history
devices_db = {}
records_db = []
current_domain = "environment" # Options: "environment" | "water_quality"

DOMAINS = {
    "environment": {
        "name": "Environmental & Climate Telemetry",
        "units": {"m1": "°C", "m2": "%", "m3": "AQI"},
        "labels": {"m1": "Temperature", "m2": "Humidity", "m3": "Air Quality"}
    },
    "water_quality": {
        "name": "Water Quality & Pollution Monitoring",
        "units": {"m1": "pH", "m2": "NTU", "m3": "mg/L"},
        "labels": {"m1": "pH Level", "m2": "Turbidity", "m3": "Dissolved Oxygen"}
    }
}

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "nbfNetwork": "NBF-Lite Connected",
        "domain": current_domain
    })

@app.route('/domain', methods=['GET', 'POST'])
def handle_domain():
    global current_domain
    if request.method == 'POST':
        data = request.get_json() or {}
        new_domain = data.get('domain')
        if new_domain in DOMAINS:
            current_domain = new_domain
            socketio.emit('domain_changed', {"domain": current_domain, "info": DOMAINS[current_domain]})
            return jsonify({"status": "SUCCESS", "domain": current_domain}), 200
        return jsonify({"error": "Invalid domain"}), 400
    return jsonify({"domain": current_domain, "info": DOMAINS[current_domain], "allDomains": DOMAINS})

@app.route('/data', methods=['POST'])
def receive_data():
    payload = request.get_json()
    if not payload:
        return jsonify({"error": "Invalid or missing JSON payload"}), 400

    device_id = payload.get("deviceId")
    if not device_id or not isinstance(device_id, str):
        return jsonify({"error": "Field 'deviceId' is required and must be a string"}), 400

    domain = payload.get("domain", current_domain)

    # Metric extraction supporting both domain formats
    val_m1 = float(payload.get("temperature", payload.get("ph", 7.2)))
    val_m2 = float(payload.get("humidity", payload.get("turbidity", 4.5)))
    val_m3 = float(payload.get("airQuality", payload.get("dissolvedOxygen", 7.8)))
    flow_rate = float(payload.get("flowRate", 12.5))

    status = payload.get("status", "NORMAL")
    if status not in ["NORMAL", "WARNING", "CRITICAL"]:
        status = "NORMAL"

    clean_payload = {
        "deviceId": device_id,
        "domain": domain,
        "timestamp": payload.get("timestamp", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
        "m1": val_m1,
        "m2": val_m2,
        "m3": val_m3,
        "flowRate": flow_rate,
        # Legacy backwards compatibility keys
        "temperature": val_m1,
        "humidity": val_m2,
        "airQuality": val_m3,
        "status": status
    }

    # 1. Submit to NBF Lite Blockchain
    try:
        tx_result = nbf_client.submit_iot_record(clean_payload)
    except Exception as e:
        return jsonify({"error": f"Blockchain transaction submission failed: {str(e)}"}), 500

    # 2. Update Device State
    devices_db[device_id] = {
        "deviceId": device_id,
        "domain": domain,
        "lastSeen": clean_payload["timestamp"],
        "status": clean_payload["status"],
        "m1": val_m1,
        "m2": val_m2,
        "m3": val_m3,
        "flowRate": flow_rate,
        "temperature": val_m1,
        "humidity": val_m2,
        "airQuality": val_m3,
        "totalRecords": devices_db.get(device_id, {}).get("totalRecords", 0) + 1,
        "latestTxHash": tx_result["txHash"]
    }

    # 3. Store Record
    record_entry = {
        "txHash": tx_result["txHash"],
        "blockNumber": tx_result["blockNumber"],
        "timestamp": tx_result["timestamp"],
        "deviceId": device_id,
        "domain": domain,
        "m1": val_m1,
        "m2": val_m2,
        "m3": val_m3,
        "flowRate": flow_rate,
        "temperature": val_m1,
        "humidity": val_m2,
        "airQuality": val_m3,
        "status": status,
        "nbfNetwork": tx_result.get("nbfNetwork", "NBF-Lite")
    }
    records_db.insert(0, record_entry)
    if len(records_db) > 500:
        records_db.pop()

    # 4. Broadcast real-time WebSocket event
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
        filtered = [
            r for r in filtered
            if search in r['deviceId'].lower() or search in r['txHash'].lower()
        ]
    if status_filter and status_filter != 'ALL':
        filtered = [r for r in filtered if r['status'] == status_filter]

    return jsonify({
        "total": len(filtered),
        "records": filtered[:limit]
    })

def compute_stats():
    active_devices = len(devices_db)
    total_tx = len(records_db)
    if not records_db:
        return {
            "activeDevices": 0,
            "totalTransactions": 0,
            "avgTemperature": 0.0,
            "avgHumidity": 0.0,
            "avgAirQuality": 0.0,
            "avgM1": 0.0,
            "avgM2": 0.0,
            "avgM3": 0.0,
            "avgFlow": 0.0,
            "domain": current_domain
        }
    
    sample = records_db[:50]
    avg_temp = round(sum(r.get('temperature', 0.0) for r in sample) / len(sample), 1)
    avg_hum = round(sum(r.get('humidity', 0.0) for r in sample) / len(sample), 1)
    avg_aqi = round(sum(r.get('airQuality', 0.0) for r in sample) / len(sample), 1)
    avg_m1 = round(sum(r.get('m1', r.get('temperature', 0.0)) for r in sample) / len(sample), 2)
    avg_m2 = round(sum(r.get('m2', r.get('humidity', 0.0)) for r in sample) / len(sample), 2)
    avg_m3 = round(sum(r.get('m3', r.get('airQuality', 0.0)) for r in sample) / len(sample), 2)
    avg_flow = round(sum(r.get('flowRate', 12.0) for r in sample) / len(sample), 1)

    return {
        "activeDevices": active_devices,
        "totalTransactions": total_tx,
        "avgTemperature": avg_temp,
        "avgHumidity": avg_hum,
        "avgAirQuality": avg_aqi,
        "avgM1": avg_m1,
        "avgM2": avg_m2,
        "avgM3": avg_m3,
        "avgFlow": avg_flow,
        "domain": current_domain
    }

@app.route('/stats', methods=['GET'])
def get_stats():
    return jsonify(compute_stats())

if __name__ == '__main__':
    print("🚀 [NBF Backend Server] Starting Flask-SocketIO server on port 5055...")
    socketio.run(app, host='0.0.0.0', port=5055, debug=False)
