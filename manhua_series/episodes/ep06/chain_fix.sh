#!/bin/bash
cd /home/user/SlillyTavern-Next/manhua_series
until grep -qE "VID_DONE" episodes/ep06/vid.log; do sleep 20; done
rm -f episodes/ep06/keyframes/s17.png episodes/ep06/keyframes/s23.png
mkdir -p episodes/ep06/rejected; mv episodes/ep06/shots/s17.mp4 episodes/ep06/shots/s23.mp4 episodes/ep06/rejected/ 2>/dev/null
FAST=1 python3 tools/produce.py kf 6 s17 s23 2>&1 | grep -E "png|Error|Traceback"
echo KFX_DONE
python3 tools/produce.py vid 6 s17 s23 2>&1 | grep -E "SHOT|Error|Traceback"
echo VIDX_DONE
python3 tools/edit.py 6 2>&1 | grep -E "total|EDIT_DONE|Error|Traceback"
echo FIX_DONE
