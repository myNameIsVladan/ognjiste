const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)], miran = matchMedia('(prefers-reduced-motion:reduce)').matches, uski = matchMedia('(max-width:760px)')
if (Izbor.daj().kuca !== 'suton') Izbor.stavi({ kuca: 'suton' })
const poz = $('#pozornica'), RED = ['spolja', 'presjek', 'osnova', 'unutra', 'uredi'], el = p => $('#p-' + (p === 'unutra' ? 'spolja' : p)); let sada = 'spolja', br = 1, kret = null

/* zid pređe preko ekrana: isti prelaz kao između kuća na početnoj */
function zid(a, b, smjer) {
  if (a === b) return
  kret?.finish(); const moj = ++br; b.style.zIndex = br; b.classList.add('vidi'); poz.classList.toggle('dugo', b.id !== 'p-spolja')
  const kraj = () => { if (moj === br) $$('.pogled').forEach(x => { x.classList.toggle('vidi', x === b); x.style.zIndex = '' }) }
  if (miran || uski.matches) return kraj()
  kret = b.animate([{ clipPath: smjer > 0 ? 'inset(0 0 0 100%)' : 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 760, easing: 'cubic-bezier(.77,0,.175,1)' }); kret.onfinish = () => { kret = null; kraj() }
}
const oznaci = p => { $$('.traka [data-idi]').forEach(b => b.setAttribute('aria-current', b.dataset.idi === p)); $('.vrh').classList.toggle('puna', p === 'uredi'); $('.vrh').classList.toggle('noc', p === 'unutra' || (p === 'spolja' && document.body.classList.contains('vece'))) }
async function idi(p, upisi = true) {
  if (p === sada) return
  const od = sada; sada = p; oznaci(p); if (upisi) history.replaceState(null, '', '#' + p); if (scrollY > 40) scrollTo({ top: 0, behavior: miran ? 'auto' : 'smooth' })
  zid(el(od), el(p), RED.indexOf(p) - RED.indexOf(od)); if (p === 'presjek') presjek.otvori(); if (p === 'uredi') slojeviKuce($('#boje'))
  if (p === 'unutra' || p === 'spolja') { while (!window.Scena) await new Promise(r => setTimeout(r, 50)); await Scena.spremna; if (sada === p) { if (p === 'unutra' && Scena.gdje() === 'spolja') Scena.udji(); if (p === 'spolja' && Scena.gdje() === 'unutra') Scena.izadji() } }
}
addEventListener('gdje', e => { document.body.classList.toggle('u-kuci', e.detail === 'unutra'); if (sada === 'spolja' || sada === 'unutra') { sada = e.detail; oznaci(sada) } })
document.addEventListener('click', e => { const b = e.target.closest('[data-idi]'); if (b) idi(b.dataset.idi) }); $('.ulaz').onclick = () => idi('unutra'); $('#napolje').onclick = () => idi('spolja')
$$('[data-zum]').forEach(b => b.onclick = () => window.Scena?.zumiraj(+b.dataset.zum)); $('#doba').addEventListener('input', () => setTimeout(() => oznaci(sada)))

/* niz slika na platnu: položaj klizača bira kadar */
class Niz {
  constructor(platno, n, ime, pun) { Object.assign(this, { platno, n, ime, pun, sl: [], f: n - 1, c: platno.getContext('2d') }); new ResizeObserver(() => this.crtaj()).observe(platno) }
  ucitaj() { return this.p ||= Promise.all(Array.from({ length: this.n }, (_, j) => { const i = this.n - 1 - j, m = new Image(); m.src = this.ime(i); return m.decode().then(() => { this.sl[i] = m; if (i === this.f) this.crtaj() }).catch(() => {}) })) }
  na(t) { this.f = Math.round(t * (this.n - 1)); this.crtaj() }
  okvir() { const W = this.platno.clientWidth, H = this.platno.clientHeight, m = this.sl[this.f], o = m ? m.width / m.height : 1.4, k = this.pun ? Math.max(W / o, H) : Math.min(W / o, H); return { x: (W - k * o) / 2, y: this.pun ? H - k : (H - k) / 2, w: k * o, h: k } }
  crtaj() {
    const m = this.sl[this.f], W = this.platno.clientWidth, H = this.platno.clientHeight; if (!m || !W) return
    const d = Math.min(2, devicePixelRatio), w = Math.round(W * d), h = Math.round(H * d); if (this.platno.width !== w) this.platno.width = w; if (this.platno.height !== h) this.platno.height = h
    const o = this.okvir(); this.c.clearRect(0, 0, w, h); this.c.drawImage(m, o.x * d, o.y * d, o.w * d, o.h * d)
  }
}

/* presjek: zid po slojevima i cijela kuća po dijelovima */
const SLOJ = [['fasada', 'Drvena fasada', '2,2 cm', 'Daske od ariša štite zid od kiše i sunca. Mogu da se mijenjaju jedna po jedna.'], ['letve', 'Vazdušni sloj', '5 cm', 'Letve drže fasadu i ostavljaju prostor kroz koji vlaga izlazi.'], ['folija', 'Folija za vjetar', '3 mm', 'Zaustavlja vjetar i vodu, a propušta paru iz kuće.'], ['vlakna', 'Drvena vlakna', '6 cm', 'Dodatna izolacija preko konstrukcije, da stubovi ne provode hladnoću.'], ['ram', 'Konstrukcija i vuna', '20 cm', 'Stubovi od smreke nose kuću. Između njih je drvena vuna, glavna izolacija.'], ['ploca', 'Nosiva ploča', '1,5 cm', 'Ukrućuje zid. Spojevi su zalijepljeni, pa kuća ne gubi topao vazduh.'], ['instalacije', 'Prostor za instalacije', '8 cm', 'Struja i voda idu ovuda, pa se nosiva ploča nigdje ne buši.'], ['gips', 'Unutrašnja obloga', '2,5 cm', 'Dvije ploče gipsa, spremne za boju. Drže policu i smiruju zvuk.']]
const DIO = [[0, 'Temelj i pod', 'prije montaže', 'Betonska ploča sa izolacijom i priključcima. Kuća se dovozi tek kad je beton spreman.'], [.38, 'Zidovi', '1. dan', 'Zidovi stižu gotovi, sa izolacijom iznutra, i dizalicom sjedaju na mjesto.'], [.6, 'Staklo i prozori', '2. dan', 'Stakleni zabat i prozori zatvaraju kuću.'], [1, 'Krov', '3. i 4. dan', 'Dvije krovne ploče i lim. Poslije toga kiša više ne zaustavlja radove.']]
const presjek = {
  sta: 'zid', i: 4, t: 1, otvoren: false,
  zid: new Niz($('#zid-s canvas'), 24, i => `slike/zid/${String(i).padStart(2, '0')}.webp`), kuca: new Niz($('#kuca-s canvas'), 25, i => `slike/skl/${String(i).padStart(2, '0')}.webp`, true),
  async otvori() { if (this.otvoren) return; this.otvoren = true; this.crtaj(); this.na(miran ? 1 : 0); await this.zid.ucitaj(); if (!miran && this.sta === 'zid') { await new Promise(r => setTimeout(r, 420)); this.kreni(1, 1300) } },
  na(t) { this.t = t; const p = $('#povuci'); p.value = t; p.style.setProperty('--p', t * 100 + '%'); this[this.sta].na(t); this.linija(); if (this.sta === 'kuca') { let j = 0; DIO.forEach((d, n) => { if (t >= d[0] - .02) j = n }); if (j !== this.i) { this.i = j; this.oznaci() } } },
  kreni(doo, ms) { const od = this.t, t0 = performance.now(), moj = this.k = {}; const f = t => { if (this.k !== moj) return; const p = Math.max(0, Math.min(1, (t - t0) / ms)), e = p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2; this.na(od + (doo - od) * e); if (p < 1) requestAnimationFrame(f) }; requestAnimationFrame(f) },
  oznaci() { $$('#slojevi button').forEach((b, j) => b.setAttribute('aria-pressed', j === this.i)); this.linija() },
  linija() { const c = $('.crta'), d = window.ZID?.[SLOJ[this.i]?.[0]]; c.hidden = this.sta !== 'zid' || this.t < .985 || !d || !this.zid.sl[23]; if (c.hidden) return; const o = this.zid.okvir(), x = o.x + d.vrh[0] / 100 * o.w, y = o.y + d.vrh[1] / 100 * o.h, v = uski.matches ? 26 : 64; Object.assign(c.style, { left: x + 'px', top: y - v + 'px', height: v + 'px' }); $('b', c).textContent = SLOJ[this.i][1] },
  crtaj() {
    const z = this.sta === 'zid'; $('#zid-s').classList.toggle('vidi', z); $('#kuca-s').classList.toggle('vidi', !z); $('#pov-t').textContent = z ? 'Rastavi zid' : 'Sastavi kuću'; $('#sl-n').textContent = z ? 'Osam slojeva, 46 cm' : 'Pod krovom za četiri dana'; $('#sl-p').textContent = z ? 'Od daske spolja do zida sobe. Dodirni sloj da vidiš čemu služi.' : 'Kuća stiže u dijelovima. Povuci klizač ili dodirni dio.'; $('.povlaci').style.color = z || uski.matches ? '' : 'var(--svjetlo)'
    $('#slojevi').innerHTML = (z ? SLOJ : DIO).map(s => `<button aria-pressed="false">${s[1]}<span>${s[2]}</span><p>${s[3]}</p></button>`).join(''); this.i = z ? 4 : 3; this.oznaci()
  }
}
$('#sta').addEventListener('change', async e => { presjek.k = null; presjek.sta = e.target.value; presjek.crtaj(); if (presjek.sta === 'zid') return presjek.na(1); presjek.na(miran ? 1 : 0); await presjek.kuca.ucitaj(); if (!miran && presjek.sta === 'kuca') presjek.kreni(1, 2600) })
$('#povuci').addEventListener('input', e => { presjek.k = null; presjek.na(+e.target.value) })
$('#slojevi').onclick = e => { const b = e.target.closest('button'); if (!b) return; const j = $$('#slojevi button').indexOf(b); if (presjek.sta === 'zid') { presjek.i = j; presjek.oznaci(); if (presjek.t < .98) presjek.kreni(1, 700) } else miran ? presjek.na(DIO[j][0]) : presjek.kreni(DIO[j][0], 900) }
new ResizeObserver(() => presjek.linija()).observe($('#zid-s'))

/* osnova */
{
  const c = $('#crtez'), l = $('#sobe'), p = $('#p-osnova'), ku = s => { const a = U.osnova(s.x[0], s.y[1]), b = U.osnova(s.x[1], s.y[0]); return `left:${a[0]}%;top:${a[1]}%;width:${b[0] - a[0]}%;height:${b[1] - a[1]}%` }
  const [a, t] = U.osnova(-7.5, 4.95), [b] = U.osnova(7.5, 0), [d, y0] = U.osnova(8.35, 3.8), [, y1] = U.osnova(0, -3.8)
  c.insertAdjacentHTML('beforeend', SOBE.map((s, i) => `<button class="soba" data-s="${i}" aria-label="${s.ime}, ${U.br(s.m2)} m²" style="${ku(s)}"></button>`).join('') + `<div class="kota x" style="left:${a}%;width:${b - a}%;top:${t}%"><span>15,0 m</span></div><div class="kota y" style="left:${d}%;top:${y0}%;height:${y1 - y0}%"><span>7,6 m</span></div>`)
  l.innerHTML = SOBE.map((s, i) => `<button data-s="${i}"><span>${s.ime}</span><b>${U.br(s.m2)} m²</b></button>`).join('') + '<p><span>Ukupno</span><span>99,7 m²</span></p>'
  const bira = i => $$('[data-s]', p).forEach(x => x.toggleAttribute('data-bira', x.dataset.s === i))
  p.addEventListener('pointerover', e => { if (e.pointerType === 'mouse') bira(e.target.closest('[data-s]')?.dataset.s) }); for (const g of ['click', 'focusin']) p.addEventListener(g, e => { const x = e.target.closest('[data-s]'); if (x) bira(x.dataset.s) })
}

/* uredi */
const dod = n => n ? (n > 0 ? '+' : '−') + U.eur(Math.abs(n)) : 'u cijeni'
const uzorak = (k, o) => `<label><input type="radio" name="${k}" value="${o[0]}"><i style="--u:url(slike/u/${k}_${o[0]}.webp)"></i><b>${o[1]}</b>${dod(o[2])}</label>`
$('#uredi').innerHTML = `<h2>Uredi kuću</h2><fieldset class="izbor krupno"><legend class="skriveno">Faza gradnje</legend><label><input type="radio" name="faza" value="siva"><span>Siva faza</span></label><label><input type="radio" name="faza" value="kljuc"><span>Ključ u ruke</span></label></fieldset>` +
  Object.entries(OPCIJE).map(([k, o]) => `<fieldset data-op="${k}"><legend>${o.ime}</legend><div class="uzorci">${o.od.map(x => uzorak(k, x)).join('')}</div></fieldset>`).join('') +
  `<fieldset><legend>Dodaci</legend>${DODACI.map(d => `<label class="kvadratic"><input type="checkbox" name="dodaci" value="${d[0]}"><span>${d[1]}</span><span class="sporedno">+${U.eur(d[2])}</span></label>`).join('')}</fieldset><div class="kraj"><p><b data-raspon></b>, <span data-faza></span></p><a class="dugme" href="upit.html">Pošalji ovu kuću</a><button type="button" class="veza" id="vrati">Vrati početni izgled</button></div>`
const pokaziPod = v => {
  const s = $('#soba-k'), m = `slike/pod_${v}.webp`; let i = $$('img', s).find(x => x.getAttribute('src') === m); if (!i) { i = new Image(); i.src = m; i.alt = ''; s.append(i) }
  i.decode().catch(() => {}).then(() => { $$('img', s).forEach(x => x.classList.toggle('tu', x === i)); s.classList.add('tu') })
}
const osvjezi = (i = Izbor.daj()) => {
  const f = $('#uredi'), j = i.faza === 'siva' ? 1 : 2; for (const k of ['faza', ...Object.keys(OPCIJE)]) f.elements[k].value = i[k]
  $$('[name=dodaci]', f).forEach(c => { c.checked = i.dodaci.includes(c.value) }); $('[data-op=pod]', f).hidden = i.faza === 'siva'; $('#faza').elements.f.value = i.faza
  $$('[data-raspon]').forEach(e => { e.textContent = Izbor.tekst(i) }); $$('[data-faza]').forEach(e => { e.textContent = i.faza === 'siva' ? 'siva faza, okvirno' : 'ključ u ruke, okvirno' })
  $('#stavke').innerHTML = FAZE.map(s => `<li class="${s[j] === 1 ? '' : 'nema'}"><span>${s[0]}</span><span>${s[j] === 1 ? 'uključeno' : s[j] || 'nije uključeno'}</span></li>`).join('')
  if (sada === 'uredi') slojeviKuce($('#boje'), i)
}
addEventListener('izbor', e => osvjezi(e.detail)); osvjezi()
$('#uredi').addEventListener('change', e => { const n = e.target.name; if (n === 'pod') pokaziPod(e.target.value); else if (n !== 'dodaci') $('#soba-k').classList.remove('tu'); Izbor.stavi({ [n]: n === 'dodaci' ? $$('[name=dodaci]:checked').map(c => c.value) : e.target.value }) })
$('#vrati').onclick = () => { $('#soba-k').classList.remove('tu'); Izbor.stavi({ ...Izbor.pocetni }) }
$('#faza').addEventListener('change', e => Izbor.stavi({ faza: e.target.value }))
const izAdrese = () => { const p = location.hash.slice(1); if (RED.includes(p)) idi(p, false) }; addEventListener('hashchange', izAdrese); izAdrese()
