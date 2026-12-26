#!/bin/bash
# Gusti kadrovi za telefon (svakih 5 stepeni): dubina, pa dan i veče. Može se prekinuti i ponovo pokrenuti.
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; export CYCLES_CONCURRENT_STATES_FACTOR=0.25; G="^RENDER|^MEM kraj|PONOVO|PREKID|JOS IMA|Error|error|PRESKOCENO"
MB=${MB:-2500}; pisi() { grep --line-buffered -E "$G" | grep --line-buffered -v HIP; }
python memorija.py $MB; "$B" -b --factory-startup -P dubine.py -- mob 2>&1 | grep -cE "^DUBINA"; echo "TEL dubina $(date +%H:%M)"
for d in dan vece; do for k in $(seq 1 30); do
  python memorija.py $MB || exit 1
  o=$("$B" -b --factory-startup -P kruzenje.py -- $d 72 36 72 mob uz=48 najvise=9 2>&1 | pisi); echo "$o"
  python memorija.py 1500; s=$(ls ../renderi/sirovo | grep "^k_${d}_m_" | sed 's/.exr//')
  [ -n "$s" ] && "$B" -b --factory-startup -P razvij.py -- $s eks=$([ $d = dan ] && echo 0.35 || echo 1.5) u=krug obrisi=1 2>&1 | grep -E "Error|error|PRESKOCENO"
  python provjeri.py skloni
  echo "$o" | grep -q "^RENDER\|JOS IMA\|PREKID\|Error" || break
done; echo "TEL $d $(date +%H:%M)"; done
echo "TEL GOTOVO $(date +%H:%M)"
