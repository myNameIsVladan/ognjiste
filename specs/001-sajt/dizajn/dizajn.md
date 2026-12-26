# Dizajn: Ognjište, sajt za montažne kuće

> Cjelina: 001-sajt | Kreirano: 2026-12-25 | Status: Ekrani (odobren)
> Izvor: `../../koncept.md` i `../../brief.md` (dizajn ide prije speca, uz Vladanovo odobrenje, zapisano u `.sd/projekat.json`)
> Odobreno (Vladan): 26. 12. 2026 | Odobreno (klijent): nema klijenta, demo za više firmi | Krug izmjena: 1 / 2

## 1. Ulaz
- **Korisnik:** porodica ili par koji bira kuću i želi brzo da vidi ponudu, veličinu, izgled i okvirnu cijenu.
- **Osjećaj:** luksuzno, mirno, stvarno. Realizam ispred funkcija.
- **Pravila iz koncepta:** ponuda od 12 kuća dostupna odmah, sve kuće u istoj razmjeri, „sjedanje na mjesto“ kao jedini način kretanja, boje iz svjetla, vatra kao potpis.
- **Ograničenja:** crnogorski i engleski, telefon jednako važan kao računar, cijene su primjer.

## 2. Pravci
Oba pravca imaju isti sadržaj, da poređenje bude pošteno: prvi ekran sa sklapanjem Sutona, ponuda od 12 kuća sa filterima, Suton iznutra, osnova, siva faza i ključ u ruke, upit.

### Pravac A: Dan (`prototip/pravci/a.html`)
Sve kuće stoje na istoj livadi, svaka u svom satu, od 05:40 do 23:50. Kupac povuče dan i ivica zida prelazi preko ekrana: ista livada, druga kuća, drugo svjetlo. Ime kuće stoji na nebu, iza krova.
- **Pismo:** Instrument Sans, 600 za naslove, tabelarne cifre.
- **Boje:** snimak nosi boju; ispod je hladna krečna `#ECEEED` i tinta `#19201F`; vatra `#FF8A3D` samo za izabrano.
- **Ponuda:** tabela sa minijaturama u istoj razmjeri, sortiranje po koloni, filteri, veliki prikaz pored.
- **Ton:** film, mir, mjesto za život.

### Pravac B: Elementi (`prototip/pravci/b.html`)
Kuća kao precizan proizvod: na jednobojnoj podlozi, uvijek iz istog ugla. Svaka kuća ima svoju boju. Suton se sklapa iz dijelova na prvom ekranu, a na skrol se ponovo rastavi i dijelovi dobiju ime.
- **Pismo:** Archivo sa promjenljivom širinom. Širina imena prati dužinu kuće: Rosa 7,8 m je najuža, Sumrak 18 m najširi.
- **Boje:** 12 boja kuća, od zore `#DDC3B4` do ponoći `#141E1C`; Suton `#B34E2A` nosi stranicu.
- **Ponuda:** polje od 12 obojenih ploča; ploča se raširi preko cijelog ekrana.
- **Ton:** samouvjereno, grafički, pamti se.

**Izabran:** Pravac A „Dan“ (Vladan, 25. 12. 2026.). Pravac B ostaje u prototipu kao arhiva i ne ulazi u gradnju.

**Izmjena, krug 1 (Vladan, 25. 12. 2026.):** tema dana je izbačena. Nema trake sa kućama kroz dan, preliva boja, promjene doba dana između kuća ni imena po dobu dana. Od pravca A ostaju pismo, boje, prvi ekran sa sklapanjem kuće i oblik bez zaobljenja. Ponuda je obična i pregledna: kartica sa velikom slikom, ime, površina, sobe i cijena. Svaka kuća ima svoje okruženje i svoj ugao, po danu.

## 3. Dizajn sistem (tokeni)
Jedini izvor stilova je `prototip/tokeni.css`. Kontrast je izračunat prema podlozi na kojoj se boja koristi.

| Token | Vrijednost | Upotreba | Kontrast |
|---|---|---|---|
| `--papir` / `--papir-2` | `#ECEEED` / `#DFE3E1` | podloga stranice / izabran red | |
| `--tinta` | `#19201F` | tekst, glavno dugme | 14,2 |
| `--tinta-2` | `#55605D` | sporedni tekst | 5,6 |
| `--linija` / `--ivica` | `#C9CFCC` / `#75807C` | linija reda (bez značenja) / ivica polja | 3,5 |
| `--svjetlo` / `--svjetlo-2` | `#F7F5EF` / `#B9C0BF` | tekst na snimku i na noći / sporedni | 16,5 / 9,8 |
| `--noc` / `--noc-2` | `#12171C` / `#1D242B` | donja traka, asistent, podnožje | |
| `--vatra` | `#FF8A3D` | samo izabrano, na tamnom | 7,7 |
| `--vatra-t` | `#B04208` | izabrano na papiru | 5,0 |
| `--greska` / `--greska-n` | `#A8231A` / `#FFB0A3` | greška na papiru / na noći | 6,2 / 10,3 |
| `--pismo` | Instrument Sans 400–700 | sve, cifre iste širine | |
| `--t-h1` / `--t-h2` / `--t-h3` | 44–104 / 34–72 / 24–30 px | naslovi, 600 | |
| `--t-jako` / `--t-uvod` / `--t-tekst` / `--t-sitno` | 21 / 18 / 16 / 14 px | ispod 14 px nema teksta | |
| `--r1` … `--r8` | 4, 8, 12, 20, 32, 52, 84, 136 px | razmaci | |
| `--dodir` | 44 px | najmanja površina za prst | |
| `--radijus` | 0 | ploče su ravne kao elementi kuće; bez sjenki | |
| `--sjeda` / `--izlaz` | `.77,0,.175,1` / `.23,1,.32,1` | zid klizi / nešto dolazi | |

Tamni režim: ne.

## 4. Komponente
Sve na jednom mjestu, sa stanjima: `prototip/ekrani/dijelovi.html`.

| Dio | Stanja |
|---|---|
| Dugme (glavno, svijetlo, obod, veza) | miš, pritisnuto, fokus, radi, isključeno |
| Izbor u redu (filter, faza, plac) | izabrano, miš, fokus, nedostupno |
| Klizač (površina, cijena, doba dana, presjek) | vrijednost, fokus |
| Uzorak materijala i dodatak | izabrano, fokus, doplata |
| Polje | prazno, popunjeno, pomoć, greška |
| Poruka | prazno (nema kuća), greška, učitavanje |
| Asistent | prijedlozi, traži, odgovor sa vezom, ne zna, prekinuta veza |
| Kartica kuće | obično, miš, fokus; ista na početnoj i na stranici kuće |
| Zid (prelaz) | jedini veliki prelaz: između pogleda, soba i podova |

## 5. Ekrani
Računar 1440 × 900, telefon 390 × 844. Spec još ne postoji, pa kolona *Pokriva* upućuje na koncept.

| Ekran | Pokriva (koncept) | Računar | Telefon | Status |
|---|---|---|---|---|
| Početna (`pocetna.html`) | 3.1 i 3.2: sklapanje, 12 kuća u karticama, filteri i redoslijed, unutra, zid, plac, upit | da | da | odobren |
| Panorama 100 (`panorama-100.html`): spolja, presjek, osnova, unutra, uredi | 3.3, konfigurator, šta je uključeno | da | da | odobren |
| Kuća iz ponude (`kuca.html?id=…`) | 3.2, za kuće bez 3D-a | da | da | odobren |
| Tvoj plac (`plac.html`) | 3.4 | da | da | odobren |
| Put do useljenja (`put.html`) | 3.5 | da | da | odobren |
| Upit (`upit.html`), greška slanja: `?greska` | 3.6, PDF i WhatsApp | da | da | odobren |
| Asistent (panel na svakom ekranu) | 3.7 | da | da | odobren |

**Odluke u ekranima**
- **Imena kuća** govore šta je kuća i kolika je: Vikend 32 i 44, Moderna 54, 58 i 124, Klasik 74 i 80, Alpina 80, Panorama 100, 112 i 136, Vila 160. U nazivima datoteka i u Blenderu ostaju stare oznake (`suton`, `zora`…); veza je u `ekrani/kuce.js`.
- Klizač doba dana ostaje samo u 3D prikazu Panorame 100, jer tamo stvarno mijenja svjetlo na kući i u njoj.
- Posebna stranica „Kuće“ nije potrebna: cijela ponuda sa filterima je odmah ispod prvog ekrana, a „Kuće“ u meniju vodi tamo.
- Boje se slobodno kombinuju: svaki materijal je zaseban render sa svojom maskom, preko iste početne slike. Time je riješeno pitanje iz probe kvaliteta za mirnu sliku. Za okretanje u izabranoj boji treba po jedan dodatni krug rendera za svaku boju; odlučuje se u planu.
- „Tvoj plac“ koristi horizont: kad kupac poklopi liniju sa horizontom na fotografiji, kuća na svakoj udaljenosti stoji na tlu i u tačnoj je veličini. Na kosom terenu kupac je spusti ili podigne prstom, pa je tada veličina okvirna.

**Čega u prototipu još nema**
- Promjena scene na istoj kući (šuma, planina, more, grad). Slike u ponudi su snimljene u različitim okruženjima, ali kupac ih ne bira. Renderuju se u fazi 4.
- Osnove i enterijer za ostalih 11 kuća: faze 5 i 6.
- Engleski, slanje upita i pravi AI odgovori: poslije plana. Odgovori asistenta su unaprijed napisani.
- Dodaci (paneli, pumpa, žaluzine, terasa) mijenjaju cijenu, a na slici se ne vide.

## 6. Kretanje
| Šta | Kako | Zašto |
|---|---|---|
| Uvod | sklapanje kuće 3 s, može da se preskoči, dugmad radi odmah | objašnjava šta je montažna kuća |
| Promjena sobe | uspravna ivica pređe preko ekrana, 520–900 ms, `cubic-bezier(.77,0,.175,1)` | panel sjeda na mjesto |
| Pogledi na kuću | isti prelaz, 760 ms; na telefonu odmah | jedna scena, pet pogleda |
| Presjek | slojevi se razdvoje jednom, 1,3 s; dalje kupac vuče klizač | pokazuje šta je u zidu |
| Put do useljenja | slika se podigne odozdo uz skrol | redosljed gradnje |
| Asistent i meni | zid sa desne strane, 420 ms | isti jezik |
| Filteri | kartice klize na novo mjesto, 420 ms | vidi se šta je ispalo |
| Tastatura | bez animacije | brzina |
| `prefers-reduced-motion` | bez sklapanja i klizanja, odmah krajnje stanje | pristupačnost |

## 7. Pregled
- Lokalno: `http://localhost:4630/` (server `ognjiste`), spisak svih ekrana. Pravci: `/pravci/`, proba: `/proba/`.
- Slike za ekrane: `blender/izgled.py` (boje i maske), `zid.py`, `pod.py`, `primjer.py`, pa `pripremi_ekrane.py`.
- Slike kuća u ponudi: `blender/nebo_exr.py` (nebo i isječak iza kuće), `mjesta.py` (mjesto, ugao i svjetlo svake kuće), `mjesta.sh`.
- Slike: `blender/ponuda.sh` renderuje, `pripremi.py` pravi web verzije, `snimi.mjs` pravi snimke ekrana i ispisuje greške.
- Osnova i površine soba Sutona su iz modela (99,7 m², zato na sajtu piše 100 m² umjesto ranijih 98).

## 8. Šta je demo, a šta puna verzija
Odluka (2026-12-26): odobreni prototip je demo koji se pokazuje klijentu. Puna verzija se radi tek po dogovoru sa klijentom, po `../plan.md`.

- **Radi u demou:** 12 kuća sa filterima, stranica svake kuće, Panorama 100 u 3D-u (okretanje, doba dana, presjek, osnova, tri tačke unutra, boje i cijena), kuća na fotografiji placa, put do useljenja, koraci upita, PDF i WhatsApp.
- **Samo se pokazuje:** upit se ne šalje, a odgovori asistenta su unaprijed napisani.
- **Tek u punoj verziji:** druga okruženja u 3D-u, još tri kuće u 3D-u, dodaci na slici, osnove ostalih kuća, engleski, pravi asistent.

## 9. Povratne informacije
- 25. 12. 2026: izabran pravac A. Urađeni konačni stilovi i svi ekrani.
- 25. 12. 2026, krug 1: „boje odje mi se ne svidjaju, i sto je napravljeno ovo na foru jutro, rosa, podne itd... treba da budu kuce razlicite kao na svaki sajt, i to je to, normalna ponuda. a ovaj toggle samo promijeni boju pozadine“. Urađeno: traka i prelivi izbačeni, nova imena, kartice, nove slike svake kuće na svom mjestu.
- 26. 12. 2026: Vladan odobrio ekrane („Odobravam“).
