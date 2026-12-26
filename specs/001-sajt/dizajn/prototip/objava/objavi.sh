#!/usr/bin/env bash
# Prenosi demo na server. Pokreće se SAMO uz Vladanovu odluku.
#   SERVER=korisnik@adresa bash objava/objavi.sh
# Javni Caddy i DNS se ne diraju ovdje; vidi caddy-blok.txt.
set -euo pipefail
cd "$(dirname "$0")"
: "${SERVER:?Upiši SERVER=korisnik@adresa}"
CILJ=/opt/ognjiste
python napravi.py
ssh "$SERVER" "mkdir -p $CILJ && rm -rf $CILJ/novo && mkdir $CILJ/novo"
tar -C paket -cf - . | ssh "$SERVER" "tar -C $CILJ/novo -xf -"
scp Caddyfile docker-compose.yml "$SERVER:$CILJ/"
ssh "$SERVER" "set -e; cd $CILJ
  docker run --rm -v $CILJ/Caddyfile:/etc/caddy/Caddyfile:ro caddy:2-alpine caddy validate --config /etc/caddy/Caddyfile
  rm -rf prethodno; [ ! -d sajt ] || mv sajt prethodno; mv novo sajt
  docker compose up -d; sleep 3
  docker exec ognjiste wget -qO- http://127.0.0.1/ | grep -q 'Ognjište' && echo 'Sajt radi u kontejneru.'"
echo "Povratak: ssh $SERVER 'cd $CILJ && mv sajt lose && mv prethodno sajt'"
