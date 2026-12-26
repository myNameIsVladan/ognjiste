// node mjeri.mjs [racunar|telefon] [url] : mjeri probu u zasebnom Chrome-u bez prozora (prazan profil u temp folderu)
import { spawn } from 'node:child_process'; import { mkdtempSync, writeFileSync, mkdirSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'
const tel = process.argv[2] === 'telefon', url = process.argv[3] || 'http://localhost:4630/proba/', [W, H, D] = tel ? [390, 844, 3] : [1440, 810, 1], port = tel ? 9341 : 9340
const dir = new URL('./renderi/snimci/mjerenje/', import.meta.url); mkdirSync(dir, { recursive: true })
const ch = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'ognj-'))}`, '--no-first-run', '--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio', `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' })
const ceka = ms => new Promise(r => setTimeout(r, ms)); setTimeout(() => { console.log('PREKID 75 s'); ch.kill(); process.exit(1) }, 75000).unref()
let t; for (let i = 0; i < 60 && !t; i++) { await ceka(200); try { t = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type === 'page') } catch {} }
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const c = new Map(), greske = []
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { c.get(m.id)(m.result || m.error); c.delete(m.id) } else if (m.method === 'Runtime.exceptionThrown') greske.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text) }
const zovi = (method, params = {}) => new Promise(r => { c.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
const js = async x => { const r = await zovi('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) greske.push(r.exceptionDetails.exception?.description); return r.result?.value }
const mis = (type, x, y, b = 1) => zovi('Input.dispatchMouseEvent', { type, x, y, button: 'left', buttons: b, clickCount: 1 })
const slikaj = async ime => { const r = await zovi('Page.captureScreenshot', { format: 'jpeg', quality: 88 }); writeFileSync(new URL(`${tel ? 'tel' : 'rac'}_${ime}.jpg`, dir), Buffer.from(r.data, 'base64')) }
const dok = async (x, max = 8000) => { const p = Date.now(); while (Date.now() - p < max) { if (await js(x)) return Date.now() - p; await ceka(25) } return -1 }
const stat = a => { a = [...a].sort((x, y) => x - y); const q = p => +a[Math.min(a.length - 1, Math.floor(a.length * p))]?.toFixed(1); return `n ${a.length}  med ${q(.5)}  p95 ${q(.95)}  p99 ${q(.99)}  max ${q(1)} ms, preko 25 ms: ${a.filter(x => x > 25).length}` }
await zovi('Runtime.enable'); await zovi('Page.enable'); await zovi('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: D, mobile: tel })
const snimaj = async f => { await js('window.__f=[];window.__sn=true;(()=>{let z=0;const k=t=>{if(z)__f.push(t-z);z=t;if(__sn)requestAnimationFrame(k)};requestAnimationFrame(k)})()'); await f(); return js('(__sn=false,__f)') }
const vuci = async (ukupno, ms) => { const x0 = ukupno > 0 ? W * .1 : W * .9, y = H * .45; await mis('mousePressed', x0, y); const p = performance.now(); let k = 0; while (k < 1) { k = Math.min(1, (performance.now() - p) / ms); await mis('mouseMoved', x0 + ukupno * k, y); await ceka(6) } await mis('mouseReleased', x0 + ukupno, y, 0) }
await zovi('Page.navigate', { url }); await dok("performance.getEntriesByName('prva-slika').length>0"); console.log(tel ? 'TELEFON' : 'RACUNAR', 'prva slika', Math.round(await js("performance.getEntriesByName('prva-slika')[0].startTime")), 'ms, osnova', Math.round(await js("performance.getEntriesByName('osnova-preuzeta')[0]?.startTime||0")), 'ms'); await ceka(1500); await slikaj('0')
if (process.argv.includes('uglovi')) { await mis('mousePressed', 5, 200); await mis('mouseReleased', 5, 200, 0); await dok("performance.getEntriesByName('sve-preuzeto').length>0", 12000); for (const u of ([2.5, 47.5, 122.5, 200, 287.5, 1.2])) { await js(`window.__ugao=${u}`); await ceka(450); await slikaj('u' + u) } console.log('greške', greske); ws.close(); ch.kill(); process.exit(0) }
const mb = () => js("(performance.getEntriesByType('resource').reduce((a,r)=>a+r.encodedBodySize,0)/1e6).toFixed(2)")
await dok("performance.getEntriesByName('osnova-preuzeta').length>0"); console.log('MB prije dodira', await mb(), ' platno', await js("(c=>c.width+'x'+c.height)(document.querySelector('canvas'))"))
console.log('sporo povlačenje  ', stat(await snimaj(() => vuci(-W * .6, 3500))))
console.log('brzo + zalet      ', stat(await snimaj(async () => { for (let i = 0; i < 4; i++) { await vuci(-W * .7, 260); await ceka(700) } })))
await dok("performance.getEntriesByName('sve-preuzeto').length>0", 12000); console.log('MB spolja sve', await mb())
console.log('drugi krug        ', stat(await snimaj(async () => { for (let i = 0; i < 4; i++) { await vuci(-W * .7, 260); await ceka(700) } })))
for (const u of [2.5, 47.5, 122.5, 200, 287.5]) { await js(`window.__ugao=${u}`); await ceka(450); await slikaj('u' + u) }
await js('window.__ugao=null'); await ceka(300)
const kl = await js("(r=>[r.x+r.width*.6,r.y+r.height/2])(document.querySelector('input').getBoundingClientRect())")
console.log('klizač doba dana  ', stat(await snimaj(async () => { const kx = await js("document.querySelector('input').getBoundingClientRect().x+8"); await mis('mouseMoved', kx, kl[1], 0); await mis('mousePressed', kx, kl[1]); for (let i = 0; i <= 40; i++) { await mis('mouseMoved', kx + i * (W < 500 ? 8 : 11), kl[1]); await ceka(20) } await mis('mouseReleased', kx + 460, kl[1], 0); await ceka(600) })), 'doba', await js('__stanje.doba'))
await slikaj('vece')
const u = await js("(r=>[r.x+r.width/2,r.y+r.height/2])(document.querySelector('.ulaz').getBoundingClientRect())"); await mis('mouseMoved', ...u, 0); await ceka(120)
let ms; console.log('ulaz              ', stat(await snimaj(async () => { await mis('mousePressed', ...u); await mis('mouseReleased', ...u, 0); ms = await dok("__stanje.gdje==='unutra'") })), 'trajanje', ms); await ceka(500); await slikaj('terasa')
for (const ime of ['Trpeza', 'Ognjište']) { ms = 0; const f = await snimaj(async () => { await js(`[...document.querySelectorAll('.tacka')].find(b=>b.textContent==='${ime}').click()`); ms = await dok(`document.querySelector('.stanje').textContent==='${ime}'`) }); console.log(ime.padEnd(18), stat(f), 'trajanje', ms); await ceka(600); await slikaj(ime === 'Trpeza' ? 'trpeza' : 'ognjiste') }
console.log('pogled okolo      ', stat(await snimaj(() => vuci(-W * .6, 1200))))
const iz = await js("document.querySelector('.ulaz').click()"); console.log('izlaz trajanje', await dok("__stanje.gdje==='spolja'&&!__stanje.put")); await ceka(500); await slikaj('izlaz')
console.log('MB ukupno', await mb(), ' greške', greske.length ? greske : 0); ws.close(); ch.kill(); process.exit(0)
