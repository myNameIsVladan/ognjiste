/* Okretanje i obilazak iz probe, vezani za poglede na stranici kuće: Scena.udji(), Scena.izadji(), Scena.zumiraj(), događaj „gdje“. */
import { Motor, osa, v3 } from '../proba/motor.js'
const $ = s => document.querySelector(s), M = '../proba/mediji/', POD = .36
const scena = $('#scena'), platno = $('canvas'), klizac = $('#doba'), izlaz = $('#doba-t'), ulaz = $('.ulaz'), stanje = $('.stanje'), uputa = $('.uputa')
const mirno = matchMedia('(prefers-reduced-motion: reduce)'), stezi = (x, a, b) => Math.min(b, Math.max(a, x)), glatko = (a, b, x) => { x = stezi((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x) }
const lako = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2
performance.mark('modul'); const popisP = fetch(M + 'popis.json').then(r => r.json())
// prvo se iscrta obična slika kuće, pa se tek onda pokreće grafička kartica (to zna da potraje)
await Promise.race([$('.prva').decode().catch(() => {}), new Promise(r => setTimeout(r, 1500))]); await new Promise(r => { requestAnimationFrame(() => requestAnimationFrame(r)); setTimeout(r, 200) })
let motor; try { motor = new Motor(platno); performance.mark('motor') } catch (e) { $('.greska').hidden = false; throw e }

const popis = await popisP
const uspravno = platno.clientWidth / platno.clientHeight < .8 && popis.telefon.kadrovi.length > 5
const K = uspravno ? popis.telefon : popis.racunar, S = uspravno ? '_m' : '', tan = [18 / K.mm, 18 / K.mm / K.omjer]
const oko = u => { const a = (212 + u) * Math.PI / 180, p = [K.c[0] + K.R * Math.cos(a), K.c[1] + K.R * Math.sin(a), K.z]; return { poz: p, osa: osa(v3.minus([K.c[0], K.c[1], K.cilj], p)) } }

// ---------- snimci: preuzimanje redom od pogleda, dekodiranje tek kad zatrebaju, na grafičkoj samo najbliži ----------
const dohvati = async (u, jos = 2) => { try { const r = await fetch(M + u); if (!r.ok) throw new Error(u); return await r.blob() } catch (e) { if (!jos) throw e; await new Promise(r => setTimeout(r, 800)); return dohvati(u, jos - 1) } }
const krug = K.kadrovi.map(i => ({ i, u: i / K.n * 360, ...oko(i / K.n * 360), tan, C: K.C, R: K.Rd, bliz: K.bliz, niz: 8, red: 0, sl: {} }))
const nivoi = [1, 2, 4].filter(k => k * 360 / K.n <= 20).map(k => krug.filter((_, i) => i % k === 0))   // brže okretanje = ređi kadrovi
const sobe = {
  terasa: { ime: 'Terasa', poz: [-8.9, -2.6, POD + 1.5], gleda: [-1.5, -.2, 1.55], uspravno: [-1.5, -.65, 1.55] },
  trpeza: { ime: 'Trpeza', poz: [-4.6, .25, POD + 1.5], gleda: [-1.6, .2, 1.4], uspravno: [-1.7, -.53, 1.35] },
  ognjiste: { ime: 'Ognjište', poz: [-2.45, -3.05, POD + 1.5], gleda: [-.73, -.59, 1.45], uspravno: [-.26, -1, 1.4] },
}
for (const k in sobe) Object.assign(sobe[k], { k, pano: true, osa: osa([0, 1, 0]), C: popis.C || 1024, R: popis.R || 512, bliz: .35, niz: 16, ima: !!popis.pano[k], red: 0, sl: {} })
const imeF = s => s.pano ? `p_${s.k}` : `k${S}_${String(s.i).padStart(3, '0')}`
const DAT = { dan: '_d', vece: '_v', dub: '_z' }, dio = (s, n) => (s.pl ||= {})[n] ||= dohvati(imeF(s) + DAT[n] + '.webp').catch(e => { s.pl[n] = null; throw e })
const preuzmi = (s, oba) => Promise.all(slojevi(oba).map(n => dio(s, n)))
// Na grafičku ide najviše jedna slika po sličici ekrana (najskorije tražena prva), da okretanje ne zastajkuje.
let sat = 0; const cekaju = []
const mjesto = s => new Promise(r => cekaju.push({ s, r }))
function pustiJednu() { if (!cekaju.length) return; let n = 0; for (let i = 1; i < cekaju.length; i++) if (cekaju[i].s.red > cekaju[n].s.red) n = i; cekaju.splice(n, 1)[0].r() }
const sloj = (s, n) => s.sl[n] ||= (async () => {
  try {
    const m = await createImageBitmap(await dio(s, n), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })
    await mjesto(s); s[n] = motor[n === 'dub' ? 'dubina' : 'slika'](m); m.close(); pocisti(); osvjezi()
  } catch (e) { s.sl[n] = null; throw e }
})()
const obaDoba = () => doba !== dobaCilj || (doba > .001 && doba < .999)
const slojevi = oba => oba || obaDoba() ? ['dub', 'dan', 'vece'] : ['dub', doba < .5 ? 'dan' : 'vece']       // samo doba dana koje se vidi
const spremi = (s, oba) => { s.red = ++sat; return Promise.all(slojevi(oba).map(n => sloj(s, n))) }
const zovi = (s, oba) => { spremi(s, oba).catch(() => {}) }
const gotov = s => !!s.dub && (doba <= .001 ? !!s.dan : doba >= .999 ? !!s.vece : !!(s.dan && s.vece))
function pocisti() {
  const max = uspravno ? 10 : 22, l = krug.filter(s => s.dub || s.dan || s.vece).sort((a, b) => b.red - a.red)
  for (const s of l.slice(max)) if (Object.keys(s.sl).every(n => s[n])) { for (const n in DAT) { motor.brisi(s[n]); s[n] = null } s.sl = {} }
}

// ---------- stanje ----------
let ugao = 0, brzina = 0, cilj = null, doba = 0, dobaCilj = 0, zum = 1, gdje = 'spolja', soba = null, put = null, yaw = 0, pitch = 0, treba = true, hvat = null
const osvjezi = () => { treba = true }
const krugD = (a, b) => ((a - b) % 360 + 540) % 360 - 180
function susjedi(u, l = krug) {
  u = ((u % 360) + 360) % 360; let a = l.length - 1
  for (let i = 0; i < l.length; i++) if (l[i].u <= u + 1e-6) a = i
  if (l[0].u > u) a = l.length - 1
  const A = l[a], B = l[(a + 1) % l.length], raz = ((B.u - A.u) % 360 + 360) % 360 || 360
  return { A, B, f: ((u - A.u) % 360 + 360) % 360 / raz, raz }
}
const najblizi = u => krug.reduce((a, b) => Math.abs(krugD(b.u, u)) < Math.abs(krugD(a.u, u)) ? b : a)
const pravac = (y, p) => [Math.sin(y) * Math.cos(p), Math.cos(y) * Math.cos(p), Math.sin(p)]

function kamera(poz, os, unutra) {
  const a = platno.clientWidth / platno.clientHeight; let tx, ty, py = 0
  if (unutra) { ty = a < 1 ? .86 : .60; tx = ty * a; if (tx > 1.15) { tx = 1.15; ty = tx / a } }
  else if (a >= K.omjer) { tx = tan[0] / zum; ty = tx / a }
  else if (!uspravno) { ty = tan[1] / zum; tx = ty * a }
  else { tx = tan[0] / zum; ty = tx / a; const donja = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--donja')) || 0; py = -(-1 + 2 * (donja - 34) / platno.clientHeight + tan[1] / ty) * (1 / zum ** 2) }
  return { poz, osa: os, tx, ty, py }
}
const vrhNeba = (k, s) => { if (s.pano) return 1; const d = v3.plus(s.osa.f, s.osa.g, s.tan[1] * .995), z = v3.tacka(d, k.osa.f); return z <= 0 ? 1 : stezi(.5 + .5 * (v3.tacka(d, k.osa.g) / (z * k.ty) - k.py), .2, 1) }

let zadnja = 0, prikaz = [], prosli = 0, tempo = 0
function slicica(ms) {
  requestAnimationFrame(slicica)
  const dt = Math.min(.05, (ms - zadnja) / 1000 || .016); zadnja = ms
  pustiJednu()
  if (doba !== dobaCilj && prikaz.some(s => !s.dan || !s.vece)) prikaz.forEach(s => zovi(s, true))       // prvo oba doba dana, pa tek onda prelaz
  else if (Math.abs(dobaCilj - doba) > .0005) { doba += (dobaCilj - doba) * (1 - Math.exp(-dt * 9)); treba = true } else if (doba !== dobaCilj) { doba = dobaCilj; treba = true }
  if (window.__ugao != null && gdje === 'spolja') { ugao = window.__ugao; brzina = 0; treba = true }   // samo za provjeru: zamrzni ugao
  else if (gdje === 'spolja' && !hvat && !put) {
    if (Math.abs(brzina) > 1.5) { ugao += brzina * dt; brzina *= Math.exp(-dt * 3.2); treba = true; cilj = null }
    else { // smiri se na najbližem snimku, gdje je slika potpuno oštra
      brzina = 0; const c = cilj ?? (cilj = najblizi(ugao).u), d = krugD(c, ugao); if (Math.abs(d) > .004) { ugao += d * (1 - Math.exp(-dt * 7)); treba = true } else if (d) { ugao = c; treba = true }
    }
  }
  if (put) { put.p = window.__p ?? Math.min(1, put.p + dt / put.t); treba = true }
  tempo += (krugD(ugao, prosli) / dt - tempo) * (1 - Math.exp(-dt * 12)); prosli = ugao
  if (!treba) return
  treba = false
  const gust = Math.min(devicePixelRatio || 1, 2, 1920 / platno.clientWidth); motor.velicina(Math.round(platno.clientWidth * gust), Math.round(platno.clientHeight * gust))   // snimci nemaju više detalja od ovoga
  let k, kB, A, B = null, f = 0
  if (put) {
    // kratak stvaran pomak sa svake strane i pretapanje u sredini: dubina ostaje tačna, ništa se ne razvlači
    const p = put.p, a = put.od, b = put.dok, o = lako(p), D = v3.minus(b.kam.poz, a.kam.poz), pom = Math.min(.9, .2 * Math.hypot(...D)) / Math.hypot(...D)
    const os = osa(v3.norm(v3.mix(a.kam.osa.f, b.kam.osa.f, a.s.pano && b.s.pano ? o : p))), za = 1 + .16 * p * p, zb = 1 - .16 * (1 - p) ** 2
    k = { poz: v3.plus(a.kam.poz, D, pom * p * p * 1.6), osa: a.s.pano ? os : a.kam.osa, tx: a.kam.tx / za, ty: a.kam.ty / za, py: a.kam.py }
    kB = { poz: v3.plus(b.kam.poz, D, -pom * (1 - p) ** 2), osa: b.s.pano ? os : b.kam.osa, tx: b.kam.tx / zb, ty: b.kam.ty / zb, py: b.kam.py }
    A = a.s; B = b.s; f = glatko(put.m[0], put.m[1], p)
    if (put.p >= 1) { const z = put.kraj; put = null; z(); treba = true }
  } else if (gdje === 'unutra') { k = kamera(soba.poz, osa(pravac(yaw, pitch)), true); A = soba }
  else {
    const v = Math.abs(tempo) * 5 / (360 / K.n), zelja = Math.min(nivoi.length - 1, v < 55 ? 0 : v < 120 ? 1 : 2), l = nivoi[zelja], s = susjedi(ugao, l), i = l.indexOf(s.A), n = l.length
    if (doba === dobaCilj || Math.abs(tempo) > 2) for (const d of tempo > 2 ? [3, 2] : tempo < -2 ? [-2, -1] : [-2, 3, -1, 2]) zovi(l[(i + d + n) % n])     // unaprijed, u smjeru kretanja
    zovi(s.B); zovi(s.A)
    let p = null; for (const q of [zelja, ...nivoi.keys()]) { const x = susjedi(ugao, nivoi[q]); if (x.raz < 25 && gotov(x.A) && (x.f < .002 || gotov(x.B))) { p = x; break } }
    if (p) { const o = oko(ugao); k = kamera(o.poz, o.osa); A = p.A; B = p.B; f = p.f; if (f < .002) B = null; else if (f > .998) { A = B; B = null } }
    else { const x = krug.filter(gotov).sort((x, y) => Math.abs(krugD(x.u, ugao)) - Math.abs(krugD(y.u, ugao)))[0]; if (!x) return; A = x; k = kamera(x.poz, x.osa) }
  }
  prikaz = B ? [A, B] : [A]
  if (gotov(A)) motor.crtaj(k, A, B && gotov(B) ? B : null, f, doba, vrhNeba(k, A), kB)
  tacke(k)
  window.__stanje = { ugao, f, doba, gdje, soba: soba?.k, put: !!put, A: imeF(A), B: B && imeF(B), spremno: krug.filter(s => s.pl?.dub).length }
}

// ---------- tačke na podu ----------
const dugmad = {}
for (const k in sobe) if (sobe[k].ima) { const b = document.createElement('button'); b.className = 'tacka'; b.hidden = true; b.innerHTML = `<i></i><b>${sobe[k].ime}</b>`; b.onclick = () => predji(sobe[k]); scena.append(b); dugmad[k] = b }
function tacke(k) {
  for (const n in dugmad) {
    const b = dugmad[n], s = sobe[n]
    if (gdje !== 'unutra' || put || s === soba) { b.hidden = true; continue }
    const d = v3.minus([s.poz[0], s.poz[1], POD + .02], k.poz), z = v3.tacka(d, k.osa.f), x = v3.tacka(d, k.osa.d) / (z * k.tx), y = v3.tacka(d, k.osa.g) / (z * k.ty)
    const W = platno.clientWidth, H = platno.clientHeight, py = stezi((.5 - y / 2) * H, 90, H - (W < 760 ? 150 : 170))
    b.hidden = z < .2 || Math.abs(x) > .96; b.style.transform = `translate(${stezi((.5 + x / 2) * W, 48, W - 48)}px,${py}px) translate(-50%,-12px)`
  }
}

// ---------- kretanje ----------
const smjer = s => { const d = v3.norm(v3.minus(platno.clientWidth < platno.clientHeight && s.uspravno || s.gleda, s.poz)); return [Math.atan2(d[0], d[1]), Math.asin(d[2])] }
const kreni = (od, dok, t, m) => new Promise(r => { put = { od, dok, t: mirno.matches ? .01 : t, m, p: 0, kraj: r }; osvjezi() })
let zauzeto = false
async function zauzmi(f) { if (zauzeto) return; zauzeto = true; ulaz.disabled = true; try { await f() } finally { zauzeto = false; ulaz.disabled = false; osvjezi() } }
const naPocetak = async () => { cilj = 0; brzina = 0; if (Math.abs(krugD(0, ugao)) > 1) { const p = performance.now(); while (Math.abs(krugD(0, ugao)) > .5 && performance.now() - p < 2600) await new Promise(r => setTimeout(r, 30)) } ugao = 0 }
const oznaci = () => { document.body.classList.toggle('unutra', gdje === 'unutra'); stanje.textContent = gdje === 'unutra' ? soba.ime : ''; dispatchEvent(new CustomEvent('gdje', { detail: gdje })); platno.setAttribute('aria-label', gdje === 'unutra' ? `${soba.ime}. Povuci da pogledaš okolo.` : 'Kuća Panorama 100. Povuci da je obiđeš.') }
const udji = () => zauzmi(async () => {
  uputa.classList.add('nema')
  const s = sobe.terasa; await Promise.all([spremi(s), naPocetak()]); const a = krug[0]; await spremi(a); const [y, p] = smjer(s), k0 = kamera(a.poz, a.osa)
  gdje = 'prelaz'; await kreni({ s: a, kam: k0 }, { s, kam: kamera(s.poz, osa(pravac(y, p)), true) }, 1.5, [.28, .72]); soba = s; yaw = y; pitch = p; gdje = 'unutra'; oznaci()
  if (sobe.trpeza.ima) zovi(sobe.trpeza); if (sobe.ognjiste.ima) preuzmi(sobe.ognjiste).catch(() => {})
})
const uSobu = async s => { await spremi(s); const [y, p] = smjer(s); await kreni({ s: soba, kam: kamera(soba.poz, osa(pravac(yaw, pitch)), true) }, { s, kam: kamera(s.poz, osa(pravac(y, p)), true) }, 1.15, [.25, .75]); soba = s; yaw = y; pitch = p; oznaci() }
const predji = s => zauzmi(() => uSobu(s))
const izadji = () => zauzmi(async () => {
  if (soba !== sobe.terasa) await uSobu(sobe.terasa)
  const a = krug[0]; await spremi(a); ugao = 0; zum = 1; await kreni({ s: soba, kam: kamera(soba.poz, osa(pravac(yaw, pitch)), true) }, { s: a, kam: kamera(a.poz, a.osa) }, 1.4, [.28, .72]); gdje = 'spolja'; soba = null; cilj = 0; oznaci()
})
ulaz.addEventListener('pointerenter', () => { if (gdje === 'spolja' && sobe.terasa.ima) zovi(sobe.terasa) })
window.Scena = { udji, izadji, gdje: () => gdje, zumiraj: d => { zum = stezi(zum + d, 1, 1.7); osvjezi() }, spremna: new Promise(r => { window.__spremna = r }) }

// ---------- ulaz: miš, dodir, točkić, tastatura ----------
const prsti = new Map(); let razmak = 0
scena.addEventListener('pointerdown', e => { if (put || zauzeto || e.target.closest('button')) return; prsti.set(e.pointerId, [e.clientX, e.clientY]); scena.setPointerCapture(e.pointerId); hvat = { x: e.clientX, y: e.clientY, t: e.timeStamp }; brzina = 0; cilj = null; scena.classList.add('hvat'); uputa.classList.add('nema') })
scena.addEventListener('pointermove', e => {
  if (!hvat || !prsti.has(e.pointerId)) return; prsti.set(e.pointerId, [e.clientX, e.clientY])
  if (prsti.size === 2) { const [a, b] = [...prsti.values()], r = Math.hypot(a[0] - b[0], a[1] - b[1]); if (razmak && gdje === 'spolja') zum = stezi(zum * r / razmak, 1, 1.7); razmak = r; osvjezi(); return }
  const dx = e.clientX - hvat.x, dy = e.clientY - hvat.y, dt = Math.max(1, e.timeStamp - hvat.t); hvat = { x: e.clientX, y: e.clientY, t: e.timeStamp }
  if (gdje === 'spolja') { const k = 105 / Math.max(520, platno.clientWidth) * (uspravno ? 1.6 : 1); ugao -= dx * k; brzina = brzina * .6 - dx * k / dt * 1000 * .4 }
  else { const k = kamera([0, 0, 0], osa([0, 1, 0]), true), r = 2 * Math.atan(k.ty) / platno.clientHeight; yaw -= dx * r * 1.15; pitch = stezi(pitch + dy * r * 1.15, -1.15, 1.15) }
  osvjezi()
})
const pusti = e => { prsti.delete(e.pointerId); razmak = 0; if (!prsti.size) { if (hvat && e.timeStamp - hvat.t > 90) brzina = 0; brzina = stezi(brzina, -220, 220); hvat = null; scena.classList.remove('hvat') } }
scena.addEventListener('pointerup', pusti); scena.addEventListener('pointercancel', pusti)
scena.addEventListener('wheel', e => { if (!e.ctrlKey) return; e.preventDefault(); if (gdje === 'spolja') { zum = stezi(zum * Math.exp(-e.deltaY * .0012), 1, 1.7); osvjezi() } }, { passive: false })
platno.addEventListener('keydown', e => {
  const s = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (s) { if (gdje === 'spolja') { cilj = krug[(krug.indexOf(najblizi(cilj ?? ugao)) + s + krug.length) % krug.length].u } else yaw += s * .2; osvjezi(); e.preventDefault() }
  const p = { ArrowUp: 1, ArrowDown: -1 }[e.key]; if (p && gdje === 'unutra') { pitch = stezi(pitch + p * .12, -1.15, 1.15); osvjezi(); e.preventDefault() }
})
klizac.addEventListener('pointerenter', () => prikaz.forEach(s => zovi(s, true)))
klizac.addEventListener('input', () => { dobaCilj = +klizac.value; klizac.style.setProperty('--p', dobaCilj * 100 + '%'); document.body.classList.toggle('vece', dobaCilj > .5); const m = Math.round(17 * 60 + 10 + dobaCilj * 115); izlaz.textContent = `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`; osvjezi() })
new ResizeObserver(osvjezi).observe(scena)
platno.addEventListener('webglcontextlost', e => { e.preventDefault(); location.reload() })

// ---------- početak ----------
requestAnimationFrame(slicica)
await spremi(najblizi(0)); performance.mark('prva-slika'); requestAnimationFrame(() => requestAnimationFrame(() => scena.classList.add('zivo'))); uputa.classList.remove('nema'); ulaz.disabled = !sobe.terasa.ima; window.__spremna()
// prvo rijetki kadrovi u dobu dana koje se vidi (dovoljni za brzo okretanje), pa ulaz u kuću; ostalo tek kad posjetilac krene da okreće ili mijenja doba dana
const preuzmiRedom = async (l, oba) => { const red = [...l].sort((a, b) => Math.abs(krugD(a.u, ugao)) - Math.abs(krugD(b.u, ugao))); await Promise.all(Array.from({ length: 4 }, async () => { while (red.length) await preuzmi(red.shift(), oba).catch(() => {}) })) }
const dirnuo = new Promise(r => { for (const d of ['pointerdown', 'keydown']) addEventListener(d, r, { once: true }) })
await preuzmiRedom(K.omjer < 1 ? nivoi.at(-1).filter(k => Math.abs(krugD(k.u, ugao)) <= 100) : nivoi.at(-1)); performance.mark('osnova-preuzeta'); if (sobe.terasa.ima) preuzmi(sobe.terasa).catch(() => {})
await dirnuo; for (const l of [...nivoi].reverse()) await preuzmiRedom(l)
await preuzmiRedom(krug, true); performance.mark('sve-preuzeto')
