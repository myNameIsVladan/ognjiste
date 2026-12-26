#!/bin/bash
# Kad se renderi završe, razvija sve sirove snimke za ekrane i pravi web slike.
cd "$(dirname "$0")"; export PYTHONIOENCODING=utf-8
while ! grep -q GOTOVO ../renderi/ekrani_red3.txt; do sleep 5; done
python memorija.py 2000
bash razvij_grupu.sh 'z_zid_*' zid eks=0.5
bash razvij_grupu.sh 'i_[fks]*' ponuda eks=.35 wb=7000 nij=10
bash razvij_grupu.sh 'i_prazno' ponuda eks=.35 wb=7000 nij=10
bash razvij_grupu.sh 'i_temelj' ponuda eks=.35 wb=7000 nij=10
bash razvij_grupu.sh 'i_plac_*' ponuda eks=.35 wb=7000 nij=10
bash razvij_grupu.sh 'i_pod_*' ponuda eks=1.1
python ../pripremi_ekrane.py
echo GOTOVO
