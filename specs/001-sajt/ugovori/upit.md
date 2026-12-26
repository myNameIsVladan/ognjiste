# Ugovor: slanje upita

`POST /api/upit`, `multipart/form-data`: polje `podaci` (JSON) i neobavezno polje `slika` (JPEG do 3 MB).

```json
{
  "broj": "uuid",
  "izbor": { "kuca": "panorama-100", "faza": "kljuc", "fasada": "topla", "krov": "crni", "stolarija": "crna", "pod": "hrast", "dodaci": ["pumpa"] },
  "plac": "imam", "mjesto": "Žabljak", "rok": "iduce", "budzet": "50-100",
  "ime": "…", "kontakt": "…", "nacin": "viber", "poruka": "",
  "jezik": "me", "web": "", "otvoreno": 1798243200000
}
```
`web` je skriveno polje i mora da bude prazno. `otvoreno` je vrijeme otvaranja upita.

| Odgovor | Kad | Šta kupac vidi |
|---|---|---|
| 200 `{ "ok": true }` | upit je zapisan u red | potvrdu |
| 200 `{ "ok": true }` | isti `broj` drugi put, ili prepoznat automatski program | potvrdu; drugi mejl se ne šalje |
| 400 `{ "polja": { "kontakt": "nepotpun" } }` | neispravno polje | grešku uz polje |
| 413 | slika je prevelika | poruku da pošalje bez slike |
| 429 | više od 5 upita za 10 minuta sa iste adrese | poruku da sačeka i dugme za WhatsApp |
| 500 | red ne može da se zapiše | grešku; sve upisano ostaje |

Kupac dobija potvrdu tek kad je upit zapisan na disk. Mejl servis se zove poslije toga, sa istim `broj` kao ključem protiv duplikata.
Automatski program je upit sa popunjenim `web` ili poslat manje od 4 sekunde poslije otvaranja. Takav se ne šalje, a u dnevnik ide samo broj, bez ličnih podataka.

**Mejl:** naslov „Upit: Panorama 100, Žabljak“. U tekstu: izbori, raspon koji je izračunao server, plac, rok, budžet, kontakt i način. Slika placa ide kao prilog. Tekst kupca se ubacuje kao običan tekst, nikad kao HTML.
