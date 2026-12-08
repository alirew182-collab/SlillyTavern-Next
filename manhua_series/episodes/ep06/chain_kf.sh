#!/bin/bash
cd /home/user/SlillyTavern-Next/manhua_series

FAST=1 python3 tools/produce.py kf 6 2>&1 | grep --line-buffered -E "png|Error|Traceback"
echo KF_DONE
