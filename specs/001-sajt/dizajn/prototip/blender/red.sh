#!/bin/bash
# Red renderovanja za probu. Radi u malim dijelovima, čeka da bude dovoljno memorije, provjerava svaki kadar i ponavlja loše.
# Može se prekinuti i ponovo pokrenuti u svakom trenutku.
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; export CYCLES_CONCURRENT_STATES_FACTOR=0.25; G="^RENDER|PONOVO|PREKID|JOS IMA|Error|error|PRESKOCENO"
MB=${MB:-2800}; pisi() { grep --line-buffered -E "$G" | grep --line-buffered -v HIP; }
krug() { # doba n od do [mob] : dok ne budu gotovi svi kadrovi iz tog opsega
  for k in $(seq 1 40); do
    python memorija.py $MB || return 1
    o=$("$B" -b --factory-startup -P kruzenje.py -- $1 $2 $3 $4 $5 uz=48 2>&1 | pisi); echo "$o"
    python memorija.py 1500; l=$(ls ../renderi/sirovo | grep "^k_" | sed 's/.exr//')
    for d in dan vece; do s=$(echo "$l" | grep "^k_${d}_"); [ -n "$s" ] && "$B" -b --factory-startup -P razvij.py -- $s eks=$([ $d = dan ] && echo 0.35 || echo 1.5) u=krug obrisi=1 2>&1 | grep --line-buffered -E "Error|error|PRESKOCENO"; done
    python provjeri.py skloni
    echo "$o" | grep -q "^RENDER\|JOS IMA\|PREKID\|Error" || break
  done; }
velik() { [ -f "$1" ] && [ $(stat -c %s "$1") -gt ${2:-30000000} ]; }
pano() { # doba tacka : render, razvijanje, dubina, provjera
  local n=p4_$1_$2 e=../renderi/sirovo/p4_$1_$2.exr
  for k in 1 2 3 4 5 6; do
    velik ../renderi/$n.png 4000000 && [ -f ../renderi/$n.npy ] && return 0
    if ! velik $e; then python memorija.py 3000 || return 1; "$B" -b --factory-startup -P pano.py -- $1 $2 4096 96 2>&1 | pisi; fi
    velik $e || continue; python memorija.py 2500
    "$B" -b --factory-startup -P razvij.py -- $n $([ $1 = dan ] && echo eks=0.85 wb=5500 || echo eks=1.1 wb=5200) nij=4 2>&1 | grep -E "Error|error|PRESKOCENO"
    "$B" -b --factory-startup -P dubina.py -- $e ../renderi/$n.npy 2>&1 | grep -E "Error|error"; python provjeri.py skloni
  done; }
krug dan 72 0 18; krug vece 72 0 18; echo "FAZA 1 $(date +%H:%M)"
for t in terasa ognjiste trpeza; do pano dan $t; pano vece $t; done; echo "FAZA P $(date +%H:%M)"
krug dan 72 18 36; krug vece 72 18 36; echo "FAZA 2 $(date +%H:%M)"
krug dan 36 0 18 mob; krug vece 36 0 18 mob; echo "FAZA 3a $(date +%H:%M)"
krug dan 36 18 36 mob; krug vece 36 18 36 mob; echo "FAZA 3 $(date +%H:%M)"
# panorame napravljene prije ispravke modela (kauč, peć, uglovi plafona) sklanjaju se i prave ponovo
for t in ognjiste trpeza; do for d in dan vece; do n=p4_${d}_$t; if [ ../renderi/$n.png -ot ../renderi/staro/suton_prije_spojeva.py ]; then
  mkdir -p ../renderi/staro/pano; mv ../renderi/sirovo/$n.exr ../renderi/$n.png ../renderi/$n.npy ../renderi/staro/pano/; fi; pano $d $t; done; done; echo "FAZA E $(date +%H:%M)"
krug dan 72 36 72; krug vece 72 36 72; echo "FAZA 4 $(date +%H:%M)"
