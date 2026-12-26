/* Izbor kupca: kuća, boje, faza i dodaci. Isti podatak čitaju stranica kuće, upit, plac i PDF. Cijene su primjer. */
window.OPCIJE = {
  fasada: { ime: 'Fasada', od: [['topla', 'Topli ariš', 0], ['siva', 'Sivi ariš', 0], ['ugalj', 'Crni ariš', 2400], ['krec', 'Bijeli malter', -1800]] },
  krov: { ime: 'Krov', od: [['crni', 'Antracit', 0], ['siva', 'Svijetlosiv', 0], ['rdja', 'Boja rđe', 900]] },
  stolarija: { ime: 'Prozori', od: [['crna', 'Antracit', 0], ['bijela', 'Bijela', -600], ['hrast', 'Tamni hrast', 3200]] },
  pod: { ime: 'Pod', od: [['hrast', 'Hrast', 0], ['orah', 'Orah', 1900], ['siv', 'Sivi hrast', 400]] }
}
window.DODACI = [['solar', 'Solarni paneli 5 kW', 5800], ['pumpa', 'Toplotna pumpa', 6200], ['zaluzine', 'Spoljne žaluzine', 3400], ['terasa', 'Još 20 m² terase', 2900]]
window.Izbor = {
  pocetni: { kuca: 'suton', faza: 'kljuc', fasada: 'topla', krov: 'crni', stolarija: 'crna', pod: 'hrast', dodaci: [] },
  daj() { try { return { ...this.pocetni, ...JSON.parse(sessionStorage.izbor || '{}') } } catch { return { ...this.pocetni } } },
  stavi(d) { const n = { ...this.daj(), ...d }; try { sessionStorage.izbor = JSON.stringify(n) } catch {} dispatchEvent(new CustomEvent('izbor', { detail: n })); return n },
  kuca(i = this.daj()) { return KUCE.find(k => k.id === i.kuca) || KUCE[8] },
  uredjena: i => i.kuca === 'suton',
  zbir(i = this.daj()) { let z = this.kuca(i)[i.faza]; if (this.uredjena(i)) { for (const k in OPCIJE) if (k !== 'pod' || i.faza === 'kljuc') z += OPCIJE[k].od.find(o => o[0] === i[k])[2]; for (const d of DODACI) if (i.dodaci.includes(d[0])) z += d[2] } return z },
  /* raspon, jer konačna cijena zavisi od placa: 3% niže do 7% više, na 500 € */
  raspon(i = this.daj()) { const z = this.zbir(i), o = x => Math.round(x / 500) * 500; return [o(z * .97), o(z * 1.07)] },
  tekst(i = this.daj()) { const [a, b] = this.raspon(i); return U.eur(a).replace(' €', '') + ' do ' + U.eur(b) },
  spisak(i = this.daj()) { const k = this.kuca(i), s = [['Kuća', `${k.ime}, ${k.m2} m²`], ['Faza', i.faza === 'siva' ? 'Siva faza' : 'Ključ u ruke']]; if (this.uredjena(i)) { for (const o in OPCIJE) if (o !== 'pod' || i.faza === 'kljuc') s.push([OPCIJE[o].ime, OPCIJE[o].od.find(x => x[0] === i[o])[1]]); if (i.dodaci.length) s.push(['Dodaci', DODACI.filter(d => i.dodaci.includes(d[0])).map(d => d[1]).join(', ')]) } return s }
}
/* Kuća u izabranim bojama: ista fotografija, a svaki materijal je svoj sloj sa maskom iz istog rendera. */
window.slojeviKuce = (el, i = Izbor.daj()) => {
  if (!el.firstChild) el.innerHTML = '<img class="osn" src="../pravci/slike/l/suton.webp" alt="" draggable="false">' + ['fasada', 'krov', 'stolarija'].map(k => `<div class="boja" data-k="${k}"></div>`).join('')
  for (const d of el.querySelectorAll('.boja')) { const k = d.dataset.k, v = i[k], prvi = OPCIJE[k].od[0][0]; if (d.dataset.v === v) continue; d.dataset.v = v; const st = [...d.children]
    if (v === prvi) { st.forEach(x => { x.classList.remove('tu'); setTimeout(() => x.remove(), 460) }); continue }
    const n = new Image(); n.src = `slike/${k}_${v}.webp`; n.alt = ''; n.draggable = false; n.decode().catch(() => {}).then(() => { if (d.dataset.v !== v) return; d.append(n); n.getBoundingClientRect(); n.classList.add('tu'); setTimeout(() => st.forEach(x => x.remove()), 460) }) }
}
/* Kartica kuće: ista na početnoj, na stranici kuće i svuda gdje se nudi još kuća. */
window.KARTA = (k, faza = 'kljuc') => `<a class="karta" href="${kucaVeza(k.id)}" data-id="${k.id}" style="view-transition-name:k-${k.id}"><img src="../pravci/slike/p/${k.id}-s.webp" width="960" height="640" alt="Kuća ${k.ime}" loading="lazy"><div><h3>${k.ime}</h3><b>${U.eur(k[faza])}</b><span>${k.m2} m², ${U.sobe(k.sobe)}, ${k.tip === 'Na sprat' ? 'na sprat' : k.tip === 'A-frame' ? 'A-frame' : k.tip.toLowerCase()}</span><span>${faza === 'siva' ? 'siva faza' : 'ključ u ruke'}</span></div></a>`
/* tri kuće najbliže po površini */
window.slicne = id => { const k = KUCE.find(x => x.id === id); return KUCE.filter(x => x !== k).sort((a, b) => Math.abs(a.m2 - k.m2) - Math.abs(b.m2 - k.m2)).slice(0, 3).sort((a, b) => a.m2 - b.m2) }
window.kucaVeza = id => id === 'suton' ? 'panorama-100.html' : 'kuca.html?id=' + KUCE.find(k => k.id === id).slug
