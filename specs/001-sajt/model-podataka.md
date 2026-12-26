# Model podataka: 001-sajt

Nema baze. Podaci žive na četiri mjesta: u fajlovima firme, na uređaju kupca, kratko u redu na serveru i u Vladanovom mejlu.

## Firma (`src/firme/<firma>/firma.ts`)
| Polje | Pravilo |
|---|---|
| ime, znak | obavezno; ime se nigdje drugdje ne piše |
| boje | zamjenjuju samo tokene `--vatra` i `--vatra-t`; kontrast se provjerava testom |
| kontakt: mejl, telefon, WhatsApp, Viber | bar jedan |
| rokovi: po koraku puta do useljenja, montaža, ukupno | jedini izvor za stranicu i za asistenta |
| primjer (da/ne) | „da“ prikazuje oznaku da su cijene i rokovi primjer |

## Kuća (`kuce.ts`)
| Polje | Pravilo |
|---|---|
| id, slug | jedinstveni; slug je u adresi i ne mijenja se |
| ime, opis (me, en) | obavezno na oba jezika |
| tip | Prizemna, Na sprat, A-frame, Vikendica |
| m2, spavaće, dužina, širina | pozitivni brojevi |
| sobe: naziv, površina | zbir soba je jednak `m2` uz odstupanje do 1 m² |
| siva, kljuc | cijena u eurima; `siva` < `kljuc` |
| puniPrikaz | „da“ samo kad je Vladan odobrio kuću; do tada važi obična stranica |
| okruženja | spisak odobrenih okruženja; prvo je početno |

## Opcije (`opcije.ts`)
Fasada, krov, prozori, pod: oznaka, ime, doplata, da li ulazi u sivu fazu. Dodaci: oznaka, ime, doplata, da li se vidi na kući.

## Izbor kupca (uređaj kupca)
kuća, faza, fasada, krov, prozori, pod, dodaci, okruženje. Čuva se u `localStorage`, sa brojem verzije; nepoznata ili stara vrijednost se vraća na početnu.
- **Okvirni raspon** = zbir cijene faze i važećih doplata, od 97% do 107%, zaokruženo na 500 €. Uvijek se računa, nikad se ne čuva.
- Fotografija placa se ne upisuje u `localStorage`; živi dok je stranica otvorena.

## Upit
| Polje | Pravilo |
|---|---|
| broj | pravi ga pregledač, sprečava duplikat |
| izbor i raspon | server raspon računa ponovo i ne vjeruje pregledaču |
| plac | Imam plac, Tražim plac, Još ne znam |
| mjesto | obavezno samo uz „Imam plac“, do 80 znakova |
| rok, budžet | iz ponuđenih, neobavezno |
| ime | obavezno, do 80 znakova |
| kontakt | mejl ili broj sa bar 8 cifara |
| način | Poziv, WhatsApp, Viber, Mejl |
| poruka | do 1000 znakova |
| slika placa | samo uz izričit izbor; JPEG do 3 MB, smanjen na uređaju, bez podatka o lokaciji |
| jezik, vrijeme | upisuje server |

**Tok:** primljen (red na disku) → dostavljen (obrisan sa servera) ili čeka (ponavlja se na 5 minuta). Poslije 24 sata bez uspjeha ostaje u redu, a `api/zdravlje` javlja grešku. U mejlu se briše poslije 90 dana.

## Baza znanja (`znanje.ts`)
Stavka: oznaka, pitanje i odgovor na oba jezika, adresa stranice. Cijene, površine i rokove ne piše ručno, nego ih uzima iz `kuce.ts` i `firma.ts`, pa se ne mogu razići.

## Brojač asistenta (server)
Datum i potrošen iznos. Pitanja se ne čuvaju.

## Ko šta smije
| | Posjetilac | Vladan |
|---|---|---|
| čita ponudu i podatke firme | da | da |
| mijenja fajlove firme | ne | da |
| čita upite | ne | da, u mejlu |
