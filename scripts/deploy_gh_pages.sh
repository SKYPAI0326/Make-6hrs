#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build_web.py
python3 scripts/build_slides.py
python3 scripts/build_pdf.py
git subtree push --prefix web origin gh-pages
echo "Deployed web/ to gh-pages -> https://skypai0326.github.io/Make-6hrs/"
