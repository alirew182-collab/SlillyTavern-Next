#!/usr/bin/env bash
# Resumable chunked render (video only). Chunks land in out/chunks/<comp>/cNNNNN.mp4.
#   tools/render_chunks.sh <CompositionId> <totalFrames> [chunk=3000] [extra remotion args]
set -uo pipefail
cd "$(dirname "$0")/.."
comp="$1"; total="$2"; chunk="${3:-3000}"; shift 3 || shift $#
dir="out/chunks/$comp"; mkdir -p "$dir"
bundle="${BUNDLE:-out/.bundle}"
# PUBLIC_DIR: a slim public folder (hard links) so the bundle does not copy every episode's audio
[ -f "$bundle/index.html" ] || npx remotion bundle src/index.ts --out-dir="$bundle" --log=error ${PUBLIC_DIR:+--public-dir="$PUBLIC_DIR"}
for ((a=0; a<total; a+=chunk)); do
  b=$((a+chunk-1)); [ $b -ge $total ] && b=$((total-1))
  f=$(printf "%s/c%06d.mp4" "$dir" "$a")
  [ -s "$f" ] && continue
  t0=$(date +%s)
  npx remotion render "$bundle" "$comp" "$f.part.mp4" --frames=$a-$b --muted --crf=20 --log=error "$@" && mv "$f.part.mp4" "$f"
  echo "$comp $a-$b $(( $(date +%s)-t0 ))s"
done
echo "ALL DONE $comp"
