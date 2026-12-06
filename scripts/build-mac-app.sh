#!/bin/bash
# Run ON a Mac to finalize TiAmoRompino.app for double-click use.
# Syncs sources/icon, sets executable bit, clears Gatekeeper quarantine.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE="$(cd "$SCRIPT_DIR/.." && pwd)"
APP="$BASE/TiAmoRompino.app"
RESOURCES="$APP/Contents/Resources"
MACOS="$APP/Contents/MacOS"
ICON="$BASE/icon"

echo "==> Assembling .app bundle at: $APP"

mkdir -p "$MACOS" "$RESOURCES"

# Sync sources into the bundle
cp "$BASE/app.py" "$RESOURCES/app.py"
cp "$BASE/preview/index.html" "$RESOURCES/index.html"

# Icon: prefer ready .icns; optionally rebuild with iconutil
if [[ -f "$ICON/AppIcon.icns" ]]; then
  cp "$ICON/AppIcon.icns" "$RESOURCES/AppIcon.icns"
elif [[ -d "$ICON/AppIcon.iconset" ]] && command -v iconutil >/dev/null 2>&1; then
  iconutil -c icns "$ICON/AppIcon.iconset" -o "$ICON/AppIcon.icns"
  cp "$ICON/AppIcon.icns" "$RESOURCES/AppIcon.icns"
else
  echo "WARNING: no AppIcon.icns found — Finder may show a generic icon."
fi

# Ensure Info.plist declares the icon (idempotent via Python or plutil)
PLIST="$APP/Contents/Info.plist"
if command -v plutil >/dev/null 2>&1; then
  plutil -replace CFBundleIconFile -string AppIcon "$PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleIconFile string AppIcon" "$PLIST" 2>/dev/null \
    || true
  plutil -replace CFBundleIconName -string AppIcon "$PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleIconName string AppIcon" "$PLIST" 2>/dev/null \
    || true
fi

chmod +x "$RESOURCES/app.py" 2>/dev/null || true
chmod +x "$MACOS/TiAmoRompino"
chmod +x "$SCRIPT_DIR/build-mac-app.sh" "$SCRIPT_DIR/open-preview.sh" "$SCRIPT_DIR/make-icns.sh" 2>/dev/null || true

# Clear quarantine so double-click works after download/AirDrop
if command -v xattr >/dev/null 2>&1; then
  xattr -cr "$APP" 2>/dev/null || true
fi

# Refresh Finder icon cache for this app (best-effort)
touch "$APP"
if command -v killall >/dev/null 2>&1; then
  killall Finder 2>/dev/null || true
fi

echo "==> Bundle ready for double-click."
echo "    $APP"
echo "    Icon: $RESOURCES/AppIcon.icns"
echo "    Or: open \"$APP\""
