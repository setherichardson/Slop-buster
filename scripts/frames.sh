#!/usr/bin/env bash
# Turn a recording into one contact sheet of evenly spaced stills, so you can see the motion.
#
#   scripts/frames.sh path/to/video.mp4 [count=8] [out.jpg]
#
# Needs ffmpeg + ffprobe. Look at the sheet left to right as time.
set -euo pipefail

VIDEO="$1"
COUNT="${2:-8}"
OUT="${3:-$(dirname "$VIDEO")/contact-sheet.jpg}"

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
FPS=$(python3 -c "print($COUNT / max(float('$DUR'), 0.1))")

ffmpeg -loglevel error -y -i "$VIDEO" \
  -vf "fps=$FPS,scale=300:-2,tile=${COUNT}x1:padding=8:color=0x808080" \
  -frames:v 1 "$OUT"
echo "$OUT  (${COUNT} frames over ${DUR}s)"
