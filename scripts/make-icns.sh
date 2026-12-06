#!/bin/bash
# Rebuild AppIcon.icns on Mac from the iconset (uses Apple iconutil).
# Usually not needed — a ready AppIcon.icns is already shipped.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE="$(cd "$SCRIPT_DIR/.." && pwd)"
ICON="$BASE/icon"
ICONSET="$ICON/AppIcon.iconset"
OUT="$ICON/AppIcon.icns"
RESOURCES="$BASE/TiAmoRompino.app/Contents/Resources"

if [[ ! -d "$ICONSET" ]]; then
  echo "Missing iconset at $ICONSET"
  exit 1
fi

if ! command -v iconutil >/dev/null 2>&1; then
  echo "iconutil not found (macOS only). Keeping existing AppIcon.icns."
  exit 0
fi

iconutil -c icns "$ICONSET" -o "$OUT"
cp "$OUT" "$RESOURCES/AppIcon.icns"
echo "Wrote $OUT and copied to Resources/"
