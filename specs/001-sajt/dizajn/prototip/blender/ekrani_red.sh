#!/bin/bash
# Redom: zid po slojevima, pa boje za konfigurator, maska i isječak kuće. Nikad dva Blendera odjednom; prekinuto zbog memorije ide ponovo.
cd "$(dirname "$0")"; export CYCLES_CONCURRENT_STATES_FACTOR=0.25 PYTHONIOENCODING=utf-8; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
b() { for i in 1 2 3; do python memorija.py 2800; "$B" -b --factory-startup -P "$@" 2>&1 | grep -E "^RENDER|^ZAMJENA|PREKID|Error|Traceback" | grep -v HIP; [ ${PIPESTATUS[0]} -ne 3 ] && return; done; }
b zid.py -- 0 24 w=1400 h=1000 uz=48 opet=1
for s in isjecak maska fasada_siva fasada_ugalj fasada_krec krov_rdja krov_siva stolarija_bijela stolarija_hrast; do b izgled.py -- $s; done
echo GOTOVO
