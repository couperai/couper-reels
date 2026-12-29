#!/bin/bash
# once per new computer/chat: bash setup.sh
cd "$(dirname "$0")"; npm init -y >/dev/null 2>&1; npm i three@0.188.0 playwright --no-audit --no-fund | tail -1
[ -x /usr/bin/google-chrome ] || npx playwright install chromium
python3 -c "import cv2,PIL,numpy" 2>/dev/null || pip install -q --break-system-packages opencv-python-headless pillow numpy
python3 unpack.py; mkdir -p clips media stills; echo READY
