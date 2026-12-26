// Prikaz snimaka sa dubinom: svaki render zna gdje je kamera bila i koliko je šta daleko,
// pa se između dva snimka kamera stvarno kreće kroz prostor. Bez biblioteka, WebGL2.
const VS = `#version 300 es
precision highp float; precision highp int;
uniform mat4 uVP; uniform vec3 uPoz; uniform mat3 uOsa; uniform vec2 uTan; uniform bool uPano; uniform ivec2 uMreza; uniform highp sampler2D uDub; uniform float uBliz, uNiz;
out vec3 vS;
float inv(vec4 c){ return (c.g * 255. * uNiz + c.r * 255.) / (uNiz * 256. - 1.) / uBliz; }
void main(){
  ivec2 g = ivec2(gl_VertexID % uMreza.x, gl_VertexID / uMreza.x);
  vec2 uv = (vec2(g) + .5) / vec2(uMreza);
  float e = uPano ? 0. : .12;                                                // rub se produži van kadra, da se pri kretanju ne vidi praznina
  if (g.x == 0) uv.x = -e; if (g.x == uMreza.x - 1) uv.x = 1. + e; if (g.y == 0) uv.y = -e; if (g.y == uMreza.y - 1) uv.y = 1. + e;
  float n = inv(texelFetch(uDub, g, 0)); float r = n > .0012 ? 1. / n : 800.;
  vec3 d;
  if (uPano) { float lo = (uv.x - .5) * 6.2831853, la = (.5 - uv.y) * 3.1415926; d = vec3(sin(lo) * cos(la), cos(lo) * cos(la), sin(la)); }
  else d = normalize(uOsa * vec3((uv.x * 2. - 1.) * uTan.x, (1. - uv.y * 2.) * uTan.y, 1.));
  vS = d * r; gl_Position = uVP * vec4(uPoz + vS, 1.);
}`
const FS = `#version 300 es
precision highp float;
uniform mat3 uOsa; uniform vec2 uTan; uniform bool uPano; uniform highp sampler2D uDub; uniform sampler2D uDan, uVece; uniform float uT, uBliz, uNiz, uPomak, uGust; uniform bool uObje;
in vec3 vS; out vec4 o;
vec3 lin(vec3 c){ return c * (c * (c * .305306011 + .682171111) + .012522878); }
vec3 srgb(vec3 c){ return max(1.055 * pow(max(c, 0.), vec3(.416666667)) - .055, 0.); }
void main(){
  vec2 uv; float r = length(vS);
  if (uPano) { vec3 d = vS / r; uv = vec2(atan(d.x, d.y) / 6.2831853 + .5, .5 - asin(clamp(d.z, -1., 1.)) / 3.1415926); }
  else { vec3 p = vS * uOsa; uv = p.xy / (p.z * uTan) * vec2(.5, -.5) + .5; }
  vec4 q = textureLod(uDub, uv, 0.); float n = (q.g * 255. * uNiz + q.r * 255.) / (uNiz * 256. - 1.) / uBliz, i = r > 700. ? 0. : 1. / r;
  float ok = 1. - smoothstep(.10, .30, abs(i - n) / max(max(i, n), .004));
  if (!uPano) { vec2 a = dFdx(uv), b = dFdy(uv); ok *= mix(1., smoothstep(.3, .65, abs(a.x * b.y - a.y * b.x) * uGust), uPomak); }   // rastegnuta mreža: iza ivice nema podatka
  if (!uPano) { vec2 w = max(-uv, uv - 1.); ok *= 1. - smoothstep(0., .003, max(w.x, w.y)); }      // van kadra: tu važi susjedni snimak
  if (ok < .5 && uPomak > 0.) {                                                            // razvučeno mjesto: uzmi boju pozadine, ne ivice ispred nje
    vec2 k = 1. / vec2(textureSize(uDub, 0)), naj = vec2(0.); float m = 70.;
    for (int j = 0; j < 24; j++) { float w = float(j) * .7853982; vec2 q2 = vec2(cos(w), sin(w)) * (j < 8 ? 1.5 : j < 16 ? 3.5 : 7.); vec4 c = textureLod(uDub, uv + q2 * k, 0.); float v = c.g * uNiz * 255. + c.r * 255.; if (v < m * 1000. - .5) { m = v / 1000.; naj = q2; } }
    uv += naj * k * 1.25 * uPomak;
  }
  vec3 a = lin(textureLod(uDan, uv, 0.).rgb);
  if (uObje) {
    vec3 b = lin(textureLod(uVece, uv, 0.).rgb); float s = uT * uT * (3. - 2. * uT);
    a = mix(a, b, s) * mix(vec3(1.), vec3(1.10, .93, .80), 2.2 * uT * (1. - uT));
  }
  o = vec4(srgb(a), .004 + .996 * ok);
}`
const VE = `#version 300 es
out vec2 u; void main(){ u = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.; gl_Position = vec4(u * 2. - 1., 0., 1.); }`
const FE = `#version 300 es
precision highp float; uniform sampler2D uA, uB; uniform float uF, uNebo, uZ; uniform bool uDva, uPretop; in vec2 u; out vec4 o;
float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + uZ) * 43758.5453); }
// iznad snimka se nebo nastavlja: zadnji red se širi u stranu što je dalje, da ne ostanu uspravne crte
vec4 uzmi(sampler2D t, vec2 p, float iznad){ if (iznad <= 0.) return textureLod(t, p, 0.); vec4 s = vec4(0.); for (int i = -8; i <= 8; i++) s += textureLod(t, vec2(clamp(p.x + float(i) * (.004 + iznad * .12), .002, .998), p.y - .004), 0.); return s / 17.; }
void main(){
  vec2 p = u; float iznad = max(0., p.y - uNebo); p.y = min(p.y, uNebo);
  vec4 a = uzmi(uA, p, iznad); vec3 c = a.rgb;
  if (uDva) {
    vec4 b = uzmi(uB, p, iznad);
    float oa = step(.002, a.a), ob = step(.002, b.a);                       // da li snimak uopšte pokriva tačku
    float va = max(a.a, .02), vb = max(b.a, .02);
    va = mix(1., va, smoothstep(0., .12, uF)); vb = mix(1., vb, smoothstep(0., .12, 1. - uF)); // tačno na snimku slika je netaknuta
    if (uPretop) { va = 1.; vb = 1.; }                                       // prelaz između mjesta: čisto pretapanje
    float wa = (1. - uF) * va * oa, wb = uF * vb * ob; c = (a.rgb * wa + b.rgb * wb) / max(wa + wb, 1e-4);
  }
  c *= 1. - iznad * .35;
  c += (h(gl_FragCoord.xy) - .5) / 170.;
  o = vec4(c, 1.);
}`

const m4 = {
  puta(a, b) { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o },
  persp(tx, ty, n, f, px = 0, py = 0) { return new Float32Array([1 / tx, 0, 0, 0, 0, 1 / ty, 0, 0, px, py, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]) },
}
export const v3 = {
  minus: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], plus: (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k],
  tacka: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], kros: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
  norm(a) { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l] }, mix: (a, b, t) => a.map((x, i) => x + (b[i] - x) * t),
}
/** Osa kamere (desno, gore, naprijed) iz pravca pogleda; z je gore. */
export function osa(f) { f = v3.norm(f); const d = v3.norm(v3.kros(f, [0, 0, 1])); return { d, g: v3.kros(d, f), f } }

export class Motor {
  constructor(platno) {
    const gl = this.gl = platno.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' })
    if (!gl) throw new Error('nema WebGL2')
    this.platno = platno; this.mreze = {}
    performance.mark('kontekst'); const a = this.predaj(VS, FS), b = this.predaj(VE, FE); this.pS = this.prog(a); this.pE = this.prog(b); this.prazan = gl.createVertexArray()
    this.mete = [this.meta(), this.meta()]
  }
  // oba programa se prvo predaju, pa se tek onda pita za ishod: pregledač ih priprema istovremeno
  predaj(v, f) { const gl = this.gl, p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); gl.attachShader(p, x) } gl.linkProgram(p); return p }
  prog(p) {
    const gl = this.gl; if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) + gl.getAttachedShaders(p).map(x => gl.getShaderInfoLog(x)).join())
    const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n] = gl.getUniformLocation(p, n) }
    return { p, u }
  }
  tex(par = {}) {
    const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); const f = par.oštro ? gl.NEAREST : gl.LINEAR
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t
  }
  slika(bmp) { const gl = this.gl, t = this.tex(); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, bmp); return t }
  /** Dubina je u webp slici bez gubitaka: zeleni kanal su viši, crveni niži bitovi inverzne udaljenosti. */
  dubina(bmp) { const gl = this.gl, t = this.tex({ oštro: true }); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, bmp); return t }
  brisi(t) { if (t) this.gl.deleteTexture(t) }
  mreza(C, R) {
    const k = C + 'x' + R; if (this.mreze[k]) return this.mreze[k]
    const gl = this.gl, ix = new Uint32Array((C - 1) * (R - 1) * 6); let n = 0
    for (let y = 0; y < R - 1; y++) for (let x = 0; x < C - 1; x++) { const a = y * C + x; ix[n++] = a; ix[n++] = a + 1; ix[n++] = a + C; ix[n++] = a + 1; ix[n++] = a + C + 1; ix[n++] = a + C }
    const vao = gl.createVertexArray(), b = gl.createBuffer(); gl.bindVertexArray(vao); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, b); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW); gl.bindVertexArray(null)
    return this.mreze[k] = { vao, n }
  }
  meta() { const gl = this.gl; return { t: this.tex(), d: gl.createRenderbuffer(), f: gl.createFramebuffer(), w: 0, h: 0 } }
  velicina(w, h) {
    const gl = this.gl; if (this.platno.width !== w || this.platno.height !== h) { this.platno.width = w; this.platno.height = h }
    for (const m of this.mete) if (m.w !== w || m.h !== h) {
      gl.bindTexture(gl.TEXTURE_2D, m.t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null)
      gl.bindRenderbuffer(gl.RENDERBUFFER, m.d); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h)
      gl.bindFramebuffer(gl.FRAMEBUFFER, m.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, m.t, 0); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, m.d); m.w = w; m.h = h
    }
  }
  /** kam: {poz, osa, tx, ty, py}; A, B: snimci {poz, osa, tan, pano, C, R, bliz, dub, dan, vece}; f: 0..1; t: doba dana */
  crtaj(kam, A, B, f, t, nebo = 1, kamB = kam) {
    const gl = this.gl, pogled = kam => { const { d, g, f: n } = kam.osa, p = kam.poz
    const V = new Float32Array([d[0], g[0], -n[0], 0, d[1], g[1], -n[1], 0, d[2], g[2], -n[2], 0, -v3.tacka(d, p), -v3.tacka(g, p), v3.tacka(n, p), 1])
    return m4.puta(m4.persp(kam.tx, kam.ty, .06, 1500, 0, kam.py || 0), V) }, W = this.platno.width, H = this.platno.height
    const dva = !!B && f > 0; gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.useProgram(this.pS.p); const u = this.pS.u
    gl.uniform1i(u.uDub, 0); gl.uniform1i(u.uDan, 1); gl.uniform1i(u.uVece, 2)
    ;(dva ? [A, B] : [A]).forEach((s, i) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.mete[i].f); gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT)
      const pm = Math.min(1, Math.max(0, (Math.hypot(...v3.minus((i ? kamB : kam).poz, s.poz)) - .004) / (s.pano ? .15 : .3))); gl.uniform1f(u.uPomak, pm); const kk = i ? kamB : kam, st = s.tan || [1, 1]; gl.uniform1f(u.uGust, W * H * st[0] * st[1] / (kk.tx * kk.ty) )   // na mjestu snimka slika ostaje netaknuta
      gl.uniformMatrix4fv(u.uVP, false, pogled(i ? kamB : kam)); const o = s.osa; gl.uniform3fv(u.uPoz, s.poz); gl.uniformMatrix3fv(u.uOsa, false, [...o.d, ...o.g, ...o.f]); gl.uniform2fv(u.uTan, s.tan || [1, 1]); gl.uniform1i(u.uPano, s.pano ? 1 : 0)
      gl.uniform2i(u.uMreza, s.C, s.R); gl.uniform1f(u.uBliz, s.bliz); gl.uniform1f(u.uNiz, s.niz)
      const obje = !!(s.dan && s.vece); gl.uniform1i(u.uObje, obje && t > .001 ? 1 : 0); gl.uniform1f(u.uT, t)
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, s.dub); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, s.dan || s.vece); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, s.vece || s.dan)
      const m = this.mreza(s.C, s.R); gl.bindVertexArray(m.vao); gl.drawElements(gl.TRIANGLES, m.n, gl.UNSIGNED_INT, 0)
    })
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H); gl.disable(gl.DEPTH_TEST); gl.useProgram(this.pE.p); const e = this.pE.u
    gl.bindVertexArray(this.prazan); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, this.mete[0].t); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.mete[1].t)
    gl.uniform1i(e.uA, 0); gl.uniform1i(e.uB, 1); gl.uniform1f(e.uF, f); gl.uniform1i(e.uDva, dva ? 1 : 0); gl.uniform1i(e.uPretop, kamB !== kam ? 1 : 0); gl.uniform1f(e.uNebo, nebo); gl.uniform1f(e.uZ, 1.7)
    gl.drawArrays(gl.TRIANGLES, 0, 3)
  }
}
