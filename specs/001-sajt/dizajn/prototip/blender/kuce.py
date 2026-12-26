# Ostalih 11 kuća ponude, parametarski, od istih materijala i dijelova kao Suton.
# Svaki volumen se gradi sa sljemenom po X osi, pa se okreće i postavlja. „W“ je lijevi zabat, „S“ prednja duga strana.
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import suton, alat
from suton import *

rnd = alat.rnd


def jos_materijala(M):
    M['aris'] = pbr('aris', 'oak_wood_planks', 0.42, hue=0.50, sat=0.42, val=1.02, raspon=0.22, rough=(0.55, 0.95), nor=0.9, rot=math.pi / 2)
    M['ugalj'] = pbr('ugalj', 'oak_wood_planks', 0.42, sat=0.25, val=0.115, raspon=0.30, rough=(0.72, 0.98), nor=0.8, rot=math.pi / 2); M['ugalj'].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.22
    M['smreka'] = pbr('smreka', 'silver_oak_veneer_01', 0.5, hue=0.495, sat=0.95, val=1.12, raspon=0.14, rough=(0.45, 0.9), nor=0.7, rot=math.pi / 2)
    M['orah'] = pbr('orah', 'oak_wood_planks', 0.42, hue=0.49, sat=0.95, val=0.36, raspon=0.24, rough=(0.4, 0.85), nor=0.9, rot=math.pi / 2)
    M['krec'] = pbr('krec', 'painted_plaster_wall', 0.35, sat=0.05, val=1.75, rough=(0.8, 1.0), nor=0.35, boja=(0.93, 0.925, 0.90))
    M['beton_t'] = pbr('beton_t', 'concrete_wall_008', 0.4, sat=0.2, val=0.62, rough=(0.55, 0.95), nor=0.8)
    M['lim_s'] = cist('lim_s', (0.30, 0.305, 0.305), 0.48, metal=0.0, talas=0.10, sum_r=0.08)
    M['lim_r'] = cist('lim_r', (0.105, 0.045, 0.028), 0.55, metal=0.0, talas=0.10, sum_r=0.08)
    M['crijep'] = pbr('crijep', 'concrete_wall_008', 0.9, sat=0.0, val=1.25, raspon=0.34, rough=(0.7, 1.0), nor=0.6, boja=(0.42, 0.155, 0.085))
    M['skura'] = pbr('skura', 'oak_wood_planks', 0.42, sat=0.5, val=0.42, raspon=0.12, rough=(0.5, 0.9), nor=0.7, rot=math.pi / 2, boja=(0.62, 0.80, 0.70))
    return M


class V:
    """Jedan volumen kuće. otvori: {strana: [(u0, u1, z0, z1, podjele, vrsta)]}, vrsta: 'p' prozor, 'v' vrata."""

    def __init__(s, M, K, x0, x1, y0, y1, h, krov='dva', nagib=35, z=POD, obloga='fasada', strane=None, otvori=None, bez='', lim='lim', streha=0.07, zab=(0.05, 0.05), katedrala=True, temelj=True, deb_krova=0.27, pod=True):
        s.M, s.K, s.x0, s.x1, s.y0, s.y1, s.h, s.krov, s.z = M, K, x0, x1, y0, y1, h, krov, z
        s.T = math.tan(math.radians(nagib)); s.N = math.radians(nagib); s.yc = (y0 + y1) / 2; s.hw = (y1 - y0) / 2
        s.obl = {k: (strane or {}).get(k, obloga) for k in 'SNWE'}; s.otv = {k: [(*o, *(1, 'p')[len(o) - 4:]) for o in (otvori or {}).get(k, [])] for k in 'SNWE'}
        s.lim, s.str, s.zab, s.db, s.dd, s.obj, s.kat = lim, streha, zab, deb_krova, {}, [], katedrala
        s.prije = set(bpy.data.objects)
        for k in 'SNWE':
            if k not in bez: s._zid(k)
        s._pod(temelj, pod); getattr(s, '_krov_' + krov)()
        for k in 'SNWE':
            for o in s.otv[k]: s._otvor(k, *o)

    def d(s, ime, mat, bevel=0.003, kol='kuca', uv=1.0):
        if (ime, mat) not in s.dd: s.dd[ime, mat] = Dio(f'{ime}_{mat}', s.M[mat], s.K, bevel)
        return s.dd[ime, mat]

    def raspon(s, k): return (s.x0, s.x1) if k in 'SN' else (s.y0, s.y1)

    def vrh(s, k, u):
        b = s.z + s.h
        if s.krov == 'dva' and k in 'WE': return b + (s.hw - abs(u - s.yc)) * s.T
        if s.krov == 'jedan': return b + (s.y1 - (s.y0 if k == 'S' else s.y1 if k == 'N' else u)) * s.T
        return b

    def zt(s, y):
        """Donja ravan krova na dubini y."""
        return s.z + s.h + ((s.hw - abs(y - s.yc)) * s.T if s.krov == 'dva' else (s.y1 - y) * s.T if s.krov == 'jedan' else 0)

    def kv(s, d, k, u0, u1, o0, o1, z0, z1, grain=None, tint=0.5):
        if k == 'S': d.kvadar(u0, u1, s.y0 - o1, s.y0 - o0, z0, z1, grain, tint)
        elif k == 'N': d.kvadar(u0, u1, s.y1 + o0, s.y1 + o1, z0, z1, grain, tint)
        elif k == 'W': d.kvadar(s.x0 - o1, s.x0 - o0, u0, u1, z0, z1, grain, tint)
        else: d.kvadar(s.x1 + o0, s.x1 + o1, u0, u1, z0, z1, grain, tint)

    def _ploca(s, d, k, a, b, o0, o1, dno, tint, lufta=0.0):
        f = {'S': (s.y0 - o1, s.y0 - o0), 'N': (s.y1 + o0, s.y1 + o1), 'W': (s.x0 - o1, s.x0 - o0), 'E': (s.x1 + o0, s.x1 + o1)}[k]
        t0, t1 = s.vrh(k, a) - lufta, s.vrh(k, b) - lufta; m = min(t0, t1)
        if m <= dno: return
        for p, q in dijelovi(a, b, dno, m, [(o[0], o[1], s.z + o[2], s.z + o[3]) for o in s.otv[k]]):
            if q - p < 0.02: continue
            vr = q >= m - 1e-6
            d.daska(a, b, p, t0 if vr else q, t1 if vr else q, *f, 'x' if k in 'SN' else 'y', tint)

    def _zid(s, k):
        a, b = s.raspon(k); lom = sorted({a, b} | {v for o in s.otv[k] for v in o[:2] if a < v < b} | ({s.yc} if k in 'WE' and s.krov == 'dva' else set()))
        d = s.d('konstr', 'malter', 0)
        ua, ub = (a, b) if k in 'SN' else (a + 0.03, b - 0.03)
        for p, q in zip(lom, lom[1:]): s._ploca(d, k, max(p, ua), min(q, ub), -0.28, -0.03, s.z - 0.02, 0.5)
        m = s.obl[k]; e = 0.026 if k in 'WE' else 0.0; lom[0] -= e; lom[-1] += e
        d = s.d('obloga', m, 0.0022 if m not in ('krec', 'beton', 'beton_t') else 0.0)
        for p, q in zip(lom, lom[1:]):
            if m in ('krec', 'beton', 'beton_t'): s._ploca(d, k, p, q, -0.03, 0.026, s.z - 0.12, 0.5, 0.015); continue
            u = p
            while u < q - 1e-3:
                w = rnd.choice((0.092, 0.118, 0.118, 0.144)); w = q - u if q - u - w < 0.05 else w
                s._ploca(d, k, u, u + w - 0.006, 0, 0.026, s.z - 0.16, rnd.random(), 0.015); u += w

    def _pod(s, temelj, pod):
        if temelj: s.d('temelj', 'beton', 0.008).kvadar(s.x0 + 0.06, s.x1 - 0.06, s.y0 + 0.06, s.y1 - 0.06, -0.6, s.z - 0.03)
        else: s.d('ploca', 'krec').kvadar(s.x0 + 0.1, s.x1 - 0.1, s.y0 + 0.1, s.y1 - 0.1, s.z - 0.28, s.z - 0.03)
        if pod:
            y = s.y0 + 0.28
            while y < s.y1 - 0.29: s.d('pod', 'pod', 0.001).kvadar(s.x0 + 0.05, s.x1 - 0.28, y, min(y + 0.188, s.y1 - 0.28), s.z - 0.025, s.z, (1, 0, 0)); y += 0.19
        if not s.kat: s.d('plafon', 'malter', 0).kvadar(s.x0 + 0.05, s.x1 - 0.05, s.y0 + 0.05, s.y1 - 0.05, s.z + min(s.h, 2.62) - 0.02, s.z + min(s.h, 2.62) + 0.06, None, 0.5)

    def _krov_dva(s):
        c = math.cos(s.N); L0, L1 = s.x0 - s.zab[0], s.x1 + s.zab[1]; ys = s.hw + s.str; a0, a1 = 0.03, 0.03 + s.db
        kz = lambda y, d=0.0: s.z + s.h + (s.hw - y) * s.T + d / c
        if s.lim == 'crijep':
            d = s.d('krov', 'tamni_hrast'); a1 = 0.16; r = s.d('crijep', 'crijep', 0.004)
        else: d = s.d('krov', s.lim, 0.004)
        for sg in (-1, 1):
            P = [(s.yc + sg * ys, kz(ys, a0)), (s.yc, kz(0, a0)), (s.yc, kz(0, a1)), (s.yc + sg * ys, kz(ys, a1))]
            d.profil(P if sg > 0 else P[::-1], L0, L1, 0.5)
            if s.lim == 'crijep':
                k, n = 0.0, 0; Lk = ys / c
                while k < Lk - 0.05:
                    x = L0 - 0.02 - (0.11 if n % 2 else 0)
                    while x < L1:
                        y1, y2 = ys + 0.03 - k * c, ys + 0.03 - (k + 0.40) * c
                        if y2 > -0.05: r.greda((x + 0.11, s.yc + sg * y1, kz(y1, a1 + 0.045)), (x + 0.11, s.yc + sg * y2, kz(y2, a1 + 0.012)), 0.216, 0.018, (0, 0, 1))
                        x += 0.22
                    k += 0.32; n += 1
            else:
                x = L0 + 0.012; kor = (L1 - L0 - 0.024) / round((L1 - L0) / 0.4735)
                while x <= L1 + 1e-3: d.greda((x, s.yc + sg * ys, kz(ys, a1 + 0.012)), (x, s.yc + sg * 0.03, kz(0.03, a1 + 0.012)), 0.008, 0.028, (0, 0, 1), 0.5); x += kor
            if s.kat:
                k = 0.0; Lp = (s.hw - 0.2) / c; p = s.d('plafon', 'plafon', 0.0015)
                while k < Lp - 0.05:
                    ym = (k + 0.059) * c; p.greda((L0 + 0.02, s.yc + sg * ym, kz(ym, 0.005)), (L1 - 0.02, s.yc + sg * ym, kz(ym, 0.005)), 0.118, 0.018, (0, sg * math.sin(s.N), math.cos(s.N))); k += 0.124
        if s.lim == 'crijep':
            x = L0
            while x < L1: r.greda((x, s.yc, kz(0, a1) + 0.05), (x + 0.36, s.yc, kz(0, a1) + 0.065), 0.22, 0.05, (0, 0, 1)); x += 0.33
            x = L0 + 0.1                        # vidljivi rogovi pod strehom
            while x < L1:
                for sg in (-1, 1): s.d('rogovi', 'tamni_hrast').greda((x, s.yc + sg * (ys - 0.04), kz(ys - 0.04, a0 - 0.05)), (x, s.yc + sg * (s.hw - 0.05), kz(s.hw - 0.05, a0 - 0.05)), 0.08, 0.12)
                x += 0.72
        else: d.greda((L0 - 0.005, s.yc, kz(0, a1)), (L1 + 0.005, s.yc, kz(0, a1)), 0.16, 0.03, (0, 0, 1), 0.5)

    def _krov_ravan(s):
        o = s.str; z = s.z + s.h; x0, x1, y0, y1 = s.x0 - s.zab[0] - o, s.x1 + s.zab[1] + o, s.y0 - o, s.y1 + o; d = s.d('krov', s.lim, 0.004)
        for q in ((x0, x1, y0, y0 + 0.24), (x0, x1, y1 - 0.24, y1), (x0, x0 + 0.24, y0 + 0.24, y1 - 0.24), (x1 - 0.24, x1, y0 + 0.24, y1 - 0.24)): d.kvadar(*q, z, z + 0.34, None, 0.5)
        s.d('podgled', 'plafon' if o > 0.2 or max(s.zab) > 0.2 else s.lim, 0).kvadar(x0 + 0.03, x1 - 0.03, y0 + 0.03, y1 - 0.03, z - 0.012, z + 0.10, None, 0.5)
        s.d('sljunak_k', 'sljunak', 0).kvadar(x0 + 0.23, x1 - 0.23, y0 + 0.23, y1 - 0.23, z + 0.1, z + 0.24, None, 0.5)

    def _krov_jedan(s):
        c = math.cos(s.N); L0, L1 = s.x0 - s.zab[0], s.x1 + s.zab[1]; y0, y1 = s.y0 - s.str, s.y1 + 0.12; a0, a1 = 0.02, 0.02 + s.db; kz = lambda y, d=0.0: s.zt(y) + d / c; d = s.d('krov', s.lim, 0.004)
        d.profil([(y0, kz(y0, a0)), (y1, kz(y1, a0)), (y1, kz(y1, a1)), (y0, kz(y0, a1))], L0, L1, 0.5)
        kor = (L1 - L0 - 0.024) / round((L1 - L0) / 0.4735); x = L0 + 0.012
        while x <= L1 + 1e-3: d.greda((x, y1, kz(y1, a1 + 0.012)), (x, y0, kz(y0, a1 + 0.012)), 0.008, 0.028, (0, 0, 1), 0.5); x += kor
        y = y0 + 0.06; p = s.d('plafon', 'plafon', 0.0015)
        while y < s.y1 - 0.1: p.greda((L0 + 0.02, y, kz(y, 0.0)), (L1 - 0.02, y, kz(y, 0.0)), 0.118, 0.018, (0, math.sin(s.N), math.cos(s.N))); y += 0.124 * c

    def _otvor(s, k, u0, u1, z0, z1, n, vrsta):
        z0 += s.z; z1 += s.z; d = s.d('okviri', 'alu', 0.0025); q = 0.055
        if vrsta == 'v':
            for a in ((u0, u1, z1 - 0.05, z1), (u0, u0 + 0.05, z0, z1), (u1 - 0.05, u1, z0, z1)): s.kv(d, k, *a[:2], -0.14, 0.04, *a[2:])
            s.kv(s.d('vrata', 'tamni_hrast'), k, u0 + 0.05, u1 - 0.05, -0.09, -0.03, z0, z1 - 0.05, (0, 0, 1)); s.kv(d, k, u0 + 0.12, u0 + 0.145, -0.03, 0.035, z0 + 0.75, z0 + 1.65)
            s.kv(d, k, u1 + 0.22, u1 + 0.30, 0.026, 0.09, z0 + 1.75, z0 + 2.05); return
        for a in ((u0, u1, z1 - q, z1), (u0, u1, z0 - 0.02, z0 + 0.035), (u0, u0 + q, z0, z1), (u1 - q, u1, z0, z1)): s.kv(d, k, *a[:2], -0.16, 0.045, *a[2:])
        for i in range(1, n): u = u0 + (u1 - u0) * i / n; s.kv(d, k, u - 0.032, u + 0.032, -0.125, -0.055, z0, z1)
        s.kv(s.d('stakla', 'staklo', 0), k, u0 + 0.03, u1 - 0.03, -0.092, -0.088, z0 + 0.01, z1 - 0.02)
        if vrsta == 's':                        # drvene škure sa obje strane
            w = (u1 - u0) / 2 + 0.02
            for a in (u0 - w, u1):
                for i in range(5): s.kv(s.d('skure', 'skura'), k, a + w * i / 5 + 0.003, a + w * (i + 1) / 5 - 0.003, 0.03, 0.055, z0 - 0.02, z1 + 0.02, (0, 0, 1), None)
                for zz in (z0 + 0.15, z1 - 0.25): s.kv(s.d('skure', 'skura'), k, a + 0.02, a + w - 0.02, 0.055, 0.075, zz, zz + 0.1)

    def stakleni_zabat(s, uvuci, yy, precke, dno=0.0):
        """Zapadni zabat od stakla, uvučen od ivice krova."""
        X = s.x0 + uvuci; d = s.d('okviri', 'alu', 0.0025); z0 = s.z + dno
        for y in yy: d.kvadar(X - 0.04, X + 0.06, y - 0.03, y + 0.03, z0 - 0.02, s.zt(y) - 0.02, None, 0.5)
        sir = lambda z: min(s.hw, s.hw - (z - s.z - s.h) / s.T) if z > s.z + s.h else s.hw
        for z in precke: w = sir(s.z + z) - 0.05; d.kvadar(X - 0.05, X + 0.07, s.yc - w, s.yc + w, s.z + z - 0.05, s.z + z + 0.05, None, 0.5)
        w = s.hw - 0.05; d.kvadar(X - 0.05, X + 0.07, s.yc - w, s.yc + w, z0 - 0.03, z0 + 0.04, None, 0.5)
        for g in (-1, 1): d.greda((X + 0.01, s.yc + g * (s.hw - 0.1), s.zt(s.y0 + 0.1) - 0.05), (X + 0.01, s.yc, s.zt(s.yc) - 0.05), 0.11, 0.08, (0, 0, 1), 0.5)
        if s.h > 0.5:                           # pokriva čela dugih zidova
            for a, b in ((s.y0 - 0.026, s.y0 + 0.29), (s.y1 - 0.29, s.y1 + 0.026)): d.kvadar(s.x0 - 0.03, s.x0 + 0.03, a, b, s.z - 0.16, s.z + s.h + 0.04, None, 0.5)
        w = s.hw - 0.04; s.d('stakla', 'staklo', 0).profil([(s.yc - w, z0 + 0.02), (s.yc + w, z0 + 0.02), (s.yc + w, s.zt(s.y0 + 0.04) - 0.03), (s.yc, s.zt(s.yc) - 0.05), (s.yc - w, s.zt(s.y0 + 0.04) - 0.03)], X + 0.008, X + 0.012, 0.5)

    def zidic(s, x0, x1, y0, y1, z0=0.0, z1=None, mat='malter'):
        """Pregrada; vrh se siječe po kosini krova da ne probije napolje."""
        a, b = s.z + z0, s.z + (z1 if z1 is not None else 2.6); k = lambda y: min(b, s.zt(y) + 0.01)
        ys = sorted({y0, y1, *[y for y in (s.yc, s.yc - s.hw + (b - s.z - s.h) / max(s.T, 1e-6), s.yc + s.hw - (b - s.z - s.h) / max(s.T, 1e-6)) if s.krov == 'dva' and y0 < y < y1]})
        ys = [y for y in ys if k(y) > a + 0.01]
        if len(ys) > 1: s.d('pregrade', mat, 0).profil([(ys[0], a), (ys[-1], a)] + [(y, k(y)) for y in ys[::-1]], x0, x1, 0.5)

    def stub(s, x, y, z0, z1, w=0.09, mat='alu'): s.d('stubovi', mat).kvadar(x - w / 2, x + w / 2, y - w / 2, y + w / 2, z0, z1, (0, 0, 1), 0.5)

    def terasa(s, x0, x1, y0, y1, z=None, mat='deka', stepenik=None):
        z = s.z - 0.037 if z is None else z; d = s.d('terasa', mat, 0.004); y = y0
        while y < y1 - 0.02:
            x = x0
            while x < x1 - 0.02: l = min(rnd.uniform(2.4, 4.0), x1 - x); d.kvadar(x, x + l - 0.004, y, min(y + 0.138, y1), z - 0.028, z); x += l
            y += 0.144
        for q in ((x0 - 0.03, x1 + 0.03, y0 - 0.03, y0), (x0 - 0.03, x0, y0, y1), (x1, x1 + 0.03, y0, y1)): d.kvadar(*q, z - 0.17, z)
        s.d('sjenka', 'celik', 0).kvadar(x0 + 0.15, x1 - 0.1, y0 + 0.15, y1, -0.1, z - 0.05)
        if stepenik:
            a, b = stepenik; d.kvadar(a, b, y0 - 0.40, y0 - 0.06, 0.115, 0.143); d.kvadar(a, b, y0 - 0.42, y0 - 0.395, 0.0, 0.143)
        s.dk = (x0, x1, y0, y1)

    def dimnjak(s, x, y, vis=0.7, w=0.11, mat=None): s.d('dimnjak', mat or s.lim).kvadar(x - w / 2, x + w / 2, y - w / 2, y + w / 2, s.zt(y), s.zt(y) + s.db + vis, None, 0.5)

    def svj(s, x, y, z, e, boja=(1.0, 0.82, 0.60)):
        l = bpy.data.lights.new('soba', 'POINT'); l.energy = e; l.color = boja; l.shadow_soft_size = 0.14; o = bpy.data.objects.new('soba', l); o.location = (x, y, s.z + z); s.K.objects.link(o)

    def ulaz(s, x, y):
        l = bpy.data.lights.new('ulaz', 'SPOT'); l.energy = 30; l.color = (1.0, 0.80, 0.58); l.spot_size = math.radians(120); l.spot_blend = 1; l.shadow_soft_size = 0.04; o = bpy.data.objects.new('ulaz', l); o.location = (x, y, s.z + 1.74); s.K.objects.link(o)

    def zavj(s, u0, u1, y, z1=2.45, osa='x'): zavjesa(s.M, s.K, u0, u1, y, s.z + 0.01, s.z + z1, osa)

    def stavi(s, ime, x, y, rz=0.0, sk=1.0, dz=0.0):
        o = spoji(ucitaj(ime, s.K), ime); o.location = (x, y, s.z + dz); o.rotation_euler = (0, 0, math.radians(rz)); o.scale = (sk,) * 3; return o

    def _pomjeri(s, prije, x, y, rz, dz=0.0):
        bpy.context.view_layer.update(); T_ = Matrix.Translation((x, y, s.z - POD + dz)) @ Matrix.Rotation(math.radians(rz), 4, 'Z')
        for o in [o for o in bpy.data.objects if o not in prije and o.parent is None]: o.matrix_world = T_ @ o.matrix_world

    def sofa(s, x, y, rz, tamna=False):
        """Sofa gleda u +X prije okretanja; ispred je niski sto."""
        M, c, p = s.M, s.K, set(bpy.data.objects); m = M['lan_taman'] if tamna else M['lan']
        d = Dio('sofa_noge', M['celik'], c, 0.003)
        for a in (-0.40, 0.38):
            for b in (-1.0, 1.0): d.kvadar(a - 0.012, a + 0.012, b - 0.012, b + 0.012, POD, POD + 0.14)
        d.gotovo(); d = Dio('sofa_tijelo', m, c, 0.032, seg=4)
        d.kvadar(-0.48, 0.44, -1.13, 1.13, POD + 0.13, POD + 0.27, (0, 1, 0), 0.5); d.kvadar(-0.50, -0.34, -1.14, 1.14, POD + 0.145, POD + 0.70, (0, 0, 1), 0.5)
        for g in (-1, 1): d.kvadar(-0.49, 0.46, min(g * 0.99, g * 1.15), max(g * 0.99, g * 1.15), POD + 0.14, POD + 0.56, (0, 0, 1), 0.5)
        d.gotovo()
        for i in (-1, 1):
            jastuk('sjed', 0.82, 0.975, 0.19, m, c, (0.06, i * 0.492, POD + 0.355), n=24, naduv=0.12, ostro=(14, 0.30), nabor=0.008); jastuk('ledja', 0.44, 0.95, 0.19, m, c, (-0.215, i * 0.485, POD + 0.645), (0, math.radians(-77), 0), n=24, naduv=0.28, ostro=(10, 0.34), nabor=0.014)
        d = Dio('stocic', M['tamni_hrast'], c, 0.012, seg=3); d.kvadar(1.05, 1.7, -0.6, 0.6, POD + 0.27, POD + 0.32, (0, 1, 0)); d.kvadar(1.2, 1.55, -0.42, -0.37, POD, POD + 0.27); d.kvadar(1.2, 1.55, 0.37, 0.42, POD, POD + 0.27); d.gotovo()
        d = Dio('tepih', M['tepih'], c, 0.004); d.kvadar(-0.3, 2.5, -1.4, 1.4, POD, POD + 0.012, (1, 0, 0)); d.gotovo(); s._pomjeri(p, x, y, rz)

    def trpeza(s, x, y, rz, vis=None, stolica_n=3):
        """Sto dugačak po Y prije okretanja; lampa visi sa visine vis (iznad poda)."""
        M, c, p = s.M, s.K, set(bpy.data.objects); L = 0.42 * stolica_n; d = Dio('trpeza', M['hrast'], c, 0.006, seg=3); d.kvadar(-0.44, 0.44, -L, L, POD + 0.71, POD + 0.745, (0, 1, 0))
        for a in (-0.36, 0.36):
            for b in (-L + 0.15, L - 0.15): d.greda((a, b, POD), (a, b, POD + 0.71), 0.05, 0.05, (1, 0, 0))
        d.gotovo()
        for i in range(stolica_n):
            b = (i - (stolica_n - 1) / 2) * 0.72; stolica(M, c, -0.68, b, math.radians(90 + rnd.uniform(-5, 5))); stolica(M, c, 0.68, b, math.radians(-90 + rnd.uniform(-5, 5)))
        if vis: st_ = suton.krov_z; suton.krov_z = lambda y, d=0.0: POD + vis; viseca(M, c, 0, 0, POD + 1.62); suton.krov_z = st_
        s._pomjeri(p, x, y, rz)

    def krevet(s, x, y, rz, l=1.6):
        M, c, p = s.M, s.K, set(bpy.data.objects); d = Dio('krevet', M['hrast'], c, 0.006); d.kvadar(-l / 2, l / 2, -1.05, 1.05, POD + 0.12, POD + 0.28); d.kvadar(-l / 2 - 0.1, l / 2 + 0.1, 1.05, 1.1, POD, POD + 1.0); d.gotovo()
        jastuk('dusek', l - 0.04, 2.0, 0.28, M['lan'], c, (0, -0.02, POD + 0.40), n=20, naduv=0.1)
        for g in (-1, 1): jastuk('jst', 0.62, 0.42, 0.16, M['tepih'], c, (g * l * 0.24, 0.75, POD + 0.60), (math.radians(28), 0, 0), n=16, naduv=0.6, nabor=0.02)
        s._pomjeri(p, x, y, rz)

    def kuhinja(s, x0, x1, y):
        """Red elemenata uz sjeverni zid, lice na y - 0.62."""
        d = s.d('kuhinja', 'hrast', 0.002); x = x0; n = max(1, round((x1 - x0) / 0.6)); w = (x1 - x0) / n
        for i in range(n): d.kvadar(x0 + i * w + 0.0015, x0 + (i + 1) * w - 0.0015, y - 0.62, y - 0.60, s.z + 0.1, s.z + 0.86, (0, 0, 1), 0.5)
        s.d('kuh_t', 'celik', 0.002).kvadar(x0, x1, y - 0.6, y, s.z + 0.02, s.z + 0.88); s.d('kuh_p', 'kamen').kvadar(x0 - 0.01, x1 + 0.01, y - 0.64, y, s.z + 0.88, s.z + 0.90)
        s.d('kuhinja', 'hrast', 0.002).kvadar(x0, x1, y - 0.24, y, s.z + 1.5, s.z + 1.53, (1, 0, 0))

    def kraj(s, x=0.0, y=0.0, rz=0.0):
        """Završava mreže i postavlja volumen na mjesto."""
        for d in s.dd.values(): d.gotovo()
        s.dd = {}; bpy.context.view_layer.update(); T_ = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(rz), 4, 'Z')
        for o in [o for o in bpy.data.objects if o not in s.prije and o.parent is None and o.name in bpy.context.scene.objects]: o.matrix_world = T_ @ o.matrix_world
        def u(q): P = [T_ @ Vector((a, b, 0)) for a in q[:2] for b in q[2:]]; return (min(p.x for p in P), max(p.x for p in P), min(p.y for p in P), max(p.y for p in P))
        zone = [u((s.x0 - 0.1, s.x1 + 0.1, s.y0 - 0.1, s.y1 + 0.1))]
        if hasattr(s, 'dk'): zone.append(u(s.dk))
        return zone


# ---------- kuće ----------
def zora(M, K):
    v = V(M, K, -5.2, 5.2, -3.95, 3.95, 0.02, nagib=60, bez='WSN', zab=(0.0, 0.05), streha=0.10, obloga='ugalj', otvori={'E': [(-0.6, 0.6, 0.6, 2.1)]})
    v.stakleni_zabat(1.5, [-2.45, -1.15, 1.15, 2.45], [2.5, 4.75])
    v.d('galerija', 'plafon').kvadar(-1.6, 4.9, -2.3, 2.3, POD + 2.55, POD + 2.75, (1, 0, 0)); v.d('ograda', 'alu').kvadar(-1.62, -1.58, -2.1, 2.1, POD + 2.75, POD + 3.65)
    v.zidic(1.2, 1.3, -3.2, 3.2, 0, 2.55, 'smreka'); v.sofa(0.2, -1.35, 180); v.trpeza(-1.5, 1.3, 90, 2.5, 2); v.krevet(1.0, 0, 90)
    v.terasa(-8.0, -3.72, -3.6, 3.6); v.stavi('modern_arm_chair_01', -5.0, -1.9, 80, dz=-0.037); v.stavi('modern_arm_chair_01', -5.0, -0.75, 100, dz=-0.037)
    v.svj(-1.2, 0, 2.2, 55); v.svj(1.5, 0, 4.6, 45); v.dimnjak(1.2, 1.2, 0.9)
    return v.kraj(1.2, 0.0)


def rosa(M, K):
    v = V(M, K, -3.9, 3.9, -2.3, 2.3, 2.35, krov='jedan', nagib=9, obloga='ugalj', streha=0.05, zab=(0.05, 0.05), otvori={'S': [(-3.3, 0.5, 0.0, 2.35, 2), (1.9, 3.2, 0.9, 2.2)], 'W': [(-1.2, 1.1, 0.5, 2.1)], 'N': [(2.0, 3.0, 0, 2.2, 1, 'v')]})
    v.zidic(1.2, 1.3, -2.02, 2.02); v.kuhinja(-1.4, 1.1, 2.0); v.krevet(-2.65, 0.55, 0, 1.5); v.sofa(0.35, -0.6, 180, True); v.zavj(1.85, 2.2, -1.9)
    v.terasa(-3.9, 1.0, -4.5, -2.33, stepenik=(-3.0, -1.2)); v.stavi('modern_arm_chair_01', -2.9, -3.3, 25, dz=-0.037)
    v.svj(-1.4, 0, 2.2, 38); v.svj(2.5, 0, 2.1, 16); v.dimnjak(0.9, 1.3, 0.8)
    return v.kraj(-0.8, -0.6)


def jutro(M, K):
    v = V(M, K, -5.1, 5.1, -3.0, 3.0, 2.45, krov='jedan', nagib=12, obloga='smreka', streha=0.95, zab=(0.35, 0.35), lim='lim_s', deb_krova=0.2,
          otvori={'S': [(-4.6, -0.4, 0.0, 2.45, 3), (-4.6, -0.4, 2.65, 3.5, 3), (1.0, 2.2, 0.0, 2.45), (3.2, 4.4, 0.0, 2.45)], 'W': [(-1.4, 0.2, 0.8, 2.3)], 'N': [(0.2, 1.2, 0, 2.3, 1, 'v')]})
    v.zidic(0.2, 0.3, -2.72, 2.72, 0, 3.2); v.zidic(2.65, 2.75, -2.72, 0.4); v.kuhinja(-3.8, -0.4, 2.7); v.trpeza(-3.7, 0.5, 0, 2.9, 2); v.sofa(-0.75, -1.1, 180)
    v.krevet(1.45, -0.9, 0, 1.5); v.krevet(4.0, -0.9, 0, 1.3)
    for a, b in ((0.75, 1.15), (2.1, 2.5), (2.95, 3.35), (4.3, 4.7)): v.zavj(a, b, -2.58)
    v.terasa(-5.1, 0.4, -5.4, -3.03, stepenik=(-4.2, -2.0)); v.stavi('modern_arm_chair_01', -4.0, -4.3, 15, dz=-0.037); v.stavi('modern_arm_chair_01', -2.7, -4.35, -12, dz=-0.037)
    v.svj(-2.6, 0, 2.6, 50); v.svj(1.6, 0, 2.2, 18); v.svj(3.8, 0, 2.2, 18); v.dimnjak(-0.5, 1.6, 0.8)
    return v.kraj(-0.6, -0.2)


def prisoje(M, K):
    v = V(M, K, -5.8, 5.8, -3.6, 3.6, 2.6, nagib=30, obloga='krec', lim='lim', streha=0.35, zab=(0.35, 0.35), deb_krova=0.2, katedrala=False,
          otvori={'S': [(-5.0, -1.6, 0.0, 2.35, 2), (0.0, 1.0, 0.0, 2.3, 1, 'v'), (2.2, 3.3, 0.85, 2.3), (4.1, 5.2, 0.85, 2.3)], 'W': [(-1.9, 1.3, 0.85, 2.3, 2)]})
    o = v.d('umetak', 'fasada', 0.0022); u = -1.45                         # drveni umetak oko ulaza
    while u < 1.6:
        w = rnd.choice((0.092, 0.118, 0.144))
        for p, q in dijelovi(u, u + w, POD - 0.1, POD + 2.56, [(-0.02, 1.02, POD, POD + 2.32)]): v.kv(o, 'S', u, u + w - 0.006, 0.026, 0.05, p, q, (0, 0, 1), rnd.random())
        u += w
    v.zidic(-0.3, -0.2, -3.3, 3.3); v.zidic(1.75, 1.85, -3.3, 3.3); v.zidic(3.65, 3.75, -3.3, 0); v.kuhinja(-4.6, -1.0, 3.3); v.trpeza(-4.2, 0.9, 0, 2.6); v.sofa(-1.2, -1.3, 180)
    v.krevet(2.75, -1.3, 0, 1.3); v.krevet(4.7, -1.3, 0, 1.3)
    for a, b in ((1.95, 2.35), (3.2, 3.6), (3.85, 4.2), (5.1, 5.45)): v.zavj(a, b, -3.18)
    v.terasa(-5.8, -1.5, -5.9, -3.63); v.d('prag', 'beton', 0.008).kvadar(-0.6, 1.6, -4.9, -3.6, -0.2, POD - 0.17); v.d('prag', 'beton', 0.008).kvadar(-0.3, 1.3, -4.1, -3.6, POD - 0.17, POD - 0.03)
    v.stavi('modern_arm_chair_01', -4.6, -4.9, 20, dz=-0.037); v.ulaz(1.27, -3.72)
    v.svj(-3.0, 0, 2.3, 50); v.svj(2.7, -1, 2.1, 18); v.svj(4.6, -1, 2.1, 18); v.dimnjak(-0.9, 1.4, 0.7, 0.45, 'krec')
    return v.kraj(-0.6, 0.2)


def podne(M, K):
    v = V(M, K, -5.4, 5.4, -4.1, 4.1, 2.65, nagib=32, obloga='krec', lim='crijep', streha=0.65, zab=(0.4, 0.4), katedrala=False,
          otvori={'S': [(2.2, 3.4, 0.85, 2.3, 2, 's')], 'W': [(-2.4, -1.2, 0.85, 2.3, 2, 's'), (1.2, 2.4, 0.85, 2.3, 2, 's'), (-0.45, 0.45, 3.3, 4.2, 2, 's')]})
    # trijem: natkriven, na drvenim stubovima, ispred uvučenog dijela
    Y = -6.4; zz = v.zt(-4.1) - 0.05; r = v.d('krov2', 'tamni_hrast'); c = v.d('crijep2', 'crijep', 0.004)
    x0, x1 = -5.4, 1.2; ya, yb = -4.1, Y - 0.3; za, zb = zz + 0.02, zz - 0.62
    r.profil([(yb, zb), (ya, za), (ya, za + 0.13), (yb, zb + 0.13)], x0 - 0.3, x1 + 0.3, 0.5); L = math.hypot(ya - yb, za - zb); k = 0; n = 0
    while k < L - 0.05:
        x = x0 - 0.32 - (0.11 if n % 2 else 0); f = lambda t: (yb + (ya - yb) * t / L, zb + (za - zb) * t / L + 0.15)
        while x < x1 + 0.3: a, b = f(k - 0.03), f(min(k + 0.38, L)); c.greda((x + 0.11, a[0], a[1] + 0.03), (x + 0.11, b[0], b[1]), 0.216, 0.018); x += 0.22
        k += 0.32; n += 1
    for x in (-5.3, -3.15, -1.0, 1.1): v.stub(x, Y + 0.05, 0.1, zb + 0.12, 0.15, 'tamni_hrast')
    v.d('greda', 'tamni_hrast').kvadar(x0 - 0.1, x1 + 0.1, Y - 0.03, Y + 0.13, zb + 0.02, zb + 0.2); v.terasa(-5.5, 1.3, Y - 0.15, -4.13, mat='beton', stepenik=(-1.0, 1.0))
    v.zidic(1.6, 1.7, -3.8, 3.8); v.krevet(2.8, -1.4, 0, 1.4); v.zavj(1.95, 2.35, -3.6); v.zavj(3.25, 3.65, -3.6)
    p = set(bpy.data.objects); v.trpeza(-3.4, -5.25, 90, None, 2); v.stavi('wicker_basket_01', 0.6, -4.5, 20, dz=-0.03); v.svj(-3, 0, 2.2, 40); v.svj(2.9, -1.5, 2.1, 20); v.ulaz(-0.3, -4.3)
    v.dimnjak(-1.6, 1.0, 0.9, 0.5, 'krec')
    return v.kraj(0.2, 0.9)


def hlad(M, K):
    v = V(M, K, -4.6, 5.4, -3.1, 3.1, 2.75, krov='ravan', obloga='aris', streha=0.12, zab=(3.0, 0.0), katedrala=False,
          otvori={'S': [(-4.1, 0.4, 0.0, 2.4, 3), (1.6, 2.8, 0.0, 2.4), (3.7, 4.9, 0.0, 2.4)], 'W': [(-2.6, 1.6, 0.0, 2.4, 3)]})
    v.zidic(1.0, 1.1, -2.82, 2.82); v.zidic(3.2, 3.3, -2.82, 1.2); v.kuhinja(-2.6, 0.6, 2.8); v.trpeza(-3.0, 0.5, 0, 2.6, 2); v.sofa(0.45, -0.9, 180)
    v.krevet(2.1, -0.8, 0, 1.4); v.krevet(4.3, -0.8, 0, 1.4)
    for a, b in ((1.35, 1.75), (2.65, 3.05), (3.4, 3.85), (4.8, 5.1)): v.zavj(a, b, -2.68)
    for x, y in ((-7.55, -3.1), (-7.55, 3.1)): v.stub(x, y, POD - 0.1, POD + 2.76, 0.1)
    p = v.d('pergola', 'aris')                                             # letve ispred južnog zida
    for i in range(24): x = -7.5 + i * 0.36; p.kvadar(x - 0.025, x + 0.025, -5.5, -3.2, POD + 2.8, POD + 2.95, (0, 1, 0))
    v.d('okviri', 'alu').kvadar(-7.6, 0.9, -5.56, -5.48, POD + 2.76, POD + 2.98)
    for x in (-7.55, -3.35, 0.85): v.stub(x, -5.52, 0.0, POD + 2.8, 0.09)
    v.terasa(-7.6, 0.9, -5.5, 3.1); v.stavi('modern_arm_chair_01', -6.3, -0.9, 95, dz=-0.037); v.stavi('modern_arm_chair_01', -6.3, 0.4, 80, dz=-0.037)
    v.svj(-1.8, 0, 2.3, 50); v.svj(2.1, 0, 2.2, 18); v.svj(4.2, 0, 2.2, 18)
    return v.kraj(0.6, 0.4)


def zavjetrina(M, K):
    a = V(M, K, -6.0, 6.0, -3.2, 3.2, 2.65, nagib=35, obloga='krec', streha=0.10, zab=(0.05, 0.05), katedrala=False,
          otvori={'W': [(-2.0, -0.4, 0.85, 2.3, 2), (0.9, 1.9, 0.0, 2.3, 1, 'v')], 'N': [(2.6, 3.8, 0.0, 2.4), (4.4, 5.6, 0.0, 2.4)], 'S': [(-4.6, -3.4, 0.85, 2.3)]})
    a.zidic(-2.4, -2.3, -2.9, 2.9); a.krevet(-4.3, -1.2, 90, 1.4); a.svj(-4.4, -1, 2.1, 20); a.svj(4.0, 0, 2.2, 20)
    a.d('prag', 'beton', 0.008).kvadar(-7.2, -6.0, 0.4, 2.4, -0.2, POD - 0.17); z = a.kraj(4.2, 1.6, 90)
    b = V(M, K, -4.6, 3.6, -2.9, 2.9, 2.65, nagib=40, obloga='aris', bez='WE', streha=0.10, zab=(1.1, 0.0), otvori={'S': [(-3.7, -1.3, 0.0, 2.4, 2), (0.6, 2.4, 0.0, 2.4, 1)]})
    b.stakleni_zabat(0.0, [-2.86, -1.45, 0, 1.45, 2.86], [2.4]); b.sofa(0.2, 0.2, 180); b.stavi('mid_century_lounge_chair', -2.6, 1.5, -130); b.trpeza(-3.3, -0.6, 0, 3.0, 2); b.svj(-1.8, 0, 2.6, 62); b.svj(1.6, -1, 2.4, 25); b.zidic(2.6, 2.7, -2.6, 2.6, 0, 3.4); b.dimnjak(0.8, 1.0, 0.9)
    b.terasa(-7.4, -4.63, -2.9, 2.9); b.stavi('modern_arm_chair_01', -5.9, 0.8, 100, dz=-0.037); b.stavi('modern_arm_chair_01', -5.9, -0.6, 80, dz=-0.037); return z + b.kraj(-2.4, -0.6)


def predah(M, K):
    v = V(M, K, -4.8, 4.8, -2.75, 2.75, 2.5, nagib=42, obloga='aris', bez='W', lim='lim_r', streha=0.06, zab=(1.3, 0.05), otvori={'S': [(-3.6, -1.4, 0.0, 2.35, 2), (2.0, 3.2, 0.9, 2.2)], 'N': [(0.4, 1.4, 0, 2.3, 1, 'v')]})
    v.stakleni_zabat(0.0, [-2.71, -0.95, 0.95, 2.71], [2.4]); v.zidic(1.0, 1.1, -2.47, 2.47, 0, 2.6); v.d('galerija', 'plafon').kvadar(1.0, 4.5, -2.47, 2.47, POD + 2.55, POD + 2.7, (1, 0, 0))
    v.sofa(0.45, 0.3, 180); v.stavi('mid_century_lounge_chair', -2.6, 1.3, -130); v.trpeza(-3.4, -1.0, 0, 3.4, 2); v.svj(-1.6, 0, 2.5, 52); v.svj(2.8, 0.5, 2.2, 16); v.svj(2.8, 0, 3.6, 16); v.zavj(1.85, 2.25, -2.33, 2.3)
    v.terasa(-8.2, -4.83, -2.75, 2.75); v.stavi('modern_arm_chair_01', -6.2, 0.9, 100, dz=-0.037); v.stavi('modern_arm_chair_01', -6.2, -0.7, 78, dz=-0.037); v.dimnjak(-0.2, 1.1, 0.8)
    return v.kraj(1.0, 0.0)


def sumrak(M, K):
    v = V(M, K, -9.0, 9.0, -3.7, 3.7, 2.7, nagib=38, obloga='ugalj', streha=0.07, zab=(0.05, 0.05), otvori={'S': [(-7.9, -2.3, 0.0, 2.45, 4), (0.5, 1.5, 0.0, 2.35, 1, 'v'), (2.9, 4.1, 0.0, 2.45), (5.0, 6.2, 0.0, 2.45), (7.1, 8.3, 0.0, 2.45)], 'W': [(-1.7, 1.7, 0.0, 2.45, 2), (-1.0, 1.0, 2.9, 4.1, 2)]})
    v.zidic(-0.4, -0.3, -3.42, 3.42, 0, 4.6); v.zidic(2.2, 2.3, -3.42, 3.42); v.zidic(4.5, 4.6, -3.42, 1); v.zidic(6.6, 6.7, -3.42, 1); v.zidic(-0.3, 8.7, -3.4, 3.4, 2.6, 2.7)
    v.kuhinja(-5.6, -1.0, 3.4); v.trpeza(-6.6, 0.4, 0, 3.6); v.sofa(-3.8, -1.3, 180, True); v.sofa(-1.2, 0.9, 180)
    for x in (3.5, 5.6, 7.7): v.krevet(x, -1.3, 0, 1.4); v.svj(x, -1.2, 2.2, 18); v.zavj(x - 0.95, x - 0.5, -3.28); v.zavj(x + 0.45, x + 0.85, -3.28)
    v.terasa(-9.6, -1.6, -6.6, -3.73, stepenik=(-7.5, -4.5)); v.terasa  # deka duž dnevnog dijela
    v.stavi('modern_arm_chair_01', -7.3, -5.2, 20, dz=-0.037); v.stavi('modern_arm_chair_01', -5.9, -5.3, -10, dz=-0.037); v.d('prag', 'beton', 0.008).kvadar(-0.1, 2.1, -5.0, -3.7, -0.2, POD - 0.17); v.ulaz(1.77, -3.82)
    v.svj(-6.4, 0, 2.8, 55); v.svj(-2.6, 0, 2.8, 50); v.svj(1.0, -1.5, 2.2, 14); v.dimnjak(-0.9, 1.3, 0.9)
    return v.kraj(0.4, 0.5)


def mjesecina(M, K):
    v = V(M, K, -5.4, 5.4, -3.9, 3.9, 3.9, nagib=42, obloga='krec', bez='W', lim='lim', streha=0.12, zab=(1.0, 0.06), deb_krova=0.24, otvori={'S': [(-4.3, -1.3, 0.0, 2.4, 2), (0.4, 1.4, 0.0, 2.3, 1, 'v'), (3.0, 4.2, 0.85, 2.3)], 'N': [(0.4, 1.6, 0.85, 2.3)]})
    v.stakleni_zabat(0.0, [-3.86, -1.95, 0, 1.95, 3.86], [2.55, 2.85, 4.9]); s_ = v.d('medjusprat', 'plafon'); s_.kvadar(-5.3, 5.1, -3.6, 3.6, POD + 2.6, POD + 2.82, (1, 0, 0))
    v.d('okviri', 'alu').kvadar(-5.44, -5.34, -3.85, 3.85, POD + 2.55, POD + 2.87)
    v.zidic(-0.9, -0.8, -3.6, 3.6); v.sofa(-1.6, 1.0, 180); v.trpeza(-3.9, -1.6, 0, 2.6); v.stavi('mid_century_lounge_chair', -4.2, 2.2, -120); v.kuhinja(-3.6, -1.0, 3.6)
    p = set(bpy.data.objects); v.krevet(-1.6, 0, 90, 1.7); v._pomjeri(p, 0, 0, 0, 2.82); v.zidic(-0.6, -0.5, -3.4, 3.4, 2.82, 6.0)
    v.svj(-3.4, 0, 2.3, 55); v.svj(-2.6, 0, 5.2, 45); v.svj(3.6, -2, 2.2, 16); v.zavj(2.75, 3.15, -3.46); v.zavj(4.1, 4.5, -3.46); v.ulaz(1.67, -4.0)
    v.terasa(-8.6, -5.43, -3.9, 3.9); v.stavi('modern_arm_chair_01', -7.0, 1.5, 95, dz=-0.037); v.stavi('modern_arm_chair_01', -7.0, 0.2, 80, dz=-0.037); v.dimnjak(0.6, 1.5, 0.9)
    return v.kraj(0.8, 0.0)


def ponoc(M, K):
    a = V(M, K, -4.6, 6.0, -3.7, 3.7, 2.75, krov='ravan', obloga='beton_t', streha=0.0, zab=(0, 0), katedrala=False, otvori={'S': [(-4.1, 1.4, 0.0, 2.5, 4), (2.5, 3.6, 0.0, 2.4, 1, 'v'), (4.4, 5.5, 0.9, 2.4)], 'W': [(-3.0, 2.4, 0.0, 2.5, 3)]})
    a.zidic(1.9, 2.0, -3.4, 3.4); a.sofa(1.1, -0.8, 180, True); a.trpeza(-3.0, 0.9, 0, 2.6); a.kuhinja(-2.2, 1.6, 3.4); a.stavi('mid_century_lounge_chair', -1.6, -2.4, -100); a.svj(-2.6, 0, 2.3, 60); a.svj(0.6, 0, 2.3, 40); a.svj(4.9, -1.5, 2.2, 14); a.ulaz(3.87, -3.82)
    a.terasa(-7.8, 1.8, -6.8, -3.73, stepenik=(-5.5, -2.5)); a.stavi('modern_arm_chair_01', -6.0, -4.6, 60, dz=-0.037); a.stavi('modern_arm_chair_01', -5.2, -5.7, 20, dz=-0.037); z = a.kraj(0.4, 0.6)
    b = V(M, K, -6.9, 4.6, -4.4, 3.3, 2.75, krov='ravan', z=POD + 3.05, obloga='orah', streha=0.03, zab=(0, 0), katedrala=False, temelj=False,
          otvori={'S': [(-6.3, -2.9, 0.0, 2.45, 2), (-1.4, -0.2, 0.0, 2.45), (1.6, 3.9, 0.5, 2.45, 2)], 'W': [(-3.2, 0.6, 0.0, 2.45, 2)]})
    b.d('podgled', 'plafon', 0.0015).kvadar(-6.9, 4.6, -4.4, 3.3, POD + 2.75, POD + 2.80, (1, 0, 0)); b.d('rub', 'lim').kvadar(-6.93, 4.63, -4.43, 3.33, POD + 2.80, POD + 2.92)
    b.zidic(-2.2, -2.1, -4.1, 3.0); b.zidic(0.8, 0.9, -4.1, 3.0); b.krevet(-4.4, 0.6, 0, 1.8); b.krevet(2.7, -1.6, 0, 1.4); b.krevet(-0.8, -1.4, 0, 1.4)
    for q, w in ((-6.45, -6.0), (-3.1, -2.5), (-1.75, -1.3), (1.2, 1.7), (3.8, 4.2)): b.zavj(q, w, -3.98)
    b.svj(-4.4, -1, 2.3, 42); b.svj(2.6, -1, 2.3, 26); b.svj(-0.8, -1, 2.3, 24)
    return z + b.kraj(0.4, 0.6)


def suton_(M, K):
    kuca(M); namjestaj(M); return [(-10.95, -1.3, -7.5, 3.65), (-7.6, 8.1, -4.35, 4.35)]


KUCE = dict(zora=zora, rosa=rosa, jutro=jutro, prisoje=prisoje, podne=podne, hlad=hlad, zavjetrina=zavjetrina, predah=predah, suton=suton_, sumrak=sumrak, mjesecina=mjesecina, ponoc=ponoc)


def napravi(ime):
    ocisti(); M = jos_materijala(materijali()); zone = KUCE[ime](M, col('KUCA')); return M, zone
