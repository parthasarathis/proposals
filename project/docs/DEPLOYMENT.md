# Deployment & Setup Guide: IoT Blockchain Dashboard with NBF Lite

This guide outlines the step-by-step installation and deployment process for running the full IoT Blockchain application on **Ubuntu 24.04 / WSL2**.

---

## 1. Prerequisites

Ensure the following tools are installed on your environment:

- **Node.js**: `v18.16.0` or higher (`nvm` recommended)
- **Python**: `v3.10` or higher (`pip` package installer)
- **Docker & Docker Compose**: Active Docker daemon (`docker-ce`)
- **NBF Lite**: Vishvasya National Blockchain Framework package running locally

---

## 2. Directory Structure

```text
project/
├── backend/            # Flask REST API & WebSocket Server
├── dashboard/          # React + Vite + TailwindCSS Frontend
├── simulator/          # Raspberry Pi Pico 2 W Telemetry Simulator
├── blockchain/         # NBF Lite Client SDK & Asset Model
└── docs/               # Architecture, Deployment & Troubleshooting docs
```

---

## 3. Environment Setup & Dependency Installation

### A. Backend Dependencies
```bash
cd project/backend
python3 -m pip install flask flask-socketio flask-cors requests gevent gevent-websocket
```

### B. Dashboard Dependencies
```bash
cd project/dashboard
npm install
```

---

## 4. Running the Application

You can launch all services using the provided startup script in `scripts/start-all.sh`:

```bash
chmod +x scripts/start-all.sh scripts/stop-all.sh
./scripts/start-all.sh
```

Or start components individually in separate terminal tabs:

1. **Start Backend Server**:
   ```bash
   cd project/backend
   python3 app.py
   ```

2. **Start IoT Simulator**:
   ```bash
   cd project/simulator
   python3 pico2w_simulator.py
   ```

3. **Start React Dashboard**:
   ```bash
   cd project/dashboard
   npm run dev
   ```

Open your browser at `http://localhost:5173` to view the live dashboard.
