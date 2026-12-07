#!/bin/bash
# usage: EP=2 bash build/final.sh   → output[/epN]/The_Lamp_Keeper_Returns_EpN.mp4 (2-pass, ~1900k, < 400 MiB)
EP=${EP:-1}
cd /home/user/SlillyTavern-Next/lampkeeper/build
if [ "$EP" = 1 ]; then O=../output; else O=../output/ep$EP; fi
IN=$O/episode${EP}_master.mp4
ffmpeg -y -v error -i $IN -c:v libx264 -preset medium -tune animation -b:v 1900k -pass 1 -passlogfile x264final -an -f mp4 /dev/null || { echo FINAL_FAIL; exit 1; }
ffmpeg -y -v error -i $IN -c:v libx264 -preset medium -tune animation -b:v 1900k -maxrate 4000k -bufsize 8000k -pass 2 -passlogfile x264final -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $O/The_Lamp_Keeper_Returns_Ep$EP.mp4 || { echo FINAL_FAIL; exit 1; }
echo FINAL_DONE
