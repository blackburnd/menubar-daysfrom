#!/bin/bash
# Stop menubar-daysfrom

pkill -9 -f "menubar-daysfrom.py" 2>/dev/null

echo "menubar-daysfrom stopped"
