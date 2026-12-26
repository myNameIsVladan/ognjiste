# Istraživanje: 001-sajt

> Provjereno 2026-12-26. Verzije su iz npm registra, a cijene sa zvaničnih stranica.

## 1. Kako prikazati kuću
- **Odluka:** renderi sa dubinom i sopstveni WebGL2 motor.
- **Razlog:** `dizajn/proba-kvaliteta.md`: realizam odobren, okretanje 75 slika u sekundi na ovom računaru, 3,4 MB prije dodira na telefonu. Motor ima oko 12 KB.
- **Odbačeno:** three.js 0.188 sa React Three Fiber 9.8. Model uživo je bio slabiji od rendera, a kod višestruko veći.
- **Granica rješenja:** kamera ide snimljenim krugom, uz zum. Slobodno letenje ne postoji, a spec ga i ne traži.
- **Nije potvrđeno:** brzina na stvarnom telefonu.

## 2. Boje pri okretanju
- **Odluka:** iz istog rendera snimiti svjetlo bez boje, koordinate uzorka i masku materijala, pa boju složiti u pregledaču. Prvo proba na 8 kadrova.
- **Računica za odbačeno rješenje:** 7 dodatnih boja (3 fasade, 2 krova, 2 prozora) × 72 kadra × dva uređaja × dan i veče je oko 27 h po okruženju; samo dan oko 13 h.
- **Mjerilo za prolaz:** složena slika pored pravog rendera iste boje; Vladan ne vidi razliku na telefonu, a prosječno odstupanje boje materijala je ispod 3 (ΔE).
- **Bijeli malter** ima drugačiju površinu od dasaka, pa je najteži slučaj i ide prvi u probu.

## 3. Okruženja
- **Odluka:** svako okruženje ima svoj krug rendera, jer se mijenja i svjetlo na kući. Livada iz probe ostaje početno okruženje Panorame 100.
- **Odbačeno:** ista kuća preko druge pozadine. To je ono što je Vladan odbio na prekidaču za doba dana.
- **Izvor predjela:** snimci neba i predjela sa Poly Haven (CC0). Postupak spajanja terena sa snimkom je dokazan na slikama ponude (`izrada`: `mjesta.py`).

## 4. Okvir sajta
- **Odluka:** Astro 7.5.3, `@astrojs/node` 11.2.2, TypeScript 6.0.3 (`@astrojs/check` 0.9.12 traži TypeScript 5 ili 6).
- **Razlog:** isti izbor već radi na druga dva Vladanova demoa, pa su objava i održavanje isti.
- **Odbačeno:** Next.js 16.5 sa Reactom 19.3.

## 5. Hosting
- **Odluka:** postojeći Hostinger server, kontejner iza Caddy-ja.
- **Razlog:** bez novog troška. Vercel Hobby je samo za lične, nekomercijalne projekte ([izvor](https://vercel.com/docs/plans/hobby)).
- **Odbačeno za slike:** Cloudflare R2. Besplatnih 10 GB i besplatan prenos bi bili dovoljni ([izvor](https://developers.cloudflare.com/r2/pricing/)), ali uvodi nov nalog. Ostaje rezerva ako disk ili prenos na serveru ne budu dovoljni.
- **Treba provjeriti prije objave:** slobodan disk na serveru.

## 6. Upit
- **Odluka:** red na disku, slanje kroz Resend, brisanje poslije potvrde, ponavljanje na 5 minuta. Bez zadatka za kupca: skriveno polje, najkraće vrijeme popunjavanja i ograničenje po adresi.
- **Odbačeno:** Supabase. Za demo bi čuvao lične podatke bez potrebe.

## 7. Asistent
- **Odluka:** Claude Haiku 5.5 (`claude-haiku-5-5`), odgovor u zadatom obliku, cijela baza znanja u uputstvu.
- **Cijena:** 0,10 $ ulaz i 0,50 $ izlaz na milion tokena do 100.000 tokena po pitanju; čitanje iz keša 0,01 $, upis u keš 0,125 $ ([izvor](https://platform.claude.com/docs/en/models/haiku-5-5/overview)).
- **Računica:** baza od oko 10.000 tokena i odgovor do 400 tokena je najviše oko 0,15 centi po pitanju. Limit od 0,20 $ dnevno znači preko 100 pitanja.
- **Rezerva:** Claude Sonnet 5.6 (2 $ / 10 $), oko dvadeset puta skuplji, uz isti dnevni limit.
- **Pri gradnji provjeriti:** oblik odgovora po šemi se na modelima 5.5 razlikuje od novijih.

## 8. PDF i dijeljenje
- **Odluka:** jsPDF 4.2.1 na uređaju, sa ugrađenim pismom Instrument Sans zbog č, ć, š, ž i đ.
- **WhatsApp i Viber:** gotova poruka kroz vezu za dijeljenje. Slika i PDF se ne mogu priložiti kroz takvu vezu, pa poruka nosi izbore i vezu ka kući.
- **Pri gradnji provjeriti:** Viber na iPhoneu i na računaru.
