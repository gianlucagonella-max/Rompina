#!/bin/bash
# Opens the HTML preview in the default browser (works on Mac; also useful locally).
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
HTML="$SCRIPT_DIR/../preview/index.html"
if command -v open >/dev/null 2>&1; then
  open "$HTML"
elif command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$HTML"
else
  echo "Apri nel browser: $HTML"
fi
