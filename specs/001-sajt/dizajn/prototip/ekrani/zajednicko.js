/* Zaglavlje, meni, podnožje i asistent: isti na svakom ekranu. */
{
  const VEZE = [['pocetna.html#kuce', 'Kuće'], ['panorama-100.html', 'Panorama 100 u 3D'], ['plac.html', 'Tvoj plac'], ['put.html', 'Put do useljenja']], ovdje = location.pathname.split('/').pop(), $ = (s, e = document) => e.querySelector(s)
  const veze = VEZE.map(([h, t]) => `<a href="${h}"${h.split('#')[0] === ovdje && !h.includes('#') ? ' aria-current="page"' : ''}>${t}</a>`).join('')
  const v = $('.vrh'); if (v) v.innerHTML = `<a class="znak" href="pocetna.html">Ognjište</a><nav aria-label="Glavni meni">${veze}<button data-pitaj>Pitaj</button></nav><button class="meni-d" aria-haspopup="dialog">Meni</button><a class="dugme malo" href="upit.html">Pošalji upit</a>`
  document.body.insertAdjacentHTML('beforeend', `<dialog class="meni" aria-label="Meni"><div><a class="znak" href="pocetna.html">Ognjište</a><button class="veza" data-z>Zatvori</button></div><nav>${veze}<a href="#" data-pitaj>Pitaj asistenta</a></nav><a class="dugme svijetlo" href="upit.html">Pošalji upit</a></dialog>
  <dialog class="asistent" aria-label="Asistent"><header><div><h2>Pitaj o kućama</h2><p>Asistent odgovara iz podataka sa sajta. Cijenu i rok potvrđuje čovjek.</p></div><button class="veza" data-z>Zatvori</button></header><div class="razgovor" aria-live="polite"><div class="predlozi"></div></div><form><input name="q" placeholder="Šta te zanima?" aria-label="Pitanje" autocomplete="off" maxlength="300"><button class="dugme svijetlo">Pitaj</button></form></dialog>`)
  const f = $('.podnozje'); if (f) f.innerHTML = `<a class="znak" href="pocetna.html">Ognjište</a><nav aria-label="Podnožje">${veze}<button data-pitaj>Pitaj asistenta</button><a href="upit.html">Upit</a></nav><p>Demo sajt. Ime, kuće, cijene i rokovi su primjer.</p>`
  const m = $('.meni'), a = $('.asistent'), r = $('.razgovor', a)
  const PRED = ['Šta je uključeno u ključ u ruke?', 'Koliko traje gradnja?', 'Šta moram da imam na placu?', 'Koja kuća ima tri spavaće sobe?']
  $('.predlozi', a).innerHTML = PRED.map(p => `<button>${p}</button>`).join('')
  /* U prototipu su odgovori unaprijed napisani iz podataka sa sajta; na pravom sajtu odgovara AI iz iste baze znanja. */
  const ODG = [
    [/uključen|ključ|siva faza/i, () => 'U ključ u ruke ulaze zidovi, krov i izolacija, prozori, fasada, terasa, struja, voda, grijanje, podovi, plafoni i kupatilo. Temelj i priključci se računaju po placu, a kuhinja i namještaj su uz doplatu. <a href="panorama-100.html#uredi">Vidi tabelu za Panoramu 100</a>'],
    [/traj|dugo|rok|kada/i, () => 'U primjeru je od potpisa do ključa 5 do 7 mjeseci. Sama montaža traje oko dvije sedmice, a najduže traju dozvola i završni radovi. Rok za tvoj plac potvrđuje firma. <a href="put.html">Vidi cio put</a>'],
    [/plac|dozvol|struj|vod/i, () => 'Treba ti plac na kome je gradnja dozvoljena, pristup za kamion i priključak za struju i vodu, ili plan kako da ih dobiješ. Ako nešto od toga nemaš, upiši to u upit. <a href="plac.html">Vidi kuću na fotografiji svog placa</a>'],
    [/spava|sob/i, q => { const n = /(\bčetiri|4)/i.test(q) ? 4 : /(\btri|3)/i.test(q) ? 3 : /(\bdvije|2)/i.test(q) ? 2 : /(jedn|1)/i.test(q) ? 1 : 3, k = KUCE.filter(x => x.sobe === n); return `${U.sobe(n)[0].toUpperCase() + U.sobe(n).slice(1)} imaju: ${k.map(x => `<a href="${kucaVeza(x.id)}">${x.ime}</a> (${x.m2} m²)`).join(', ')}.` }],
    [/koliko.*(košta|koš)|cijen/i, () => { const k = [...KUCE].sort((x, y) => x.kljuc - y.kljuc); return `Primjer cijena za ključ u ruke ide od ${U.eur(k[0].kljuc)} za ${k[0].ime} do ${U.eur(k.at(-1).kljuc)} za ${k.at(-1).ime}. Ne mogu da potvrdim konačnu cijenu, nju dobijaš u ponudi. <a href="pocetna.html#kuce">Vidi sve cijene</a>` }]]
  const pitaj = async q => {
    const o = document.createElement('p'), p = document.createElement('p'); p.className = 'q'; p.textContent = q; o.className = 'o ceka'; r.append(p, o); r.scrollTop = 1e6
    await new Promise(x => setTimeout(x, 700)); o.classList.remove('ceka'); if (/greška/i.test(q)) { o.classList.add('pukao'); o.textContent = 'Veza je prekinuta. Pitanje je ostalo upisano, pošalji ga ponovo.'; $('input', a).value = q; return }
    const n = ODG.find(([x]) => x.test(q)); o.innerHTML = n ? n[1](q) : 'To ne znam pouzdano, pa ne bih nagađao. Pošalji pitanje uz upit i odgovoriće ti čovjek. <a href="upit.html">Otvori upit</a>'; p.scrollIntoView({ block: 'start', behavior: 'smooth' }) }
  $('.predlozi', a).onclick = e => { const b = e.target.closest('button'); if (b) pitaj(b.textContent) }
  $('form', a).onsubmit = e => { e.preventDefault(); const i = e.target.q, q = i.value.trim(); if (!q) return i.focus(); i.value = ''; pitaj(q) }
  document.addEventListener('click', e => { const t = e.target; if (t.closest('.meni-d')) m.showModal(); if (t.closest('[data-pitaj]')) { e.preventDefault(); m.close(); a.showModal() } if (t.closest('[data-z]')) t.closest('dialog').close(); if (t === a) a.close(); if (t.closest('.meni a')) m.close() })
}
