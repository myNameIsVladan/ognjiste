#!/bin/bash
# bash razvij_ponudu.sh <nastavak> : razvija l_<kuca><nastavak> svaku u svom svjetlu (RAZVOJ iz livada.py)
cd "$(dirname "$0")"
r() { bash razvij_grupu.sh "l_$1$X" ponuda eks=$2 wb=$3 nij=$4; }
X="$1"
r zora 1.6 7400 14
r rosa .7 6000 10
r jutro .45 6300 10
r prisoje .3 6300 8
r podne .15 6100 8
r hlad .2 6200 8
r zavjetrina .3 6500 10
r predah .4 7000 10
r suton .35 7000 10
r sumrak 1.6 6500 10
r mjesecina 1.7 6100 8
r ponoc 1.7 6000 8
