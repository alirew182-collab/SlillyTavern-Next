#!/usr/bin/env bash
# Join the rendered chunks of Episode-13 into the delivery file:
#   out/The_Lamp_Keeper_Returns_Ep13_1080p60.mp4  (2-pass x264 sized to fit < 400 MiB; chunks are the master)
set -euo pipefail
cd "$(dirname "$0")/.."
list=out/.concat13.txt
: > "$list"
n=0
for f in $(ls out/chunks/Episode-13/c*.mp4 | grep -v part | sort); do echo "file '$PWD/$f'" >> "$list"; n=$((n+1)); done
need=$(python3 -c "import json,math;print(math.ceil(json.load(open('src/gen/ep13.json'))['frames']/3000))")
[ "$n" = "$need" ] || { echo "only $n of $need chunks rendered"; exit 1; }
dur=$(python3 -c "import json;print(json.load(open('src/gen/ep13.json'))['frames']/60)")
vk=$(python3 -c "d=float('$dur'); print(int(395*8*1048.576/d - 128 - 20))")
echo "duration ${dur}s -> video ${vk} kbps"
src=(-f concat -safe 0 -i "$list")
ffmpeg -y -loglevel error "${src[@]}" -c:v libx264 -preset medium -b:v ${vk}k -pass 1 -passlogfile out/.x264p13 -an -f null /dev/null
echo "pass 1 done"
ffmpeg -y -loglevel error "${src[@]}" -i public/ep13/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v ${vk}k -maxrate $((vk * 3))k -bufsize $((vk * 6))k -pass 2 -passlogfile out/.x264p13 \
  -pix_fmt yuv420p -af "alimiter=limit=0.6:attack=1:release=50:level=false" -c:a aac -b:a 138k -shortest -movflags +faststart out/The_Lamp_Keeper_Returns_Ep13_1080p60.mp4
rm -f out/.x264p13* "$list"
ls -la out/The_Lamp_Keeper_Returns_Ep13_*.mp4
