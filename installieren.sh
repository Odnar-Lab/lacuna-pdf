#!/bin/sh
# Legt Verknüpfungen mit Symbol an (macOS: App in „Programme“ des Benutzers und auf dem Schreibtisch,
# Linux: Anwendungsmenü und Schreibtisch) und startet Lacuna PDF. Sonst wird nichts verändert.
cd "$(dirname "$0")" || exit 1
PY=$(command -v python3 || command -v python)
if [ -z "$PY" ] || ! "$PY" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
  echo "Python 3.10 oder neuer wird gebraucht / is required: https://www.python.org/downloads/"
  exit 1
fi
"$PY" -B verknuepfungen.py || exit 1
nohup "$PY" -B start.py >/dev/null 2>&1 &
