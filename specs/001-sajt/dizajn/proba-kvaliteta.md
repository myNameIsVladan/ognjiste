# Proba kvaliteta: kuća Suton

Stanje: 25. 12. 2026. Verzije za računar i telefon su gotove, svaka sa 72 kadra, i enterijer je ispravljen. **Realizam odobren 25. 12. 2026.** (Vladan: „Jeste, nastavi“). Ostaje provjera na stvarnom telefonu.

## Šta je pokazala
- **Realizam je dostižan.** Kuća, enterijer i predio iz Blendera izgledaju kao fotografija, danju i uveče.
- **3D uživo bi bio slabiji od rendera.** Zato kupac na sajtu gleda prave rendere, a svaki nosi podatak o dubini. Iz dubine pregledač pravi međukadrove dok se kuća okreće, pa kretanje ostaje glatko.
- **Let kamere spolja kroz staklo je odbačen.** Slika se na velikom pomaku kida i izgleda vještački. Umjesto njega ide kratak stvaran pomak naprijed i pretapanje. Pravi snimljen ulazak može da se renderuje kasnije.

## Kako radi
| Dio | Rješenje |
|---|---|
| Spolja | krug od 72 kadra, na svakih 5°, dan i veče (računar 1600 × 900, telefon 900 × 1125); klizač miješa svjetlo između njih |
| Unutra | panorame 360° iz tri tačke: terasa, trpeza, ognjište |
| Motor | sopstveni WebGL2 kod, bez 3D biblioteke |
| Predio | isti predio danju i uveče; večernje nebo napravljeno iz dnevnog snimka |

## Šta ovo mijenja u konceptu
- **Dobitak:** fotografski izgled i na slabijem telefonu, malo koda, brzo prvo prikazivanje.
- **Cijena:** kamera ide putanjom koju smo snimili, uz zum. Slobodno letenje oko kuće nije moguće.
- **Konfigurator:** boja fasade, krova i poda traži poseban sloj iz rendera za svaki materijal. To se provjerava prije plana.
- **Osnova i presjek:** ostaju pravi 3D model, jer su to crteži, a ne fotografije.

## Izmjereno
- Kadar za računar (1600 × 900): 50–63 s. Kadar za telefon (900 × 1125): 37–44 s.
- Panorama 4096 × 2048: 8–13 min po dobu dana.
- Okretanje, sporo i brzo: 75 slika u sekundi bez zastoja (ranije oko 37). Mjereno na ovom računaru (GTX 1650), u Chrome-u bez prozora; stvarni telefon još nije mjeren.
- Klizač doba dana i prvi ulazak: po jedan do nekoliko zastoja od 60–150 ms dok se večernje slike i panorame prvi put šalju na grafičku.
- Ulazak 2,3 s, prelaz između tačaka 1,2–1,5 s, izlazak 2,6 s.
- Prva slika: 0,5–0,65 s u već pokrenutom pregledaču, 2–3 s pri potpuno hladnom startu pregledača. Obična slika kuće se iscrtava prije pokretanja 3D prikaza.
- Preuzimanje, računar: 5 MB prije dodira, 18 MB spolja sve, oko 20 MB sa enterijerom.
- Preuzimanje, telefon: 3,4 MB prije dodira, 14,3 MB spolja sve, 16,9 MB sa enterijerom. Prije dodira se uzima samo prednja polovina kruga.
- Telefon (širina 390 px, na ovom računaru): 75 slika u sekundi, bez zastoja pri okretanju; klizač i ulazak najviše 53 ms.
- Panorama za jednu tačku (dan, veče, dubina): oko 1,1 MB; za sve tri 3,2 MB.
- Računar nema dovoljno memorije za dva Blendera odjednom: dok traje render, ne pokretati drugi.

## Pravila za modelovanje (naučeno iz panorama)
- Dvije površine ne smiju ležati u istoj ravni: render ih crta crno. Nađeno na kauču i peći, ispravljeno 24. 12.; sitni kvadrati na uglovima prozorskih okvira ostaju za konačni model.
- Zid mora da ide do plafona. Procjep u uglu se vidi kao crn trougao. Ispravljeno 24. 12.
- Svaku panoramu provjeriti na potpuno crne tačke prije ubacivanja na sajt.

## Kako je postignuta glatkoća
- Na grafičku ide najviše jedna slika po sličici ekrana, i to samo doba dana koje se vidi.
- Što se kuća brže okreće, koriste se ređi kadrovi (5°, 10°, 20°); kad stane, slika sjedne na najbliži pravi render.
- Mjesta gdje se dubina rasteže preuzimaju boju iz susjednog kadra. Zato oko krova više nema tragova.
- Provjera: `prototip/mjeri.mjs` (računar i telefon), `prototip/pocetak.mjs` (prva slika).

## Otvoreno
- [x] ponovljene panorame trpeze i ognjišta sa ispravljenim modelom: nema crnih mrlja ni procjepa
- [x] glatkoća okretanja na računaru sa svim kadrovima
- [x] 72 kadra za telefon: široke trake pored kuće su nestale; na međupoložajima ostaje blago razmazana trava, i to samo u pokretu
- [ ] sitni ostaci oko četinara na međupoložajima; vide se samo u pokretu, na zaustavljenoj slici ih nema
- [x] oštrina panorama 4096 px: dobra na 1440 px širine; za 4K ekrane u konačnoj verziji 6144 px
- [x] ulazak, kretanje po tačkama, veče unutra i izlazak na računaru
- [x] veličina za telefon: početak 3,4 MB (cilj je bio do 4 MB); ostalo se preuzima tek kad posjetilac krene da okreće
- [ ] provjera na stvarnom telefonu
