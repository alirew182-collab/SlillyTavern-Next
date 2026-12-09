#!/usr/bin/env bash
# Render a composition fast (CPU) and add film grain in a cheap ffmpeg pass.
#   tools/render.sh <CompositionId> <out.mp4> [extra remotion args]
set -euo pipefail
cd "$(dirname "$0")/.."
comp="$1"; out="$2"; shift 2
raw="out/.raw_${comp}.mp4"
npx remotion render "$comp" "$raw" --log=error "$@"
ffmpeg -y -loglevel error -i "$raw" -vf "noise=alls=7:allf=t" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart "$out"
rm -f "$raw"
echo "done $out"
