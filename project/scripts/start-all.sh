#!/usr/bin/env bash

echo "========================================================="
echo "   Launching IoT Blockchain Dashboard (NBF Lite Demo)   "
echo "========================================================="

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

export N_PREFIX="$HOME/.n"
export PATH="$N_PREFIX/bin:$PATH"

# 1. Start Backend Server
echo "1. Starting Flask Backend Server (Port 5055)..."
cd "$PROJECT_DIR/backend"
source "$PROJECT_DIR/venv/bin/activate"
python3 app.py > backend.log 2>&1 &
BACKEND_PID=$!
echo $BACKEND_PID > backend.pid
sleep 2

# 2. Start Dashboard
echo "2. Starting React Dashboard Dev Server (Port 5173)..."
cd "$PROJECT_DIR/dashboard"
npm run dev -- --host 0.0.0.0 > dashboard.log 2>&1 &
DASHBOARD_PID=$!
echo $DASHBOARD_PID > dashboard.pid
sleep 2

# 3. Start IoT Telemetry Simulator
echo "3. Starting Raspberry Pi Pico 2 W Telemetry Simulator..."
cd "$PROJECT_DIR/simulator"
source "$PROJECT_DIR/venv/bin/activate"
python3 pico2w_simulator.py > simulator.log 2>&1 &
SIMULATOR_PID=$!
echo $SIMULATOR_PID > simulator.pid

echo "========================================================="
echo " ✅ All IoT Blockchain components launched successfully!"
echo "   - Dashboard UI: http://localhost:5173"
echo "   - Backend API:  http://localhost:5055/health"
echo "========================================================="
