#!/usr/bin/env bash
# Join the rendered chunks of Recap-06 + Episode-06-Body into the final Episode 6:
#   out/The_Lamp_Keeper_Returns_Ep6_master.mp4   (1080p60, chunks stream-copied, light grain-free master)
#   out/The_Lamp_Keeper_Returns_Ep6_1080p60.mp4  (delivery copy, 2-pass x264 sized to fit < 400 MiB)
set -euo pipefail
cd "$(dirname "$0")/.."
list=out/.concat6.txt
: > "$list"
for d in out/chunks/Recap-06 out/chunks/Episode-06-Body; do
  for f in $(ls "$d"/c*.mp4 | grep -v part | sort); do echo "file '$PWD/$f'" >> "$list"; done
done
# audio: recap mix then episode mix, back to back (both 48 kHz stereo)
ffmpeg -y -loglevel error -i public/recap6/mix.wav -i public/ep6/mix.wav \
  -filter_complex "[0:a]atrim=0:$(python3 -c "import json;print(json.load(open('src/gen/recap6.json'))['frames']/60)"),asetpts=N/SR/TB[a0];[1:a]asetpts=N/SR/TB[a1];[a0][a1]concat=n=2:v=0:a=1[a]" \
  -map "[a]" -c:a pcm_s16le out/.ep6_audio.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i "$list" -i out/.ep6_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/The_Lamp_Keeper_Returns_Ep6_master.mp4
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/The_Lamp_Keeper_Returns_Ep6_master.mp4)
# fit 395 MiB: total kbps = 395*8*1024*1.048576 / dur ; minus 128k audio
vk=$(python3 -c "d=float('$dur'); print(int(395*8*1048.576/d - 128 - 20))")
echo "duration ${dur}s → video ${vk} kbps"
ffmpeg -y -loglevel error -i out/The_Lamp_Keeper_Returns_Ep6_master.mp4 -c:v libx264 -preset slow -b:v ${vk}k -pass 1 -passlogfile out/.x264p -an -f null /dev/null
ffmpeg -y -loglevel error -i out/The_Lamp_Keeper_Returns_Ep6_master.mp4 -c:v libx264 -preset slow -b:v ${vk}k -maxrate $((vk * 3))k -bufsize $((vk * 6))k -pass 2 -passlogfile out/.x264p \
  -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out/The_Lamp_Keeper_Returns_Ep6_1080p60.mp4
rm -f out/.x264p* out/.ep6_audio.wav "$list"
ls -la out/The_Lamp_Keeper_Returns_Ep6_*.mp4
