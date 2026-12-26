#!/bin/bash
# bash razvij_grupu.sh <uzorak u renderi/sirovo> <folder u renderi> <opcije za razvij.py>
# Razvija sve sirove snimke koji odgovaraju uzorku, a još nemaju gotovu sliku.
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
u="$1"; d="$2"; shift 2
mkdir -p "../renderi/$d"
L=""
for f in ../renderi/sirovo/$u.exr; do
  [ -e "$f" ] || continue
  n=$(basename "$f" .exr)
  if [ ! -f "../renderi/$d/$n.png" ] || [ "$f" -nt "../renderi/$d/$n.png" ]; then L="$L $n"; fi
done
[ -z "$L" ] || "$B" -b --factory-startup -P razvij.py -- $L u=$d "$@" 2>&1 | grep -E "RAZVIJENO|Error|error|PRESKOCENO" | grep -v HIP
