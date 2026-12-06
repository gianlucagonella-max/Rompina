#!/bin/bash
# Sync HTML + icon into TiAmoRompino.app and clear quarantine (run on Mac).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE="$(cd "$SCRIPT_DIR/.." && pwd)"
APP="$BASE/TiAmoRompino.app"
RESOURCES="$APP/Contents/Resources"
MACOS="$APP/Contents/MacOS"
ICON="$BASE/icon"

echo "==> Assembling HTML-first .app at: $APP"

mkdir -p "$MACOS" "$RESOURCES"

cp "$BASE/preview/index.html" "$RESOURCES/index.html"
# Ensure tkinter is not shipped in the bundle
rm -f "$RESOURCES/app.py"

if [[ -f "$ICON/AppIcon.icns" ]]; then
  cp "$ICON/AppIcon.icns" "$RESOURCES/AppIcon.icns"
elif [[ -d "$ICON/AppIcon.iconset" ]] && command -v iconutil >/dev/null 2>&1; then
  iconutil -c icns "$ICON/AppIcon.iconset" -o "$ICON/AppIcon.icns"
  cp "$ICON/AppIcon.icns" "$RESOURCES/AppIcon.icns"
else
  echo "WARNING: no AppIcon.icns found — Finder may show a generic icon."
fi

PLIST="$APP/Contents/Info.plist"
if command -v plutil >/dev/null 2>&1; then
  plutil -replace CFBundleIconFile -string AppIcon "$PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleIconFile string AppIcon" "$PLIST" 2>/dev/null \
    || true
  plutil -replace CFBundleIconName -string AppIcon "$PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleIconName string AppIcon" "$PLIST" 2>/dev/null \
    || true
fi

chmod +x "$MACOS/TiAmoRompino"
chmod +x "$SCRIPT_DIR/build-mac-app.sh" "$SCRIPT_DIR/open-preview.sh" "$SCRIPT_DIR/make-icns.sh" 2>/dev/null || true

if command -v xattr >/dev/null 2>&1; then
  xattr -cr "$APP" 2>/dev/null || true
fi

touch "$APP"

echo "==> Bundle ready (HTML only). Double-click:"
echo "    $APP"
