#!/usr/bin/env bash

echo "Stopping IoT Blockchain Dashboard components..."

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

if [ -f "$PROJECT_DIR/simulator/simulator.pid" ]; then
    kill $(cat "$PROJECT_DIR/simulator/simulator.pid") 2>/dev/null
    rm "$PROJECT_DIR/simulator/simulator.pid"
fi

if [ -f "$PROJECT_DIR/dashboard/dashboard.pid" ]; then
    kill $(cat "$PROJECT_DIR/dashboard/dashboard.pid") 2>/dev/null
    rm "$PROJECT_DIR/dashboard/dashboard.pid"
fi

if [ -f "$PROJECT_DIR/backend/backend.pid" ]; then
    kill $(cat "$PROJECT_DIR/backend/backend.pid") 2>/dev/null
    rm "$PROJECT_DIR/backend/backend.pid"
fi

pkill -f "python3 pico2w_simulator.py" 2>/dev/null || true
pkill -f "python3 app.py" 2>/dev/null || true
pkill -f "vite" 2>/dev/null || true

echo "All components stopped cleanly."
