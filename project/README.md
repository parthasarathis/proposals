# IoT Blockchain Dashboard (Raspberry Pi Pico 2 W + Vishvasya NBF Lite)

An end-to-end IoT Blockchain solution integrating simulated Raspberry Pi Pico 2 W sensor telemetry with **Vishvasya NBF Lite (National Blockchain Framework)**, a Python Flask REST & WebSocket backend, and a glassmorphic **React + Vite + TailwindCSS** dashboard.

---

## 🌟 Key Features

- **Pico 2 W IoT Telemetry**: Simulated multi-device telemetry (`PICO2W-001`, `PICO2W-002`, `PICO2W-003`) transmitting temperature, humidity, and air quality every 5 seconds.
- **Vishvasya NBF Lite Blockchain Integration**: Ledger state recording with cryptographic transaction hash generation (`0x...`) and block height tracking.
- **Real-Time WebSockets**: Live telemetry & new block propagation without page refresh via Socket.IO.
- **Modern Glassmorphic UI**: High-end dark theme dashboard with KPI cards, Recharts time-series charts, Blockchain explorer panel, device status table, and filterable ledger history.

---

## 📁 Repository Structure

```text
project/
├── backend/
│   └── app.py               # Flask REST API & SocketIO Server
├── dashboard/
│   ├── src/                 # React + TailwindCSS components & App
│   ├── package.json
│   └── vite.config.js
├── simulator/
│   └── pico2w_simulator.py  # Raspberry Pi Pico 2 W sensor data generator
├── blockchain/
│   └── nbf_client.py        # Vishvasya NBF Lite SDK & Gateway Client
├── docs/
│   ├── ARCHITECTURE.md      # Architecture & Sequence Diagrams
│   ├── DEPLOYMENT.md        # Step-by-step Setup Guide
│   └── TROUBLESHOOTING.md   # Debugging & Resolution Steps
└── scripts/
    ├── start-all.sh         # Master launch script
    └── stop-all.sh          # Shutdown script
```

---

## 🚀 Quick Start

### 1. Execute Startup Script
```bash
chmod +x scripts/start-all.sh scripts/stop-all.sh
./scripts/start-all.sh
```

### 2. Access the Applications
- **Dashboard UI**: [http://localhost:5173](http://localhost:5173)
- **Backend API**: [http://localhost:5000/health](http://localhost:5000/health)
- **NBF Web Dashboard**: [http://localhost:80](http://localhost:80)

---

## 🔐 Default NBF Lite Credentials

- **SuperAdmin**: `http://localhost/superadminreg` | `superadmin@cdac.in` / `Cdac@123`
- **Admin**: `http://localhost/adminLogin` | `admin@cdac.in` / `Cdachyd@123`
- **Dept Admin**: `http://localhost/register` | `deptadmin@cdac.in` / `Cdac@123$`
