// node slika.mjs <sirina> <visina> <izlaz.jpg> <ms> : snimak ekrana poslije zadatog vremena
import { spawn } from 'node:child_process'; import { mkdtempSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'
const [W, H, F, MS, X] = [+process.argv[2], +process.argv[3], process.argv[4], +process.argv[5], process.argv[6]], port = 9400 + Math.floor(Math.random() * 400)
const ch = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'ognj-'))}`, '--no-first-run', '--use-angle=d3d11', '--ignore-gpu-blocklist', 'about:blank'], { stdio: 'ignore' }), ceka = ms => new Promise(r => setTimeout(r, ms))
setTimeout(() => { ch.kill(); process.exit(1) }, 40000).unref(); let t; for (let i = 0; i < 60 && !t; i++) { await ceka(200); try { t = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type === 'page') } catch {} }
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const c = new Map(); ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) c.get(m.id)(m.result) }
const z = (method, params = {}) => new Promise(r => { c.set(++id, r); ws.send(JSON.stringify({ id, method, params })) })
await z('Page.enable'); await z('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: W < 500 ? 2 : 1, mobile: W < 500 }); await z('Page.navigate', { url: 'http://localhost:4630/proba/' }); await ceka(MS)
if (X) { await z('Runtime.evaluate', { expression: X, awaitPromise: true }); await ceka(300) }
writeFileSync(F, Buffer.from((await z('Page.captureScreenshot', { format: 'jpeg', quality: 90 })).data, 'base64')); ws.close(); ch.kill(); process.exit(0)
