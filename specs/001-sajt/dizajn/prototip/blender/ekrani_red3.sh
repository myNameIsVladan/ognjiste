#!/bin/bash
cd "$(dirname "$0")"; export CYCLES_CONCURRENT_STATES_FACTOR=0.25 PYTHONIOENCODING=utf-8; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
while ! grep -q GOTOVO ../renderi/ekrani_red2.txt; do sleep 5; done
b() { for i in 1 2 3; do python memorija.py 2800; "$B" -b --factory-startup -P "$@" 2>&1 | grep --line-buffered -E "^RENDER|^ZAMJENA|PREKID|Error|Traceback" | grep --line-buffered -v HIP; [ ${PIPESTATUS[0]} -ne 3 ] && return; done; }
b primjer.py -- 0,32,64,90,122,180,270,320 w=600 h=400
b izgled.py -- prazno w=1920 h=1080
b izgled.py -- temelj w=1920 h=1080
echo GOTOVO
