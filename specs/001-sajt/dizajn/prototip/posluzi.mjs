// node posluzi.mjs [port] [adresa] : lokalni pregled pravaca i probe (sa sažimanjem, kao na pravom serveru)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url'
const K = path.dirname(fileURLToPath(import.meta.url)), P = +(process.argv[2] || 4630), H = process.argv[3] || '127.0.0.1', JAVNO = ['proba', 'pravci', 'ekrani'].map(f => path.join(K, f) + path.sep).concat(path.join(K, 'tokeni.css'), path.join(K, 'index.html'))
const T = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.u16': 'application/octet-stream', '.mp4': 'video/mp4' }
const SAZMI = ['.html', '.css', '.js', '.json', '.u16'], kes = new Map()
http.createServer((q, o) => {
  let u; try { u = decodeURIComponent(q.url.split('?')[0]) } catch { return o.writeHead(400).end() }
  if (['/pravci', '/proba', '/ekrani'].includes(u)) { o.writeHead(302, { location: u + '/' }).end(); return } if (u.endsWith('/')) u += 'index.html'
  const d = path.join(K, u); if (!JAVNO.some(f => d.startsWith(f))) return o.writeHead(404).end('nema')
  fs.stat(d, (e, s) => { if (e || !s.isFile()) return o.writeHead(404).end('nema'); const x = path.extname(d), h = { 'content-type': T[x] || 'application/octet-stream', 'cache-control': 'no-cache', etag: `"${s.mtimeMs}-${s.size}"` }, k = d + s.mtimeMs
    if (q.headers['if-none-match'] === h.etag) return o.writeHead(304, h).end()
    if (!SAZMI.includes(x)) {
      const r = /^bytes=(\d*)-(\d*)$/.exec(q.headers.range || ''); h['accept-ranges'] = 'bytes'
      if (r && (r[1] || r[2])) { const a = r[1] ? +r[1] : s.size - +r[2], b = Math.min(r[1] && r[2] ? +r[2] : s.size - 1, s.size - 1); if (a > b) return o.writeHead(416, { 'content-range': `bytes */${s.size}` }).end(); o.writeHead(206, { ...h, 'content-range': `bytes ${a}-${b}/${s.size}`, 'content-length': b - a + 1 }); return fs.createReadStream(d, { start: a, end: b }).pipe(o) }
      o.writeHead(200, { ...h, 'content-length': s.size }); return fs.createReadStream(d).pipe(o) }
    const br = /\bbr\b/.test(q.headers['accept-encoding'] || ''); let b = kes.get(k); if (br && !b) { b = zlib.brotliCompressSync(fs.readFileSync(d), { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 9 } }); kes.set(k, b) } o.writeHead(200, { ...h, ...(br && { 'content-encoding': 'br' }) }); o.end(br ? b : fs.readFileSync(d)) })
}).listen(P, H, () => console.log(`http://${H}:${P}/pravci/`))
