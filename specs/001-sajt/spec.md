# Spec: Sajt za montažne kuće „Ognjište“

> Cjelina: 001-sajt | Kreirano: 2026-12-26 | Status: Odobren
> Izvor: `specs/brief.md`, `specs/koncept.md`, odobreni dizajn `dizajn/dizajn.md` (2026-12-26)
> Odobreno: 2026-12-26 (Vladan)

Demo sajt izmišljene firme koja prodaje montažne kuće. Vladan ga pokazuje pravim firmama, a sajt radi kao da je njihov: ponuda od 12 kuća, stvaran prikaz kuće, okvirna cijena i upit.

**Pravilo iznad svih zahtjeva:** realizam ide ispred funkcija. Dio koji izgleda vještački ne ide na sajt dok se ne popravi, makar funkcija zbog toga izostala.

## Korisničke priče i provjera

### US1: Pregledam ponudu i pošaljem upit (Prioritet: P1)
Kupac dođe na sajt, vidi kuće i cijene, izabere jednu, pogleda šta dobija i pošalje upit. To je cijeli put od prvog ekrana do kontakta, bez ijedne 3D funkcije.

**Zašto ovaj prioritet:** bez ovoga sajt ne prodaje. Sve ostalo povećava povjerenje i želju, ali upit je cilj.
**Samostalna provjera:** neko ko prvi put vidi sajt nađe kuću do 80.000 € sa dvije spavaće sobe i pošalje upit, a Vladan ga dobije.

**Scenariji prihvatanja:**
1. **Dato** je da je kupac otvorio početnu, **kad** se kuća na prvom ekranu sklapa, **onda** dugmad „Pogledaj kuće“ i „Pošalji upit“ rade odmah, a sklapanje može da se preskoči.
2. **Dato** je 12 kuća, **kad** kupac izabere tip, broj spavaćih soba, najveću površinu i najveću cijenu, **onda** ostaju samo kuće koje ispunjavaju sve uslove i piše koliko ih je.
3. **Dato** je da nijedna kuća ne ispunjava uslove, **kad** se spisak isprazni, **onda** kupac vidi poruku i može jednim dodirom da vrati sve kuće.
4. **Dato** je spisak kuća, **kad** kupac promijeni redoslijed, **onda** se kuće poređaju po površini ili cijeni, rastuće ili opadajuće.
5. **Dato** je da je kupac na stranici kuće, **kad** prebaci između sive faze i ključa u ruke, **onda** se mijenjaju cijena i spisak onoga što je uključeno.
6. **Dato** je izabrana kuća, **kad** kupac prođe četiri koraka upita i pošalje ga, **onda** dobija potvrdu, a Vladan upit sa svim podacima.
7. **Dato** je da veza pukne pri slanju, **kad** slanje ne uspije, **onda** kupac vidi šta se desilo, sve što je upisao ostaje i može da pošalje ponovo.
8. **Dato** je poslat upit, **kad** kupac izabere PDF ili dijeljenje, **onda** dobija dokument sa slikom, izborima i okvirnim rasponom, ili gotovu poruku za WhatsApp ili Viber.
9. **Dato** je da je otvorena bilo koja stranica, **kad** kupac dođe do podnožja, **onda** piše da je sajt demo sa primjerima, a veza vodi na stranicu o privatnosti.

### US2: Obiđem kuću spolja i iznutra (Prioritet: P2)
Kupac otvori jednu od četiri kuće sa punim 3D prikazom, okreće je, približava, gleda od čega je napravljena, vidi raspored i prođe kroz sobe.

**Zašto ovaj prioritet:** ovo je razlog zbog kog se sajt pamti i po čemu se razlikuje od konkurencije. Prvo se do kraja završava Panorama 100.
**Samostalna provjera:** kupac na svom telefonu obiđe Panoramu 100, uđe u dnevnu sobu i zna raspored soba, bez uputstva.

**Scenariji prihvatanja:**
1. **Dato** je otvorena Panorama 100, **kad** kupac povuče prstom ili mišem, **onda** se kuća okreće, a zum radi dugmadima, prstima i točkićem.
2. **Dato** je pogled spolja, **kad** kupac pomjeri klizač doba dana, **onda** se mijenjaju položaj sunca, sjenke i svjetlo u kući, a ne samo pozadina.
3. **Dato** je pogled spolja, **kad** kupac izabere drugo okruženje, **onda** ista kuća stoji u njemu, sa svjetlom koje mu odgovara.
4. **Dato** je presjek, **kad** kupac povuče klizač, **onda** se zid rastavlja na slojeve i za svaki piše čemu služi.
5. **Dato** je osnova, **kad** kupac izabere sobu, **onda** vidi njen naziv i površinu i može da uđe u nju.
6. **Dato** je da je kupac unutra, **kad** izabere sljedeću tačku, **onda** pređe u nju i može da pogleda oko sebe.
7. **Dato** je uređaj koji ne može da prikaže 3D, **kad** kupac otvori kuću, **onda** vidi fotografije istih pogleda i jasnu napomenu.

### US3: Uredim kuću i vidim cijenu (Prioritet: P2)
Kupac bira fasadu, krov, prozore, pod, dodatke i fazu gradnje, i odmah vidi kako kuća izgleda i koliko okvirno košta.

**Zašto ovaj prioritet:** kupac koji je uredio kuću šalje ozbiljniji upit, a firma odmah zna šta želi.
**Samostalna provjera:** kupac promijeni fasadu i doda toplotnu pumpu, a cijena i upit pokažu isti izbor.

**Scenariji prihvatanja:**
1. **Dato** je otvoreno uređivanje, **kad** kupac izabere drugu fasadu, **onda** se mijenja samo fasada, a prikaz ostaje realan.
2. **Dato** je bilo koji izbor, **kad** ga kupac promijeni, **onda** se okvirni raspon cijene mijenja odmah i uvijek je vidljiv.
3. **Dato** je siva faza, **kad** je kupac izabere, **onda** se izbori koji u nju ne ulaze, kao pod, ne računaju i ne nude.
4. **Dato** je uređena kuća, **kad** kupac pređe na upit ili PDF, **onda** su tamo isti izbori, slika i cijena.
5. **Dato** je da kupac zatvori i ponovo otvori sajt na istom uređaju, **kad** se vrati na kuću, **onda** ga čeka njegov izbor.

### US4: Vidim kuću na svom placu (Prioritet: P3)
Kupac doda fotografiju placa i postavi kuću na nju u pravoj veličini.

**Zašto ovaj prioritet:** jako povećava želju za kućom, ali radi i bez njega.
**Samostalna provjera:** na fotografiji snimljenoj telefonom u visini očiju kuća stoji na tlu i djeluje prirodno veliko.

**Scenariji prihvatanja:**
1. **Dato** je da kupac nema fotografiju, **kad** otvori stranicu, **onda** vidi primjer i može odmah da proba.
2. **Dato** je dodata fotografija, **kad** kupac poklopi liniju sa horizontom i zada udaljenost, **onda** je kuća u ispravnoj veličini i stoji na tlu.
3. **Dato** je postavljena kuća, **kad** kupac podesi jačinu i stranu svjetla, **onda** se svjetlo na kući uklopi u fotografiju.
4. **Dato** je gotova slika, **kad** je kupac sačuva ili priloži uz upit, **onda** fotografija napušta uređaj samo ako je izričito izabrao da je pošalje.

### US5: Pitam i dobijem tačan odgovor (Prioritet: P3)
Kupac postavi pitanje svojim riječima i dobije kratak odgovor iz podataka sa sajta.

**Zašto ovaj prioritet:** skraćuje put do odgovora, ali iste informacije postoje na stranicama.
**Samostalna provjera:** deset unaprijed pripremljenih pitanja dobije tačan odgovor, a pet pitanja van sajta dobije „ne znam“ i put do upita.

**Scenariji prihvatanja:**
1. **Dato** je pitanje na koje sajt ima odgovor, **kad** ga kupac pošalje, **onda** dobija odgovor sa vezom ka stranici na kojoj to piše.
2. **Dato** je pitanje na koje sajt nema odgovor, **kad** ga kupac pošalje, **onda** asistent kaže da ne zna i nudi upit.
3. **Dato** je pitanje o konačnoj cijeni ili roku, **kad** ga kupac pošalje, **onda** asistent daje samo podatak označen kao primjer i ništa ne obećava.
4. **Dato** je da je dnevno ograničenje potrošeno ili veza ne radi, **kad** kupac pita, **onda** vidi razumljivu poruku, a pitanje ostaje upisano.

### US6: Znam šta slijedi (Prioritet: P3)
Kupac vidi korake od placa do ključa i zna šta radi on, a šta firma.

**Zašto ovaj prioritet:** neizvjesnost oko dozvola i rokova je čest razlog odustajanja.
**Samostalna provjera:** poslije jedne stranice kupac zna da nabroji korake i ko šta obezbjeđuje.

**Scenariji prihvatanja:**
1. **Dato** je stranica „Put do useljenja“, **kad** kupac prođe kroz nju, **onda** za svaki od šest koraka vidi trajanje, svoje obaveze i obaveze firme.

### US7: Pokažem isti sajt sa imenom druge firme (Prioritet: P3)
Vladan prilagodi demo firmi kojoj ga pokazuje: ime, znak, boje, kontakt, kuće i cijene.

**Zašto ovaj prioritet:** sajt je demo za više firmi, pa prilagođavanje mora da bude brzo.
**Samostalna provjera:** promjenom podataka na jednom mjestu sajt u cijelosti dobije drugo ime, boju, kontakt i cijene.

**Scenariji prihvatanja:**
1. **Dato** su podaci druge firme, **kad** ih Vladan unese na jedno mjesto, **onda** se mijenjaju na svim stranicama, u PDF-u, porukama i odgovorima asistenta, i nigdje ne ostaje staro ime.

### US8: Čitam sajt na engleskom (Prioritet: P3)
Kupac iz dijaspore ili stranac koristi sajt na engleskom.

**Zašto ovaj prioritet:** dio kupaca kuća u Crnoj Gori ne govori jezik, ali prva verzija može da se pokaže i bez toga.
**Samostalna provjera:** cijeli put od ponude do poslatog upita prođe na engleskom, bez rečenice na crnogorskom.

**Scenariji prihvatanja:**
1. **Dato** je otvorena bilo koja stranica, **kad** kupac promijeni jezik, **onda** ostaje na istoj stranici i njegov izbor kuće se ne gubi.

### Granični slučajevi
- Spora ili prekinuta veza: tekst, cijene i upit rade prije nego što stignu slike i 3D.
- 3D prikaz pukne usred korišćenja: kupac vidi fotografiju istog pogleda, a izbori ostaju.
- Kupac je na uređaju uključio smanjeno kretanje: nema sklapanja ni klizanja, odmah se vidi krajnje stanje.
- Fotografija placa je uspravna, prevelika, tamna ili nije slika: sajt je prilagodi ili kaže šta nije u redu.
- Plac je na kosini: kupac ručno spušta ili diže kuću, uz napomenu da je veličina tada okvirna.
- Veza vodi na kuću koja ne postoji: poruka i put do ponude.
- Kupac dva puta pritisne slanje: stiže jedan upit.
- Automatski program popunjava upit: upit se odbacuje, a pravi kupac to ne osjeti.
- Kupac pokuša da navede asistenta da govori o drugim temama ili obeća popust: asistent to ne radi.

## Zahtjevi

### Funkcionalni zahtjevi

**Ponuda i kuće**
- **FR-001**: Početna MORA na prvom ekranu da prikaže kuću koja se sklapa najviše 4 sekunde, sa mogućnošću preskakanja, i dugmad za ponudu i upit koja rade odmah.
- **FR-002**: Ponuda MORA da sadrži 12 kuća. Svaka ima fotografiju, ime, cijenu, površinu, broj spavaćih soba i tip.
- **FR-003**: Svaka kuća MORA biti prikazana u svom okruženju i iz svog ugla, tako da se kuće na prvi pogled razlikuju.
- **FR-004**: Korisnik MORA moći da filtrira kuće po tipu, broju spavaćih soba, površini i cijeni, i da ih poređa po površini ili cijeni.
- **FR-005**: Stranica svake kuće MORA da prikaže fotografije, opis, cijenu za obje faze, šta je uključeno, mjere, osnovu sa površinama soba, poređenje veličine sa drugim kućama i slične kuće.
- **FR-006**: Svaka cijena MORA da nosi fazu na koju se odnosi i oznaku da je primjer.

**Puni prikaz kuće (Panorama 100, Alpina 80, Klasik 80, Vila 160)**
- **FR-007**: Korisnik MORA moći da okreće i približava kuću dodirom, mišem i tastaturom.
- **FR-008**: Klizač doba dana MORA da mijenja stvarno svjetlo i sjenke na kući i u njoj.
- **FR-009**: Korisnik MORA moći da postavi kuću u šumu, planinu, kraj mora i u grad.
- **FR-010**: Presjek MORA da rastavi zid na slojeve sa objašnjenjem svakog i da pokaže sklapanje cijele kuće.
- **FR-011**: Osnova MORA da prikaže sobe sa nazivima i površinama i da vodi u sobu.
- **FR-012**: Korisnik MORA moći da obiđe enterijer kroz unaprijed postavljene tačke i da u svakoj pogleda oko sebe. Svaka od četiri kuće ima svoj enterijer.
- **FR-013**: Kad uređaj ne podržava 3D, sajt MORA da prikaže fotografije istih pogleda i da ostale funkcije rade.

**Uređivanje i cijena**
- **FR-014**: Korisnik MORA moći da bira fasadu, krov, prozore i pod, uz bar tri mogućnosti za svako, i da ih slobodno kombinuje.
- **FR-015**: Korisnik MORA moći da doda opremu (solarni paneli, toplotna pumpa, spoljne žaluzine, veća terasa) i izabere fazu gradnje. Dodatak koji se na kući vidi MORA da se pojavi i na prikazu.
- **FR-016**: Sajt MORA da prikazuje okvirni raspon cijene koji se mijenja sa svakim izborom.
- **FR-017**: Izbor MORA da se zadrži na uređaju i da bude isti na stranici kuće, na placu, u upitu i u PDF-u.

**Plac i put do useljenja**
- **FR-018**: Korisnik MORA moći da postavi kuću na svoju fotografiju: horizont, udaljenost, položaj, jačina i strana svjetla.
- **FR-019**: Fotografija placa MORA da ostane na uređaju dok korisnik izričito ne izabere da je pošalje uz upit.
- **FR-020**: Stranica „Put do useljenja“ MORA da prikaže šest koraka sa trajanjem i obavezama kupca i firme.

**Upit**
- **FR-021**: Upit MORA da ima četiri koraka (kuća, plac, rok i budžet, kontakt), sa povratkom na prethodni korak bez gubitka podataka.
- **FR-022**: Obavezni su samo ime i telefon ili mejl, i mjesto ako kupac ima plac. Greška MORA da piše uz polje i da kaže kako se ispravlja.
- **FR-023**: Svaki poslat upit MORA da stigne Vladanu sa kućom, izborima, rasponom cijene i kontaktom. Ako dostava ne uspije, upit se ne smije izgubiti.
- **FR-024**: Korisnik MORA moći da sačuva PDF sa slikom kuće, osnovom, izborima i rasponom, i da isti sadržaj pošalje preko WhatsApp-a ili Vibera.
- **FR-025**: Upit MORA biti zaštićen od automatskog slanja bez zadatka koji kupac mora da rješava.

**Asistent**
- **FR-026**: Asistent MORA da odgovara samo iz podataka sa sajta, uz vezu ka izvoru, i da kaže kad ne zna.
- **FR-027**: Asistent NE SMIJE da obećava cijenu, rok ili popust, niti da mijenja kuću umjesto korisnika.
- **FR-028**: Asistent MORA da ima dnevno ograničenje potrošnje koje zadaje Vladan.

**Podaci i jezik**
- **FR-029**: Ime firme, znak, boje, kontakt, kuće, cijene i rokovi MORAJU da se mijenjaju na jednom mjestu. Isti podatak ne smije da ima dvije različite vrijednosti na sajtu.
- **FR-030**: Cio sajt, uključujući PDF, poruke i asistenta, MORA da radi na crnogorskom (ijekavica) i engleskom.
- **FR-031**: U podnožju svake stranice MORA da piše da je sajt demo i da su ime, kuće, cijene i rokovi primjer.
- **FR-032**: Sajt MORA da ima stranicu o privatnosti: koji se podaci čuvaju, zašto i koliko dugo.

### Ključni entiteti
- **Kuća**: ime, tip, površina, spavaće sobe, spoljne mjere, opis, cijena za obje faze, sobe sa površinama, fotografije, da li ima puni prikaz.
- **Izbor kupca**: kuća, faza, fasada, krov, prozori, pod, dodaci, okvirni raspon. Živi na uređaju kupca.
- **Upit**: izbor kupca, plac i mjesto, rok, budžet, ime, kontakt i način javljanja, poruka, slika placa ako je priložena, vrijeme i jezik. Tok: poslat → dostavljen → obrisan po isteku roka čuvanja.
- **Firma**: ime, znak, boje, kontakt, jezici.
- **Baza znanja**: pitanja i odgovori o kućama, fazama i gradnji, iz istih podataka kao stranice.

### Uloge
| | Posjetilac | Vladan |
|---|---|---|
| Gleda ponudu, uređuje kuću, pita asistenta | da | da |
| Šalje upit | da | da |
| Dobija upite | ne | da |
| Mijenja podatke firme, kuće i cijene | ne | da |

Posjetilac nema nalog i ne prijavljuje se.

### Sadržaj
| Stranica | Cilj | Glavna akcija |
|---|---|---|
| Početna | da kupac odmah vidi ponudu i cijene | Pogledaj kuće |
| Stranica kuće (8 kuća) | da zna šta dobija i za koliko | Pošalji upit za ovu kuću |
| Puni prikaz kuće (4 kuće) | da obiđe i uredi kuću | Uđi u kuću, pa Pošalji upit |
| Tvoj plac | da vidi kuću na svom mjestu | Pošalji upit za ovaj plac |
| Put do useljenja | da zna šta slijedi | Pošalji upit |
| Upit | da ostavi kontakt | Pošalji upit |
| Privatnost | da zna šta se čuva | nema |

Asistent se otvara sa svake stranice. Tekst pišemo mi, a Vladan ga odobrava kroz pregled. Slike kuća nastaju iz naših modela; kuća se nikad ne izmišlja generisanom slikom.

## Nefunkcionalni zahtjevi
- **NFR-001**: Na prosječnom telefonu i mobilnoj vezi glavni sadržaj početne MORA da se vidi za najviše 2,5 sekunde.
- **NFR-002**: Okretanje kuće MORA da bude glatko: najmanje 30 slika u sekundi na prosječnom telefonu i 60 na računaru.
- **NFR-003**: Prvi prikaz kuće u 3D-u ne smije da prenese više od 4 MB, a enterijer više od 8 MB. Enterijer se preuzima tek kad kupac uđe.
- **NFR-004**: Sve funkcije MORAJU da rade tastaturom, sa vidljivim fokusom, dovoljnim kontrastom teksta i opisom slika. Svaki 3D prikaz ima iste podatke i u tekstu.
- **NFR-005**: Sajt MORA da radi od 360 px širine do velikih ekrana, u dvije posljednje verzije pregledača Chrome, Safari, Edge i Firefox.
- **NFR-006**: Upiti se čuvaju najviše 12 mjeseci, a slika placa najviše 3 mjeseca. Razgovori sa asistentom se ne vezuju za ime ni kontakt.
- **NFR-007**: Svaka stranica i svaka kuća MORA da ima svoju adresu, naslov, opis i sliku za dijeljenje.

## Kriterijumi uspjeha
- **SC-001**: Od pet ljudi koji prvi put vide sajt, bar četvoro bez pomoći nađe kuću po zadatom budžetu i pošalje upit za manje od 3 minuta.
- **SC-002**: Od otvaranja početne do cijena svih kuća kupac dolazi jednim dodirom.
- **SC-003**: Nijedan poslat upit se ne izgubi u probi od 20 upita, uključujući i prekide veze.
- **SC-004**: Za svaku kuću Vladan potvrdi da slike i 3D ne djeluju vještački prije nego što ona ide na sajt.
- **SC-005**: Od petnaest probnih pitanja asistent nijednom ne izmisli podatak.
- **SC-006**: Prilagođavanje imena, znaka, boja, kontakta i cijena drugoj firmi traje najviše jedan sat.
- **SC-007**: Kupac na telefonu srednje klase obiđe Panoramu 100 spolja i iznutra bez prekida i zastajkivanja.

## Redosljed isporuke
1. Panorama 100 u potpunosti: puni prikaz, uređivanje, cijena, upit i PDF.
2. Cio sajt: ponuda, stranice ostalih kuća, plac, put do useljenja, asistent, engleski.
3. Alpina 80, Klasik 80 i Vila 160 u punom prikazu, jedna po jedna, svaka uz Vladanovu potvrdu.

Dok puni prikaz neke od te tri kuće nije gotov, ona ima istu stranicu kao ostale kuće iz ponude.

## Van obima
- Plaćanje, kapara i ugovor preko sajta.
- Nalozi kupaca i prijava.
- Poređenje kuća jedna pored druge.
- Prikaz kuće u prirodnoj veličini kroz kameru telefona.
- Uređivanje sadržaja kroz poseban administratorski ekran.
- Tačna simulacija sunca za određenu parcelu i provjera da li je gradnja na njoj dozvoljena.
- Jezici osim crnogorskog i engleskog.
- Objavljivanje pod imenom stvarne firme bez njenog i Vladanovog odobrenja.

## Pretpostavke
- [P1] Cijene, rokovi i tehnički podaci su izmišljeni, u rasponu tržišta iz `reference.md`, i označeni kao primjer.
- [P3] Upiti sa demo sajta stižu Vladanu na mejl.
- [P4] Nema plaćanja; „kupovina“ znači uređenu kuću i upit.
- [P5] Raspon cijene ide od 3% ispod do 7% iznad zbira izbora, zaokružen na 500 €, kao u odobrenom dizajnu.
- [P6] Rokovi čuvanja od 12 i 3 mjeseca su naš prijedlog.
- [P7] Osam kuća bez punog prikaza dobija fotografije spolja i osnovu, a fotografije enterijera samo ako budu na istom nivou realizma.
- [P8] Podatke firme mijenja Vladan ili neko od nas, pa administratorski ekran nije potreban.
- [P9] Asistentu treba nalog i mjesečni limit koje postavlja Vladan. Bez njih sajt radi, a dugme „Pitaj“ se ne prikazuje.
- [P10] Ime i domen „Ognjište“ nisu provjereni. Provjeravaju se prije objave.

## Razjašnjenja
