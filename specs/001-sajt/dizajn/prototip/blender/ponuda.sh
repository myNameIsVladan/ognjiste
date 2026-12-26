#!/bin/bash
# Red renderovanja za dva pravca dizajna. Gotovo se preskače, pa može da se prekine i nastavi. Dnevnik: renderi/ponuda.log
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
export CYCLES_CONCURRENT_STATES_FACTOR=0.25
G="^RENDER|PREKID|Error|Traceback|File "
A="zora rosa jutro prisoje podne hlad zavjetrina predah suton sumrak mjesecina ponoc"
R=../renderi

snimi() { python memorija.py 2800; "$B" -b --factory-startup -P "$@" 2>&1 | grep --line-buffered -E "$G" | grep --line-buffered -v HIP; }
pojedinacno() { # skripta predmetak nastavak opcije...
  local s=$1 p=$2 n=$3; shift 3
  for k in $A; do [ -f "$R/sirovo/$p$k$n.exr" ] || snimi $s -- $k suf=$n "$@"; done; }
maske() { local n=$1; shift; for k in $A; do [ -f "$R/m_$k$n.png" ] || snimi livada.py -- $k suf=$n maska=1 "$@"; done; }
niz() { # vrsta nastavak opcije...
  local v=$1 n=$2; shift 2
  for a in 48 24 0; do snimi sklapanje.py -- $v $a $((a + 24)) suf=$n "$@"; done; }
sat() { echo "FAZA $1 $(date +%H:%M)"; }

sat pocetak
pojedinacno studio.py s_ "" w=1600 h=1000 uz=72;  bash razvij_grupu.sh 's_*[a-z][a-z]' ponuda eks=0.5; sat studio
pojedinacno livada.py l_ "" w=1920 h=1080 uz=64;  bash razvij_ponudu.sh ""; sat livada
maske "" w=1920 h=1080; sat maske
[ -f $R/sirovo/o_suton.exr ] || snimi osnova.py -- suton w=1600 h=1000 uz=72;  bash razvij_grupu.sh o_suton ponuda eks=0.5; sat osnova
for k in dnevna vatra trpeza terasa; do [ -f $R/sirovo/e_$k.exr ] || snimi enterijer.py -- $k w=1600 h=1000 uz=128; done; bash razvij_grupu.sh 'e_*[a-z][a-z]' ponuda eks=1.1; sat enterijer
[ -f $R/z_ponoc.png ] || snimi siluete.py -- ${A// /,} w=800 h=500
[ -f $R/sirovo/o_suton_a.exr ] || snimi osnova.py -- suton w=1600 h=1000 uz=72 papir=podne suf=_a;  bash razvij_grupu.sh o_suton_a ponuda eks=0.5; sat obrisi
niz studio "" w=1600 h=1000 uz=40;  bash razvij_grupu.sh 'c_studio_*' sklapanje eks=0.5; sat sklapanje_studio
niz livada "" w=1600 h=900 uz=40;   bash razvij_grupu.sh 'c_livada_*' sklapanje eks=0.35 wb=7000; sat sklapanje_livada
pojedinacno livada.py l_ _m w=900 h=1800 uz=48 mm=68 cz=5.5;  bash razvij_ponudu.sh _m; maske _m w=900 h=1800 mm=68 cz=5.5; sat telefon
niz livada _m w=600 h=1200 uz=32 mm=68 cz=5.5;  bash razvij_grupu.sh 'c_livada_m_*' sklapanje eks=0.35 wb=7000; sat KRAJ
