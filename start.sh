#!/bin/sh
# Start unter Linux / start on Linux
cd "$(dirname "$0")" && exec python3 -B start.py "$@"
