#!/bin/bash
# bash mjesta.sh <nastavak> "<kuce>" <folder u renderi> opcije... : snima kuće jednu po jednu i razvija ih. Kad nema dovoljno memorije, čeka i ponavlja.
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; export CYCLES_CONCURRENT_STATES_FACTOR=0.08
X="$1"; K="$2"; D="$3"; shift 3
for k in $K; do
  f=../renderi/sirovo/p_$k$X.exr; t0=$(date +%s)
  for i in $(seq 40); do
    python memorija.py 1500
    "$B" -b --factory-startup -P mjesta.py -- $k suf=$X "$@" 2>&1 | grep -E "^RENDER|^MEM|^TRAVA|PREKID|Error|Traceback|line " | grep -v HIP
    [ -f $f ] && [ $(stat -c %Y $f) -ge $t0 ] && break
  done
  read e w n < <(python -c "
import re;s=open('mjesta.py',encoding='utf-8').read();m=re.search(r'^RAZ = (dict\(.*\))$',s,re.M);print(*eval(m[1])['$k'])")
  python memorija.py 1000; bash razvij_grupu.sh "p_$k$X" $D eks=$e wb=$w nij=$n
done
echo KRAJ $(date +%H:%M)
