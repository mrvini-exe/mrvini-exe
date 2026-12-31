#!/usr/bin/env bash
# Rebuilds README.md and every SVG in assets/. Edit the text in readme.py, cards.py, extras.py or hero.py, then run this.
# Needs Python 3 with fonttools (pip install fonttools), curl and npm.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts npm
base=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -f fonts/Unbounded.ttf ] || curl -sfg "$base/unbounded/Unbounded%5Bwght%5D.ttf" -o fonts/Unbounded.ttf
[ -f fonts/Sora.ttf ] || curl -sfg "$base/sora/Sora%5Bwght%5D.ttf" -o fonts/Sora.ttf
[ -f fonts/JetBrainsMono.ttf ] || curl -sfg "$base/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf" -o fonts/JetBrainsMono.ttf
[ -d npm/node_modules/simple-icons ] || npm install --prefix npm --no-audit --no-fund --ignore-scripts simple-icons
python3 glyphs.py
python3 make.py ..
python3 readme.py ../../README.md
