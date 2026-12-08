#!/bin/bash
cd /home/user/SlillyTavern-Next/manhua_series
until grep -q KF_DONE episodes/ep06/kf.log; do sleep 20; done
rm -f episodes/ep06/keyframes/s21.png episodes/ep06/keyframes/s23.png episodes/ep06/keyframes/s27.png
FAST=1 python3 tools/produce.py kf 6 2>&1 | grep -E "png|Error|Traceback"
echo KF2_DONE
python3 - <<'P'
import json
d=json.load(open('episodes/test/prompts.json'));s=json.load(open('episodes/ep06/shotlist.json'))
p={x['id']:x['motion'] for x in s}; p['__chk__']=d['turn_talk']
json.dump(p,open('episodes/ep06/motion_prompts.json','w'),indent=1)
P
python3 tools/ltx_encode.py episodes/ep06/motion_prompts.json episodes/ep06/embeds.pt 2>&1 | grep -E "stream|Error|Traceback"
python3 - <<'P' || exit 1
import torch,sys
E=torch.load('episodes/ep06/embeds.pt');T=torch.load('episodes/test/embeds.pt')
(a,ma),(b,mb)=E['__chk__'],T['turn_talk'];k=int(ma.sum())
c=torch.nn.functional.cosine_similarity(a[0,:k].float(),b[0,:k].float(),dim=1).mean().item()
print('CHECK cos',round(c,4),flush=True); sys.exit(0 if c>0.98 else 1)
P
echo ENC_DONE
python3 tools/produce.py vid 6 2>&1 | grep --line-buffered -E "SHOT|GEN|Error|Traceback|Killed"
echo VID_DONE
