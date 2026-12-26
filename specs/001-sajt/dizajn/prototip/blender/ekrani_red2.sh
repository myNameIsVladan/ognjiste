#!/bin/bash
# Boje za konfigurator u veličini početne slike (1920 x 1080), pa pod. Jedan po jedan.
cd "$(dirname "$0")"; export CYCLES_CONCURRENT_STATES_FACTOR=0.25 PYTHONIOENCODING=utf-8; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
b() { for i in 1 2 3; do python memorija.py 2800; "$B" -b --factory-startup -P "$@" 2>&1 | grep --line-buffered -E "^RENDER|^ZAMJENA|PREKID|Error|Traceback" | grep --line-buffered -v HIP; [ ${PIPESTATUS[0]} -ne 3 ] && return; done; }
for s in maska fasada_siva fasada_ugalj fasada_krec krov_rdja krov_siva stolarija_bijela stolarija_hrast; do b izgled.py -- $s w=1920 h=1080; done
for p in orah siv; do b pod.py -- $p; done
echo GOTOVO
