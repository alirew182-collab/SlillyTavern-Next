#!/bin/bash
# keyframe (SDXL) -> T5 encode -> delete T5 -> download LTX -> I2V test. Sequential to stay under 15 GB RAM.
cd /home/user/SlillyTavern-Next/manhua_series
M=/home/user/models/ltx; HF=https://huggingface.co
set -x
python3 tools/ltx_encode.py episodes/test/prompts.json episodes/test/embeds.pt || exit 1
rm -f $M/t5/t5xxl_fp8_e4m3fn.safetensors
echo ENCODE_DONE
curl -sL -o $M/ltxv.part $HF/Lightricks/LTX-Video/resolve/main/ltxv-2b-0.9.8-distilled.safetensors && mv $M/ltxv.part $M/ltxv-2b-0.9.8-distilled.safetensors || exit 1
echo DOWNLOAD_DONE
/usr/bin/time -v python3 tools/ltx_i2v.py episodes/test/embeds.pt turn_talk episodes/test/keyframes/turn_talk.png episodes/test/shots/turn_talk_49.mp4 49 512 768 0 2>&1 | grep -E "GEN|loaded|Maximum resident|Error|Traceback|error" 
echo TEST_DONE
