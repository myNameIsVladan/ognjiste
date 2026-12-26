# Brief: montazne-kuce

> Status: Odobren | Krug pitanja: 6 | Ažurirano: 2026-12-24
> Odobreno: 2026-12-24 (Vladan: „imas sve dozvole“, uz izmjene ispod)

## Početni opis (Vladanovim riječima)
Premium sajt za prezentaciju i kupovinu montažnih kuća. Awwwards nivo dizajna, vrhunski UX/UI, filmske animacije i maksimalno fotorealistično 3D iskustvo: 3D modeli sa rotacijom i zumom, 3D nacrti i raspored, ulazak u kuću i obilazak, promjena okruženja, katalog, konfigurator, upit za ponudu, AI chat asistent, vrhunske performanse na svim uređajima. Luksuzno, inovativno, minimalistički. Bez generičnog AI dizajna. Codex je dozvoljen za slike i razvoj. Izrada tek poslije odobrenja koncepta i plana.

## Vladanove odluke
| Tema | Odluka |
|---|---|
| Za koga | Demo za više firmi, izmišljen brend |
| 3D modeli | Pravimo ih u Blenderu |
| Kuće sa punim 3D-om | 4: moderna prizemna ~100 (glavna), klasična 80, A-frame ~80, moderna na sprat 160 |
| Ostale kuće | Nekoliko u katalogu, bez punog 3D-a |
| Atmosfera | Svjetlost kroz dan |
| Realizam | Spoj 3D-a u pregledaču i Blender rendera, uz Codex za slike |
| Obilazak | Vođene tačke + pogled okolo |
| Konfigurator | Izgled, oprema i faza gradnje |
| Cijena | Okvirni raspon koji se mijenja uživo |
| Upit | Upit u koracima + PDF kupčeve kuće, i WhatsApp/Viber |
| AI asistent | Samo odgovara (ne upravlja 3D-om) |
| Prvi ekran | Kuća se sklapa |
| Scene | Šuma, planina, more, grad + kupčev plac sa fotografije |
| Slova | Precizan grotesk |
| Jezici | Crnogorski (ijekavica) i engleski |
| Ime | **Ognjište** |
| Ponuda | 12 kuća ukupno: 4 sa punim 3D-om + 8 sa renderima, osnovom i cijenom |
| Prioritet | Realizam ispred funkcija: bolje bez neke funkcije nego da izgleda vještački |
| Enterijer | Različit za svaku kuću |
| Dodaci | Klizač doba dana, presjek i slojevi zida, put do useljenja |
| Redosljed | Prvo jedna kuća do kraja, pa ostale tri |

Poređenje kuća nije izabrano: ne ulazi u prvu verziju.

## Pretpostavke
- [P1] Cijene, rokovi i tehnički podaci u demu su izmišljeni, u rasponu tržišta iz `reference.md`, i na sajtu su označeni kao primjer.
- [P3] Upiti sa demo sajta stižu Vladanu.
- [P4] Nema online plaćanja; „kupovina“ znači konfiguraciju i upit.

## Otvorena pitanja
- Domen i registar za ime Ognjište nisu provjereni.
- AI asistent traži API ključ i mjesečni limit potrošnje; postavlja ga Vladan.

## Koncept
Puni koncept, tehnika i plan: `koncept.md`.
