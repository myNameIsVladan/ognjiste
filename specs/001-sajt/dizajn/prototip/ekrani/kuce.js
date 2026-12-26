/* Ponuda. id je naziv datoteka sa slikama, a kupac vidi ime i slug. Cijene su izmišljen primjer, u rasponu tržišta (siva 350–600, ključ u ruke 550–950 €/m²). */
window.KUCE = [
  { id: 'zora', slug: 'alpina-80', ime: 'Alpina 80', m2: 80, sobe: 2, tip: 'A-frame', siva: 43000, kljuc: 74000, duz: 10.4, sir: 7.9, opis: 'Krov ide do poda, a cijela prednja strana je u staklu.' },
  { id: 'rosa', slug: 'vikend-32', ime: 'Vikend 32', m2: 32, sobe: 1, tip: 'Vikendica', siva: 20500, kljuc: 34000, duz: 7.8, sir: 4.6, opis: 'Jedna soba, terasa i prozor uz krevet. Staje i na mali plac.' },
  { id: 'jutro', slug: 'moderna-54', ime: 'Moderna 54', m2: 54, sobe: 1, tip: 'Prizemna', siva: 30000, kljuc: 50500, duz: 10.2, sir: 6, opis: 'Kosi krov se diže prema suncu, pa dnevna soba dobija dva reda prozora.' },
  { id: 'prisoje', slug: 'klasik-74', ime: 'Klasik 74', m2: 74, sobe: 2, tip: 'Prizemna', siva: 39500, kljuc: 67000, duz: 11.6, sir: 7.2, opis: 'Bijela kuća sa dvovodnim krovom i drvetom oko ulaza.' },
  { id: 'podne', slug: 'klasik-80', ime: 'Klasik 80', m2: 80, sobe: 2, tip: 'Prizemna', siva: 41500, kljuc: 71000, duz: 10.8, sir: 8.2, opis: 'Klasična kuća: crijep, škure i trpeza na trijemu.' },
  { id: 'hlad', slug: 'moderna-58', ime: 'Moderna 58', m2: 58, sobe: 2, tip: 'Prizemna', siva: 32500, kljuc: 54500, duz: 10, sir: 6.2, opis: 'Ravan krov i pergola duž cijele terase, za ljeto napolju.' },
  { id: 'zavjetrina', slug: 'panorama-112', ime: 'Panorama 112', m2: 112, sobe: 3, tip: 'Prizemna', siva: 58500, kljuc: 99500, duz: 12, sir: 6.4, krila: '12 × 6,4 i 8,2 × 5,8 m', opis: 'Dva krila pod pravim uglom zaklanjaju dvorište od vjetra.' },
  { id: 'predah', slug: 'vikend-44', ime: 'Vikend 44', m2: 44, sobe: 1, tip: 'Vikendica', siva: 26000, kljuc: 43000, duz: 9.6, sir: 5.5, opis: 'Mala kuća za vikend, sa staklenim zabatom i natkrivenom terasom.' },
  { id: 'suton', slug: 'panorama-100', ime: 'Panorama 100', m2: 100, sobe: 2, tip: 'Prizemna', siva: 52000, kljuc: 89000, duz: 15, sir: 7.6, opis: 'Dnevna soba visoka do sljemena, peć u sredini i terasa sa dvije strane.' },
  { id: 'sumrak', slug: 'moderna-124', ime: 'Moderna 124', m2: 124, sobe: 3, tip: 'Prizemna', siva: 64500, kljuc: 110000, duz: 18, sir: 7.4, opis: 'Duga prizemna kuća: na jednom kraju dnevna soba, na drugom tri spavaće.' },
  { id: 'mjesecina', slug: 'panorama-136', ime: 'Panorama 136', m2: 136, sobe: 4, tip: 'Na sprat', siva: 71000, kljuc: 121000, duz: 10.8, sir: 7.8, opis: 'Dvije etaže iza jednog velikog stakla. Sprat je pod kosim krovom.' },
  { id: 'ponoc', slug: 'vila-160', ime: 'Vila 160', m2: 160, sobe: 4, tip: 'Na sprat', siva: 83000, kljuc: 142000, duz: 11.5, sir: 7.7, opis: 'Sprat u orahu prelazi preko prizemlja i natkriva ulaz.' }
]
window.U = {
  eur: n => String(n).replace(/\B(?=(\d{3})+$)/g, '.') + ' €',
  sobe: n => n === 1 ? '1 spavaća' : n < 5 ? n + ' spavaće' : n + ' spavaćih',
  kuca: n => { const d = n % 10, s = n % 100; return n + ' ' + (d === 1 && s !== 11 ? 'kuća' : d > 1 && d < 5 && (s < 12 || s > 14) ? 'kuće' : 'kuća') },
  tamna: h => { const c = [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4 }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2] < .22 }
}
/* Filteri: isti u oba pravca. javi(vidljive, stanje) dobija spisak poslije svake promjene. */
window.filteri = (forma, javi) => {
  const citaj = () => { const f = new FormData(forma); return { tip: f.get('tip'), sobe: +f.get('sobe'), m2: +f.get('m2'), cijena: +f.get('cijena'), faza: f.get('faza') || 'kljuc' } }
  const radi = e => {
    const s = citaj(), v = KUCE.filter(k => (!s.tip || k.tip === s.tip) && (!s.sobe || (s.sobe === 4 ? k.sobe >= 4 : k.sobe === s.sobe)) && k.m2 <= s.m2 && k[s.faza] <= s.cijena)
    forma.querySelector('[data-m2]').textContent = 'do ' + s.m2 + ' m²'; forma.querySelector('[data-cijena]').textContent = 'do ' + U.eur(s.cijena)
    for (const r of forma.querySelectorAll('input[type=range]')) r.style.setProperty('--p', (r.value - r.min) / (r.max - r.min) * 100 + '%')
    javi(v, s, e?.type === 'input' && e.target.type === 'range')
  }
  forma.addEventListener('input', radi); forma.addEventListener('submit', e => e.preventDefault()); forma.addEventListener('reset', () => setTimeout(radi)); radi()
}
window.FILTERI = `
<fieldset class="izbor"><legend>Tip</legend>${[['', 'Sve'], ['Prizemna', 'Prizemna'], ['Na sprat', 'Na sprat'], ['A-frame', 'A-frame'], ['Vikendica', 'Vikendica']].map(([v, t], i) => `<label><input type="radio" name="tip" value="${v}"${i ? '' : ' checked'}><span>${t}</span></label>`).join('')}</fieldset>
<fieldset class="izbor"><legend>Spavaće sobe</legend>${[[0, 'Sve'], [1, '1'], [2, '2'], [3, '3'], [4, '4']].map(([v, t], i) => `<label><input type="radio" name="sobe" value="${v}"${i ? '' : ' checked'}><span>${t}</span></label>`).join('')}</fieldset>
<label class="klizac"><span>Površina</span><output data-m2></output><input type="range" name="m2" min="32" max="160" step="2" value="160" aria-label="Najveća površina"></label>
<label class="klizac"><span>Cijena</span><output data-cijena></output><input type="range" name="cijena" min="20000" max="142000" step="1000" value="142000" aria-label="Najviša cijena"></label>`
window.FAZE = [ // šta ulazi u cijenu: [stavka, siva faza, ključ u ruke]
  ['Zidovi, krov i izolacija', 1, 1], ['Prozori i ulazna vrata', 1, 1], ['Fasada i terasa', 1, 1], ['Struja, voda i grijanje', 0, 1], ['Podovi, plafoni i unutrašnja vrata', 0, 1], ['Kupatilo sa sanitarijama', 0, 1], ['Temelj i priključci', 'po placu', 'po placu'], ['Kuhinja i namještaj', 0, 'uz doplatu']
]
/* Suton: sobe tačno iz modela. x i y su kote zidova u metrima (zapad i jug su minus); na snimku osnove 23,5 m je puna širina, a sredina je (-1.46, -1.04). */
window.SOBE = [
  { ime: 'Dnevna soba, trpeza i kuhinja', m2: 51, x: [-7.45, -.2], y: [-3.52, 3.52] }, { ime: 'Spavaća soba', m2: 12.7, x: [-.08, 3.72], y: [-3.52, -.18] }, { ime: 'Druga spavaća soba', m2: 11.3, x: [3.84, 7.22], y: [-3.52, -.18] },
  { ime: 'Hodnik', m2: 8, x: [-.08, 7.22], y: [-.06, 1.04] }, { ime: 'Kupatilo', m2: 6.8, x: [2.12, 5], y: [1.16, 3.52] }, { ime: 'Ulaz', m2: 4.9, x: [-.08, 2], y: [1.16, 3.52] }, { ime: 'Ostava', m2: 5, x: [5.12, 7.22], y: [1.16, 3.52] }
]
U.osnova = (x, y) => [50 + (x + 1.46) / 23.5 * 100, 50 - (y + 1.04) / 14.6875 * 100]
U.br = n => String(n).replace('.', ',')
