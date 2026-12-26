#!/bin/bash
# cekaj.sh "FAZA P" : čeka oznaku u red.log, ali se javi i ako 30 minuta nema nijedne nove datoteke
R="$(cd "$(dirname "$0")/../renderi" && pwd)"
while ! grep -q "$1" $R/red.log; do
  sleep 30; n=$(find $R/sirovo $R/krug $R -maxdepth 1 -newermt "-30 minutes" -type f \( -name "*.exr" -o -name "*.png" \) | head -1)
  [ -z "$n" ] && { echo "STOJI 30 min"; break; }
done
date; tail -15 $R/red.log
