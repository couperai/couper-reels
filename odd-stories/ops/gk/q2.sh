#!/bin/bash
cd "$(dirname "$0")"; while pgrep -f "rv.sh P15" >/dev/null; do sleep 3; done; ./rv.sh B1 B2 B3 B4 B5 B6 B7 B8 B9 B10 > rv_batt.log 2>&1
