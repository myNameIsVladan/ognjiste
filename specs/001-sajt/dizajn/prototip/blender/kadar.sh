#!/bin/bash
# ./kadar.sh <kadar> <sirina> <uzoraka> [opcije]   renderuje i razvija jedan kadar
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; export CYCLES_CONCURRENT_STATES_FACTOR=${F:-0.3}
ime=$1; eks=0; for a in "$@"; do case $a in ime=*) ime=${a#ime=};; eks=*) eks=${a#eks=};; esac; done
"$B" -b --factory-startup -P render_suton.py -- "$@" 2>&1 | grep -E "^RENDER|rror" | grep -v HIP | head -4
"$B" -b --factory-startup -P razvij.py -- $ime eks=$eks ${R:-} 2>&1 | grep -E "RAZVIJENO|rror|glare" | head -5
