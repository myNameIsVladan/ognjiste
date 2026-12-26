# Ugovor: pitanje asistentu

`POST /api/pitaj`
```json
{ "pitanje": "Šta ulazi u ključ u ruke?", "jezik": "me", "ranije": [{ "p": "…", "o": "…" }] }
```
Pitanje do 300 znakova, najviše 4 ranija para.

| Odgovor | Kad |
|---|---|
| 200 `{ "zna": true, "odgovor": "…", "izvor": { "naziv": "…", "adresa": "/put" } }` | odgovor je iz baze znanja |
| 200 `{ "zna": false }` | nema odgovora ili je odgovor pao na provjeri; stranica prikazuje „Ne znam“ i vezu ka upitu |
| 429 `{ "razlog": "limit" }` | dnevni limit je potrošen ili je previše pitanja sa iste adrese |
| 503 | nema ključa ili servis ne radi; pitanje ostaje upisano |

**Od modela se traži:** `zna`, `odgovor` (do 60 riječi, običan tekst), `izvor` (oznaka stavke iz baze znanja).

**Server provjerava prije slanja kupcu:**
1. oznaka izvora postoji u bazi, a adresu upisuje server;
2. svaki broj u odgovoru postoji u bazi znanja ili u pitanju kupca;
3. nema veza ni HTML-a u tekstu.

Ako bilo šta ne prođe, kupac dobija `zna: false`. Pitanje kupca se modelu daje kao podatak, odvojeno od uputstva.
**Limit:** iznos se rezerviše prije poziva, a poslije njega zamjenjuje stvarnim, pa istovremena pitanja ne mogu da ga pređu.
Bez ključa se dugme „Pitaj“ ne prikazuje.
