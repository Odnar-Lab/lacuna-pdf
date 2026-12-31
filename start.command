#!/bin/sh
# Start unter macOS per Doppelklick / double-click start on macOS
cd "$(dirname "$0")" && exec python3 -B start.py "$@"
