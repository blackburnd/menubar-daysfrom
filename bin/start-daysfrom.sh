#!/bin/bash
# Start menubar-daysfrom

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

# Kill any existing instance
pkill -9 -f "menubar-daysfrom.py" 2>/dev/null
sleep 1

# Start the app using the virtual environment
cd "$PROJECT_DIR"
nohup "$PROJECT_DIR/venv/bin/python" menubar-daysfrom.py > /tmp/daysfrom.out 2>&1 &

echo "menubar-daysfrom started (PID: $!)"
