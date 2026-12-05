#!/bin/sh
# Использование: ./run.sh [файл.conf]
set -e
cd "$(dirname "$0")"
PYTHON=.venv/bin/python
[ -x "$PYTHON" ] || PYTHON=python3
"$PYTHON" src/config2json.py --input "${1:-examples/web_server.conf}"
