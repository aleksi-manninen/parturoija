#!/usr/bin/env bash
# Build standalone macOS app for Anonymisointi.
#
# Usage:
#   bash scripts/build_mac.sh
#
# Produces:
#   dist/Anonymisointi.app  — standalone macOS app
#   dist/Anonymisointi-<arch>.dmg — distributable DMG

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
BUILD_VENV="$PROJECT_DIR/.build_venv"
ARCH="$(uname -m)"  # arm64 or x86_64

echo "=== Anonymisointi macOS Build ==="
echo "Architecture: $ARCH"
echo "Project: $PROJECT_DIR"
echo ""

# Step 1: Create clean build venv
echo "--- Step 1: Creating build venv ---"
if [ -d "$BUILD_VENV" ]; then
    echo "Removing existing build venv..."
    rm -rf "$BUILD_VENV"
fi

# Find Python 3.10+ (prefer 3.12)
PYTHON=""
for candidate in python3.12 python3.11 python3.10 python3; do
    if command -v "$candidate" &>/dev/null; then
        ver=$("$candidate" -c "import sys; print(sys.version_info[:2])")
        major=$("$candidate" -c "import sys; print(sys.version_info[1])")
        if [ "$major" -ge 10 ]; then
            PYTHON="$candidate"
            break
        fi
    fi
done
if [ -z "$PYTHON" ]; then
    echo "Error: Python 3.10+ not found. Install with: brew install python@3.12"
    exit 1
fi
echo "Using: $($PYTHON --version)"

$PYTHON -m venv "$BUILD_VENV"
# shellcheck disable=SC1091
source "$BUILD_VENV/bin/activate"
pip install --upgrade pip -q

# Step 2: Install package + PyInstaller
echo "--- Step 2: Installing Python dependencies ---"
pip install -e "$PROJECT_DIR[api]" -q
pip install pyinstaller -q

# Step 3: Download spaCy models
echo "--- Step 3: Downloading spaCy models ---"
python -m spacy download fi_core_news_sm -q
python -m spacy download en_core_web_sm -q

# Step 4: Build React frontend
echo "--- Step 4: Building React frontend ---"
if ! command -v npm &>/dev/null; then
    echo "Error: npm not found. Install Node.js: brew install node"
    exit 1
fi
cd "$PROJECT_DIR/web"
npm install --silent 2>/dev/null
npm run build
cd "$PROJECT_DIR"

# Step 5: Run PyInstaller
echo "--- Step 5: Building with PyInstaller ---"
cd "$PROJECT_DIR/pyinstaller"
pyinstaller anonymisointi.spec \
    --distpath "$PROJECT_DIR/dist" \
    --workpath "$PROJECT_DIR/build/pyinstaller" \
    --noconfirm \
    --clean

echo ""
echo "--- Step 6: Code signing ---"
codesign --force --deep --sign - "$PROJECT_DIR/dist/Anonymisointi.app" 2>/dev/null || \
    echo "Warning: codesign failed (non-fatal on non-Apple-signed builds)"

# Step 7: Create DMG
echo "--- Step 7: Creating DMG ---"
DMG_NAME="Anonymisointi-${ARCH}.dmg"
rm -f "$PROJECT_DIR/dist/$DMG_NAME"
hdiutil create \
    -volname "Anonymisointi" \
    -srcfolder "$PROJECT_DIR/dist/Anonymisointi.app" \
    -ov \
    -format UDZO \
    "$PROJECT_DIR/dist/$DMG_NAME"

# Cleanup build venv
echo "--- Cleanup ---"
deactivate 2>/dev/null || true
rm -rf "$BUILD_VENV"

echo ""
echo "=== Build complete ==="
echo "App:  $PROJECT_DIR/dist/Anonymisointi.app"
echo "DMG:  $PROJECT_DIR/dist/$DMG_NAME"
echo ""
echo "To test: open $PROJECT_DIR/dist/Anonymisointi.app"
