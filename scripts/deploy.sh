#!/bin/bash
# Simple deployment script
pkill -9 -f "python -m src.main"
nohup python3 -m src.main > telegram_bridge.log 2>&1 &
echo "Telegram Bridge started in background."
