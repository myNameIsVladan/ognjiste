# Ognjište, demo sajt za montažne kuće

Demo koji se pokazuje klijentu. Puna verzija se radi tek po dogovoru sa klijentom, po `specs/001-sajt/plan.md`. Ime, kuće i cijene su izmišljeni.

- **Demo:** `specs/001-sajt/dizajn/prototip/ekrani/`
- **Šta demo ima, a šta ne:** `specs/001-sajt/dizajn/dizajn.md`, odjeljak 8

## Pregled na računaru
U folderu `specs/001-sajt/dizajn/prototip`:
```
node posluzi.mjs
```
Zatim otvori `http://127.0.0.1:4630/ekrani/`.

## Objava
Samo uz odobrenje. `objava/napravi.py` pravi paket, `objava/pregled.py` ga otvara lokalno, `objava/objavi.sh` ga prenosi na server. DNS i javni Caddy: `objava/caddy-blok.txt`.

## Čega nema u repozitorijumu
Sirovi renderi (`prototip/renderi/`, oko 8 GB) i modeli sa Poly Haven (`izvor/polyhaven/`, oko 6 GB). Modeli se ponovo preuzimaju skriptom `prototip/blender/preuzmi.mjs`, a renderi postoje samo na računaru na kom su pravljeni.
