#!/usr/bin/env bash
# setup.sh — One-click setup for music-factory on Apple Silicon Mac
set -euo pipefail

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

info()  { echo -e "${GREEN}[✓]${NC} $*"; }
warn()  { echo -e "${YELLOW}[!]${NC} $*"; }
error() { echo -e "${RED}[✗]${NC} $*"; exit 1; }

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
ACESTEP_DIR="$REPO_DIR/ACE-Step-1.5"

echo ""
echo "╔══════════════════════════════════════╗"
echo "║     music-factory  Setup Script      ║"
echo "╚══════════════════════════════════════╝"
echo ""

# ── 1. Check macOS + Apple Silicon ──────────────────────────────────────────
if [[ "$(uname)" != "Darwin" ]]; then
    error "This project requires macOS. Detected: $(uname)"
fi

ARCH="$(uname -m)"
if [[ "$ARCH" != "arm64" ]]; then
    error "Apple Silicon (arm64) required. Detected: $ARCH"
fi
info "macOS + Apple Silicon detected"

# ── 2. Install uv (if needed) ──────────────────────────────────────────────
if ! command -v uv &>/dev/null; then
    warn "uv not found — installing..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
    info "uv installed"
else
    info "uv already installed ($(uv --version))"
fi

# ── 3. Clone ACE-Step-1.5 ─────────────────────────────────────────────────
if [[ -d "$ACESTEP_DIR/.git" ]]; then
    info "ACE-Step-1.5 already cloned"
else
    warn "Cloning ACE-Step-1.5 (this may take a while)..."
    git clone https://github.com/ace-step/ACE-Step-1.5.git "$ACESTEP_DIR"
    info "ACE-Step-1.5 cloned"
fi

# ── 4. Install Python dependencies via uv ──────────────────────────────────
info "Installing Python dependencies (uv sync)..."
cd "$ACESTEP_DIR"
uv sync
cd "$REPO_DIR"
info "Dependencies installed (.venv created in ACE-Step-1.5/)"

# ── 5. Download model checkpoints ──────────────────────────────────────────
if [[ -d "$ACESTEP_DIR/checkpoints/acestep-v15-turbo" ]]; then
    info "Model checkpoints already downloaded"
else
    warn "Downloading model checkpoints (~9.4 GB, be patient)..."
    "$ACESTEP_DIR/.venv/bin/acestep-download"
    info "Checkpoints downloaded"
fi

# ── 6. Generate tracks_1000.json (if not present) ──────────────────────────
if [[ -f "$REPO_DIR/tracks_1000.json" ]]; then
    info "tracks_1000.json already exists"
else
    warn "Generating tracks_1000.json..."
    "$ACESTEP_DIR/.venv/bin/python" "$REPO_DIR/build_tracks.py"
    info "tracks_1000.json generated"
fi

# ── 7. Create runtime directories ──────────────────────────────────────────
mkdir -p "$REPO_DIR/output" "$REPO_DIR/logs" "$REPO_DIR/ace_temp"
info "Runtime directories ready (output/ logs/ ace_temp/)"

# ── Done ───────────────────────────────────────────────────────────────────
echo ""
echo "╔══════════════════════════════════════╗"
echo "║          Setup Complete!             ║"
echo "╚══════════════════════════════════════╝"
echo ""
echo "Usage:"
echo "  # Dry-run (preview without generating)"
echo "  ACE-Step-1.5/.venv/bin/python generate_ace.py --dry-run"
echo ""
echo "  # Generate a few test tracks"
echo "  ACE-Step-1.5/.venv/bin/python generate_ace.py --range 0-4"
echo ""
echo "  # Generate all 1000 tracks"
echo "  ACE-Step-1.5/.venv/bin/python generate_ace.py"
echo ""
echo "  # Resume from track 500"
echo "  ACE-Step-1.5/.venv/bin/python generate_ace.py --start 500"
echo ""
echo "  # Background generation"
echo "  nohup ACE-Step-1.5/.venv/bin/python generate_ace.py > logs/generate.log 2>&1 &"
echo ""
