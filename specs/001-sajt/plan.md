# Plan: Ognjište, sajt za montažne kuće

> Cjelina: 001-sajt | Kreirano: 2026-12-26 | Status: Na čekanju, dok se ne nađe klijent
> Ulaz: `spec.md`, `dizajn/dizajn.md`, `dizajn/proba-kvaliteta.md`, `.sd/ustav.md`
> Odobreno: nije. 2026-12-26: Vladan je odlučio da projekat ostane na nivou demoa, jer puna verzija previše traje i troši. Ovaj plan važi kao polazna tačka kad se nađe klijent.

## Sažetak
Sajt je skup gotovih stranica sa dva serverska posla: slanje upita i odgovori asistenta. Kuća u 3D-u nije model koji telefon crta uživo, nego niz pravih rendera sa podatkom o dubini, između kojih naš motor pravi glatko kretanje. Tako je postignut realizam koji je Vladan odobrio, i zato ostaje. Odobreni prototip se ne piše ispočetka, nego se sređuje u Astro sa TypeScriptom. Sajt živi u kontejneru na Vladanovom postojećem serveru, kao i ostali demo sajtovi.

## Tehnički kontekst
- **Jezik/verzija:** TypeScript 6.0 (strict), Node 24. TypeScript 7 postoji, ali ga `@astrojs/check` još ne podržava.
- **Framework / glavne zavisnosti:** Astro 7.5, `@astrojs/node` 11.2, zod 4.6, jsPDF 4.2 (učitava se tek na dugme), `@anthropic-ai/sdk` 1.25 (samo na serveru). Bez Reacta, Tailwinda, three.js-a i GSAP-a.
- **3D prikaz:** sopstveni WebGL2 motor iz probe (oko 12 KB).
- **Podaci / baza:** nema baze. Sadržaj je u fajlovima, izbor kupca na njegovom uređaju, a upit ide mejlom. Na serveru postoji samo red upita koji čekaju slanje i brojač potrošnje asistenta.
- **Autentikacija:** nema.
- **Testiranje:** Vitest 5 (cijena, filteri, upit, red slanja, asistent, prevod), Playwright 1.66 (tokovi na 390 i 1440 px), axe (pristupačnost), Lighthouse. Biome za stil koda, `astro check` za tipove.
- **Hosting i okruženja:** lokalno → produkcija na postojećem Hostinger serveru, iza postojećeg Caddy-ja.
- **Spoljni servisi:** Resend (postojeći nalog i domen), Claude API (nalog i limit postavlja Vladan). Blender, Poly Haven i Codex se koriste samo u izradi.
- **Ciljne platforme / uređaji:** od 360 px; posljednje dvije verzije Chromea, Safarija, Edgea i Firefoxa.
- **Ciljevi performansi:** glavni sadržaj do 2,5 s; kuća do 4 MB prije dodira (telefon sada 3,4, računar 5,0, pa se na računaru na početku preuzima manje kadrova); enterijer do 8 MB (sada 3,2); najmanje 30 slika u sekundi na telefonu.
- **Ograničenja:** `noindex` dok Vladan ne odobri javnu objavu; render radi jedan po jedan i traži oko 2,5 GB slobodne memorije.

## Provjera ustava (KAPIJA)
| Pravilo | Prije | Poslije | Napomena |
|---|---|---|---|
| I. Razumijevanje prije koda | da | da | brief, spec i dizajn odobreni |
| II. Odobrenja | da | da | svaka kuća, server, DNS, API nalog i objava traže posebno „da“ |
| III. Dizajn prije gradnje | da | da | `tokeni.css` se prenosi bez izmjene; novi dijelovi (okruženja, osnova za svih 12, privatnost) koriste postojeće komponente i idu Vladanu na pregled u svojoj etapi |
| IV. Mali provjerljivi koraci | da | da | etape ispod; računanje ima automatske testove |
| V. Jednostavno, Docker za servise | da | da | jedan mali kontejner, nema baze |
| VI. Podaci i tajne | da | da | ključevi samo na serveru; upit se briše sa servera čim je dostavljen |
| VII. Tekst i jezik | da | da | crnogorski i engleski u odvojenim fajlovima |
| VIII. Kvalitet | da | da | pravi telefon već u etapi 0 |

## Odluke
| # | Odluka | Razlog | Odbačeno |
|---|---|---|---|
| O1 | Renderi sa dubinom i naš motor, umjesto 3D modela uživo *(mijenja koncept)* | jedini način koji je dao odobren realizam, a radi i na slabijem telefonu | three.js / React Three Fiber: slabiji izgled, veći kod, teži za telefon |
| O2 | Astro umjesto Next.js-a *(mijenja koncept)* | gotove stranice i dva mala serverska posla; prototip je već običan HTML i JS | Next.js + React: prepisivanje svega bez koristi za kupca |
| O3 | CSS iz prototipa umjesto Tailwinda | odobreni izgled već ima svoje tokene | Tailwind: isti izgled napisan drugi put |
| O4 | Vladanov server umjesto Vercela *(mijenja koncept)* | već radi, bez novog troška; besplatni Vercel nije za poslovnu upotrebu | Vercel Pro: nov mjesečni trošak |
| O5 | Adresa `ognjiste.vladandjurovic.com` | isto kao ostali demo sajtovi; svoj domen se dodaje kasnije | nov domen prije nego što ime bude provjereno |
| O6 | Slike i kadrovi u posebnom folderu na serveru, ne u kontejneru | biće ih oko 700 MB; kod se tako objavljuje za minut, a slike samo kad se promijene | sve u kontejneru: spora objava svake sitnice |
| O7 | Upit se prvo upiše u red na disku, pa šalje, pa briše | ako mejl servis ne radi, upit se ne gubi (FR-023) | slanje bez reda; baza podataka |
| O8 | Upit ima svoj broj koji pravi pregledač | dva pritiska na dugme daju jedan mejl | provjera po sadržaju |
| O9 | Upiti se u mejlu brišu poslije 90 dana, kratkom skriptom | strože od granice u specu (12 mjeseci, slike 3 mjeseca), a jedno pravilo za sve | ručno brisanje: lako se zaboravi |
| O10 | Boje pri okretanju: svjetlo, uzorak i maska materijala iz istog rendera, a boju slaže pregledač | sve kombinacije bez posebnog rendera za svaku | poseban krug za svaku boju: oko 13 sati rendera po okruženju za jednu kuću |
| O11 | Dodaci se vide u pogledu „Uredi“ i na slici za upit, a pri okretanju ne | pokazuje šta kupac dobija; dodaci u svakom kadru bi udvostručili renderovanje | dodaci na svih 72 kadra |
| O12 | Pogled kroz prozor zamjenjuje predio prema izabranom okruženju | jedna panorama po tački i dobu dana služi za sva okruženja | nova panorama za svako okruženje |
| O13 | PDF se pravi na uređaju kupca | radi i bez servera, a podaci ne putuju; č, ć, š, ž, đ idu kroz ugrađeno pismo | štampa iz pregledača: na telefonu nepouzdana |
| O14 | Asistent: Claude Haiku 5.5, sa cijelom bazom znanja u svakom pitanju | baza je mala, pa pretraga nije potrebna; najviše oko 0,15 centi po pitanju | vektorska baza: nepotrebna; jači model samo ako proba od 15 pitanja ne prođe |
| O15 | Server provjerava odgovor: veza mora da postoji, a svaki broj mora da bude u bazi znanja | asistent ne može da izmisli cijenu ili rok | oslanjanje samo na uputstvo modelu |
| O16 | Podaci firme su jedan folder, a sajt se pravi posebno za svaku firmu | nijedna firma ne vidi podatke druge; prilagođavanje do jednog sata | jedan sajt sa prekidačem firmi |

Mjerenja, izvori i računica: `istrazivanje.md`.

## Struktura projekta
```
montazne-kuce/
├─ src/
│  ├─ pages/        index · kuce/[kuca] · plac · put · upit · privatnost · 404 · en/(isto) · api/upit.ts · api/pitaj.ts · api/zdravlje.ts
│  ├─ raspored/     Stranica.astro (zaglavlje, podnožje, jezik, SEO)
│  ├─ dijelovi/     Uvod · Filteri · Kartica · Cijena · Osnova · Slicne · Presjek · Uredi · Asistent · KoraciUpita
│  ├─ prikaz/       motor.ts · krug.ts · obilazak.ts · boje.ts · okruzenje.ts · rezerva.ts
│  ├─ plac/         horizont.ts · slaganje.ts
│  ├─ racun/        cijena.ts · filteri.ts · izbor.ts · upit.ts · povrsine.ts · dijeljenje.ts   (čista logika, testovi pored)
│  ├─ server/       red.ts · mejl.ts · limit.ts · asistent.ts · provjera-odgovora.ts
│  ├─ firme/        ognjiste/{firma,kuce,opcije,znanje}.ts · proba/ (druga firma, za test)
│  ├─ tekst/        me.ts · en.ts
│  └─ stil/         tokeni.css · dijelovi.css
├─ mediji/          <kuca>/{ponuda,krug,panorame,uredi,presjek,osnova}   (van gita, prenosi se posebno)
├─ izrada/          Blender i Python skripte iz prototipa, red rendera
├─ testovi/         e2e
├─ objava/          Dockerfile · docker-compose.yml · caddy-blok.txt · objavi.sh · mediji.sh
└─ specs/           dokumenti i prototip (ostaje kao referenca)
```

## Model podataka
→ `model-podataka.md`

## Ugovori / API
→ `ugovori/upit.md`, `ugovori/asistent.md`, `ugovori/kadrovi.md`

## Etape
Redosljed iz speca: prvo Panorama 100 do kraja, pa cio sajt, pa ostale tri kuće. Kod se piše danju, a kadrovi se renderuju noću.

| Etapa | Šta Vladan dobija | Njegova odluka |
|---|---|---|
| 0. Temelj i dvije probe | prazan sajt sa stilom i testovima; okretanje na pravom telefonu; boje složene u pregledaču | da li probe prolaze |
| 1a. Panorama 100: cijena i upit (US1, US3) | stranica kuće, uređivanje, cijena, upit koji stiže na mejl, PDF, WhatsApp i Viber | primalac i brojevi |
| 1b. Panorama 100: obilazak i okruženja (US2) | okretanje, doba dana, šuma, planina, more, grad, presjek, osnova, enterijer | **odobrenje kvaliteta** |
| 2a. Ponuda (US1, US6) | početna, 12 kuća, filteri, stranice kuća sa osnovama, put do useljenja, privatnost | pregled |
| 2b. Plac i asistent (US4, US5) | kuća na fotografiji; asistent sa limitom | API nalog i limit |
| 2c. Engleski i druga firma (US7, US8) | prevod; proba prilagođavanja izmišljenoj drugoj firmi | pregled prevoda |
| 3. Alpina 80, Klasik 80, Vila 160 (US2, US3) | jedna po jedna u punom prikazu | odobrenje svake |
| 4. Kvalitet | brzina, pristupačnost, Safari i Firefox, 5 ljudi prolazi kroz sajt | pregled |
| 5. Objava | adresa sa `noindex` | posebno „da“ za DNS, Caddy i objavu |

### Koliko traje renderovanje
Računato iz izmjerenih kadrova na ovom računaru, sa grafičkom karticom i dovoljno memorije:

| Šta | Vrijeme |
|---|---|
| Jedno okruženje: 72 kadra × dan i veče × računar i telefon | oko 4 h |
| Četiri okruženja | oko 16 h |
| Enterijer, uređivanje, osnova, presjek | oko 4 h |
| **Jedna kuća** | **oko 20 h, dvije do tri noći** |
| **Sve četiri** | **oko 80 h, osam do dvanaest noći** |

U ovo ne ulazi modelovanje enterijera i ispravljanje grešaka. Ako noći nijesu dovoljne, render u oblaku je moguć, ali je to nov trošak i predlaže se posebno.

## Provjere
| Šta | Kako |
|---|---|
| SC-001 snalaženje | 5 ljudi prije objave; organizuje Vladan |
| SC-003 upit se ne gubi | 20 upita sa lažnim mejl servisom koji pada, gašenje kontejnera usred slanja, dvostruki pritisak |
| SC-004 realizam | svaka kuća ide Vladanu na telefon i računar prije ugradnje |
| SC-005 asistent | 10 pitanja sa odgovorom i 5 bez, na oba jezika, i pokušaji navođenja; ponavlja se pri svakoj promjeni baze znanja |
| SC-006 druga firma | sajt napravljen sa folderom `proba`; test traži da se „Ognjište“ nigdje ne pojavi |
| SC-007 i NFR-002 | `mjeri.mjs` na računaru, a na pravom telefonu brojač sličica |
| NFR-001, NFR-003 | Lighthouse na telefonu i test koji sabira preuzete megabajte |
| NFR-004 | axe na svim stranicama, cijeli tok samo tastaturom |
| FR-019 plac | test da fotografija ne napušta uređaj bez izričitog izbora |

## Okruženja i isporuka
- **Lokalno:** `pnpm dev`. Upit se ne šalje, nego ispisuje; asistent bez ključa vraća primjer označen kao primjer.
- **Staging:** nema posebnog; isti kontejner se prvo pokrene lokalno.
- **Produkcija:** kontejner `ognjiste` na mreži `web`, do 256 MB memorije, sa dva foldera na disku: mediji (samo čitanje) i mali folder za red i brojač. Slika kontejnera se pravi na računaru i prenosi. Caddy dobija jedan blok, uz kopiju starog fajla, `caddy validate` i provjeru ostalih sajtova odmah poslije. Povratak: prethodna slika ostaje na serveru.
- **Git:** lokalni repo od etape 0, commit poslije svakog zadatka; mediji i Blender izvori su van gita. GitHub samo ako ga Vladan zatraži.
- **Tajne (.env ključevi, bez vrijednosti):** `RESEND_API_KEY`, `UPIT_PRIMA`, `UPIT_SALJE`, `ANTHROPIC_API_KEY`, `ASISTENT_DNEVNO_USD`, `PUBLIC_WHATSAPP`, `PUBLIC_VIBER`, `FIRMA`, `SAJT_ADRESA`, `PODACI_FOLDER`, `INDEKSIRANJE`
- **Mjesečni trošak:** 0 € novog bez asistenta. Asistent uz dnevni limit od 0,20 $ najviše oko 6 $ mjesečno, a u demo upotrebi znatno manje.

## Rizici
- **Boje složene u pregledaču ne budu realne.** Proba u etapi 0. Rezerva: pri okretanju ostaje osnovna boja uz jasnu napomenu, a izabrane boje se vide u „Uredi“, kao u odobrenom prototipu.
- **Memorija računara.** Render sada staje kad su Chrome i drugi projekti otvoreni. Zato ide noću, sa zatvorenim Chrome-om, i nastavlja se od posljednjeg gotovog kadra.
- **Pravi telefon zastajkuje.** Još nije izmjereno. Mjeri se u etapi 0; rezerva su manji kadrovi i ređi krug.
- **Okruženje more ili grad izgleda vještački.** Važi pravilo iz speca: takvo okruženje ne ide na sajt dok se ne popravi.
- **Četiri različita enterijera su mnogo modelovanja.** Zato kuće idu jedna po jedna, a sajt je upotrebljiv i samo sa Panoramom 100.
- **Disk na serveru.** Potrebno je oko 1 GB; slobodan prostor se provjerava prije prve objave.
- **Asistent slabije piše ijekavicu.** Provjerava se u probi od 15 pitanja na oba jezika; rezerva je jači model uz isti limit.
- **Izmjena Caddy-ja obori druge sajtove.** Kopija, `caddy validate` i provjera odmah poslije.

## Odstupanja od ustava
| Pravilo | Zašto je potrebno | Zašto jednostavnije ne ide |
|---|---|---|
| V. Podrazumijevani stack (Astro umjesto Next.js-a, bez Tailwinda, bez Vercela) | O2, O3, O4 | već jeste jednostavnije: manje zavisnosti i nema novog servisa |
