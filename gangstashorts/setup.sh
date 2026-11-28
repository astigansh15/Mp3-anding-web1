#!/bin/bash
# Restore the gangstashorts workspace in a fresh session.
# usage: bash setup.sh   (run from this folder)
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
W=/home/user/gangstashorts
mkdir -p "$W" ~/.fonts
cp -r "$HERE"/engine "$W"/
cp "$HERE"/MASTER_RULES.md "$HERE"/RULES_ADDENDUM.md "$HERE"/history.json "$HERE"/videos.json "$HERE"/page_gen.py "$HERE"/build_final.sh "$W"/
for d in "$HERE"/projects/*; do mkdir -p "$W/$(basename "$d")"; cp "$d"/* "$W/$(basename "$d")"/; done
cp "$HERE"/fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null 2>&1 || true
pip install -q pycairo numpy pillow 2>/dev/null || pip install -q --break-system-packages pycairo numpy pillow
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "gangstashorts workspace restored in $W. Read MASTER_RULES.md first."
echo "Finished videos live on the download hub: https://claude.ai/artifact/CRSqAkckGZAJQ3z2tf2j2d"
# hub page (style template for page_gen.py) + the small text files (copy, sources, songs, notes)
mkdir -p "$W"/tupac-death/site/files "$W"/site/files
cp "$HERE"/hub/site/index.html "$W"/tupac-death/site/index.html
cp "$HERE"/hub/site/files/*.txt "$W"/site/files/ && cp "$HERE"/hub/site/files/*.txt "$W"/tupac-death/site/files/
echo "Videos/images are not in git: re-download them from the hub (Artifact read with path) before republishing the page."
