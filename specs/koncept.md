# Koncept: „Jedan dan u kući“

> Odobreno 2026-12-24 uz izmjene: ime Ognjište, 12 kuća u ponudi, realizam ispred funkcija
> **Izmjena 2026-12-25 (Vladan):** ideja „jedan dan u kući“ više ne važi za ponudu, imena i boje. Ponuda je obična i pregledna, a kuće se zovu po tipu i površini. Suton je Panorama 100, Zora Alpina 80, Podne Klasik 80, Ponoć Vila 160. Vidi `001-sajt/dizajn/dizajn.md`.

## 0. Pravila poslije odobrenja
- **Ime: Ognjište.** Mjesto vatre oko kog se okuplja porodica. Vatra je i vizuelni potpis: kako dan odmiče, toplo svjetlo iz sredine kuće preuzima scenu.
- **Realizam ispred funkcija.** Ako neki dio izgleda vještački, ne ide na sajt dok se ne popravi. Slika iz rendera ima prednost nad slabijim 3D-om uživo.
- **Ponuda je pregledna i vidi se rano:** 12 kuća, od toga 4 sa punim 3D-om. Kupac do pune ponude dolazi jednim dodirom sa prvog ekrana, a filtri su kvadratura, sobe, cijena i tip.

## 1. Ideja
Kupac ne bira kvadrate, nego kako će mu izgledati dan. Zato sajt traje jedan dan: počinje u zoru, dok se kuća sklapa, a završava noću, sa upaljenim prozorima i pozivom na upit. Svjetlo na kući, boje stranice i tekst idu zajedno.

Drugo pravilo je **sjedanje na mjesto**. Montažna kuća nastaje tako što elementi precizno sjednu jedan u drugi. Tako se kreće i sajt: paneli klize i zaključaju se, bez lebdenja, odskakanja i nasumičnih efekata pojavljivanja.

### Četiri kuće, četiri doba dana
| Kuća | Tip | Potpis | Enterijer | Glavna scena |
|---|---|---|---|---|
| **Suton** (glavna) | moderna prizemna, ~100 m² | nisko zlatno svjetlo kroz veliko staklo | topli minimalizam: hrast, malter, lan | šuma |
| **Zora** | A-frame, ~80 m² | magla i prvo sunce kroz zabat | planinski: tamno drvo, vuna, peć | planina |
| **Podne** | klasična, ~80 m² | oštre sjenke, trpeza na trijemu | porodični: svijetlo drvo, boja, police | grad (predgrađe) |
| **Ponoć** | moderna na sprat, ~160 m² | kuća svijetli iznutra | tamni luksuz: orah, kamen, skrivena rasvjeta | more |

## 2. Izgled
- **Boje iz svjetla:** zora (hladna siva i blijeda breskva), podne (krečno bijela i oštra sjenka), suton (rđa i ćilibar na tamnom), noć (zeleno-crna i topli prozori). Bez stalne bež pozadine i bez zlatnih ukrasa.
- **Slova:** precizan grotesk sa punim č, ć, š, ž, đ. Podaci kao na arhitektonskom crtežu: kote, oznake presjeka, tabelarne cifre. Tačno pismo biramo u fazi dizajna, na pravim naslovima.
- **Prelazi:** ivica zida ili krova prelazi preko ekrana i otkriva sljedeću stranicu. Linija crteža postaje ivica prave kuće.
- **Sjenke lišća** preko jednobojnih površina, jer povezuju sadržaj sa scenom u kojoj je kuća.

## 3. Struktura
1. **Početna**, najviše 6 poglavlja: sklapanje kuće (3–4 s, može da se preskoči), četiri kuće, okruženja, unutra, od čega je napravljena, upit. Dugmad „Izaberi kuću“ i „Upit“ dostupna su odmah, bez čekanja animacije.
2. **Kuće**: 12 kuća: 4 sa punim 3D-om i 8 sa realističnim renderima, osnovom i cijenom. Filteri: kvadratura, sobe, cijena, tip. Sve kuće su prikazane u istom kadru i istoj razmjeri, da se veličina vidi na prvi pogled.
3. **Stranica kuće** je jedna scena sa pet pogleda, bez promjene stranice:
   - *Spolja*: okretanje, zum, okruženje, klizač doba dana
   - *Presjek*: temelj, konstrukcija, izolacija, krov; klik na sloj objašnjava čemu služi
   - *Osnova*: krov se podigne, kamera ode iznad, sobe dobiju nazive i m²; klik na sobu vodi unutra
   - *Unutra*: vođene tačke i pogled okolo; kroz prozor se vidi izabrano okruženje
   - *Uredi*: fasada, krov, stolarija, podovi, dodaci, siva faza ili ključ u ruke; okvirna cijena uvijek vidljiva
4. **Vaš plac**: kupac doda fotografiju, postavi horizont, veličinu i sunce, i vidi kuću na svom mjestu. Fotografija ostaje na uređaju dok kupac ne odluči da je pošalje uz upit.
5. **Put do useljenja**: plac, dozvola, temelj, montaža, završni radovi, ključ; šta radi kupac, a šta firma.
6. **Upit**: plac, lokacija, rok, budžet, kontakt. Kupac dobija link i PDF sa slikom svoje kuće, osnovom, izborima i okvirnim rasponom, ili šalje isto na WhatsApp/Viber.
7. **AI asistent**: odgovara iz provjerene baze znanja o kućama, fazama i gradnji. Kad ne zna, to kaže i nudi upit. Ne obećava cijenu ni rok.

## 4. Dodatni prijedlozi
- **Prilagođavanje firmi (preporuka za prvu verziju):** logo, boje, kuće, cijene i kontakt u jednoj datoteci. Isti demo tako brzo dobija ime firme kojoj ga pokazuješ.
- **Šta je uključeno:** jasna tabela sive faze i ključa u ruke. Na tržištu je „ključ u ruke“ kod svake firme nešto drugo (temelj, kuhinja, sanitarije).
- **Ljudska mjera:** dodir na zid pokaže dužinu, a silueta čovjeka razmjeru sobe.
- **Kasnije:** kuća u prirodnoj veličini kroz kameru telefona (AR), snijeg, poređenje kuća, njemački i ruski.

## 5. Tehnika
> **Izmjena 2026-12-26:** važi `001-sajt/plan.md`. Umjesto Next.js-a, three.js-a, GSAP-a i Vercela: Astro, sopstveni motor nad renderima sa dubinom i Vladanov server. Razlozi su u odlukama O1–O4.

- **Osnova:** Next.js, TypeScript, Tailwind sa tokenima, three.js (React Three Fiber), GSAP, Vercel. Verzije se provjeravaju u planu.
- **WebGL 2 kao osnova.** WebGPU samo kao kasnije poboljšanje: podrška na telefonima nije potvrđena.
- **Realizam:** kuće se modeluju u Blenderu u stvarnim mjerama. Svjetlo se unaprijed izračuna (Cycles) odvojeno od boje materijala, pa promjena fasade ili poda ostaje realna.
- **Doba dana:** četiri izračunata stanja (zora, podne, suton, noć) između kojih se glatko prelazi. Klizač je zato uvjerljiv prikaz, a ne tačna simulacija sunca za određenu parcelu.
- **Renderi:** mirni kadrovi, katalog i PDF iz istog Blender modela. Kad se kamera zaustavi na ključnom mjestu, 3D može neprimjetno da pređe u render.
- **Codex slike:** predjeli, nebo, teksture, detalji u enterijeru i atmosfera. Ne za izgled same kuće: generisana slika može da promijeni prozor ili krov, pa bi kupac vidio kuću koja ne postoji.
- **Učitavanje:** prvo slika, pa lagani model, pa detalji. Enterijer se učitava tek pri ulasku. Slabiji uređaji dobijaju lakšu verziju, a oni bez 3D-a rendere.
- **Ciljevi za prosječan telefon na 4G:** glavni sadržaj do 2,5 s; početni kod do 200 KB; spoljašnjost kuće do 4 MB, enterijer do 8 MB; najmanje 30 slika u sekundi (60 na računaru).
- **Pristupačnost:** tastatura, smanjeno kretanje, tekstualna osnova i tabela mjera uz svaki 3D prikaz.
- **Upiti:** mejl i zaštita od spama; čuva se samo ono što kupac pošalje.
- **Računar za render:** GTX 1650 sa 4 GB. Dovoljan, ali spor i sa ograničenom memorijom. Ako proba pokaže da ne može, predlažem plaćeni render u oblaku; trošak se odobrava posebno.

## 6. Plan
| Faza | Šta dobijaš | Tvoja odluka |
|---|---|---|
| 1. Proba kvaliteta | Suton spolja i dnevna soba u pregledaču, u dva doba dana, na tvom telefonu | da li je realizam dovoljno dobar |
| 2. Dizajn | dva vizuelna pravca, pa ključni ekrani za telefon i računar | izbor pravca i odobrenje ekrana |
| 3. Spec i plan | tačan spisak funkcija, zadaci, provjere | odobrenje plana |
| 4. Suton do kraja | svih pet pogleda, sve scene, konfigurator, cijena, upit i PDF | odobrenje kvaliteta |
| 5. Cio sajt | početna, katalog, vaš plac, put do useljenja, asistent, engleski | pregled na uređajima |
| 6. Ostale tri kuće | Zora, Podne, Ponoć po istom postupku | odobrenje svake |
| 7. Završno | brzina, uređaji, pristupačnost, privatni link za pokazivanje | odobrenje objave |

Proba kvaliteta ide prva jer od nje zavisi sve ostalo. Iz nje se mjeri i koliko traje render, pa tek tada ima smisla dati rok.

## 7. Rizici
- **Obim 3D-a:** četiri kuće, četiri enterijera, četiri scene i četiri doba dana. Zato se predjeli dijele između kuća, a svjetlo unutra ne zavisi od scene.
- **Različiti enterijeri** traže najviše modela namještaja. Koristimo i besplatne modele sa provjerenom licencom.
- **Vaš plac:** najbolje radi na fotografiji snimljenoj u visini očiju, na dnevnom svjetlu. Kupac dobija kratko uputstvo.
- **Asistent** ima trošak po razgovoru, pa dobija dnevni limit.
