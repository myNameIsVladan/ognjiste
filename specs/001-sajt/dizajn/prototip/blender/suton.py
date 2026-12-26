# Kuća „Suton“: moderna prizemna, ~98 m² neto. Metri, X = dužina (zapad je minus), Y = dubina (jug je minus).
import sys, os, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alat import *

POD = 0.36                 # kota poda
YS, YN = -3.8, 3.8         # spoljne ravni konstrukcije
XZ, XI = -7.5, 7.5         # zapadni i istočni zid
LODJA = -10.1              # kraj krova nad terasom
STREHA = POD + 2.72        # visina zida na strehi
NAGIB = math.radians(35)
T = math.tan(NAGIB)
SLJEME = STREHA + 3.8 * T


def krov_z(y, d=0.0):
    """Visina donje ravni krova na dubini y, pomjerena po normali za d."""
    return SLJEME - abs(y) * T + d / math.cos(NAGIB)


def suva_trava():
    """Suva livadska trava: zelenkasta pri zemlji, zlatna na vrhu, propušta svjetlo."""
    m, nt, b = nov('suva_trava'); N, L = nt.nodes, nt.links
    a = N.new('ShaderNodeAttribute'); a.attribute_name = 'visina'
    r = N.new('ShaderNodeValToRGB'); L.new(a.outputs['Fac'], r.inputs[0])
    e = r.color_ramp.elements; e[0].color = (0.075, 0.062, 0.022, 1); e[1].color = (0.62, 0.42, 0.19, 1)
    q = e.new(0.35); q.color = (0.30, 0.205, 0.075, 1); q = e.new(0.72); q.color = (0.50, 0.325, 0.125, 1)
    oi = N.new('ShaderNodeObjectInfo'); t2 = N.new('ShaderNodeAttribute'); t2.attribute_name = 'ton'
    h = N.new('ShaderNodeHueSaturation'); L.new(r.outputs[0], h.inputs['Color'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.485; mr.inputs['To Max'].default_value = 0.525; L.new(oi.outputs['Random'], mr.inputs['Value']); L.new(mr.outputs[0], h.inputs['Hue'])
    mv = N.new('ShaderNodeMapRange'); mv.inputs['To Min'].default_value = 0.65; mv.inputs['To Max'].default_value = 1.25; L.new(t2.outputs['Fac'], mv.inputs['Value']); L.new(mv.outputs[0], h.inputs['Value'])
    d = N.new('ShaderNodeBsdfDiffuse'); tr = N.new('ShaderNodeBsdfTranslucent'); L.new(h.outputs[0], d.inputs[0]); L.new(h.outputs[0], tr.inputs[0])
    x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = 0.42; L.new(d.outputs[0], x.inputs[1]); L.new(tr.outputs[0], x.inputs[2])
    N.remove(b); L.new(x.outputs[0], N['Material Output'].inputs[0])
    return m


def vlati(mat, c, k, n=84):
    """Jedan busen: savijene vlati različite visine, poneka sa klasom."""
    v, f, vis, ton = [], [], [], []
    for _ in range(n):
        r = 0.17 * math.sqrt(rnd.random()); a = rnd.uniform(0, 6.283); x, y = r * math.cos(a), r * math.sin(a)
        L = rnd.uniform(0.22, 0.60) if rnd.random() < 0.72 else rnd.uniform(0.55, 0.86)
        s = a + rnd.gauss(0, 0.9); nag = rnd.uniform(0.05, 0.38); sav = rnd.uniform(0.15, 1.05) * (1.0 if L < 0.55 else 0.55)
        w = rnd.uniform(0.0011, 0.0026); bx, by = -math.sin(s), math.cos(s); t = rnd.random(); klas = L > 0.55 and rnd.random() < 0.7
        px, pz, ug = 0.0, 0.0, nag; seg = 5; p0 = len(v)
        for i in range(seg + 1):
            u = i / seg
            ww = w * (1 - 0.75 * u) if not klas else w * (0.55 if u < 0.75 else 1.9 if u < 0.95 else 0.3)
            cx, cy = x + math.cos(s) * px, y + math.sin(s) * px
            v += [(cx - bx * ww, cy - by * ww, pz), (cx + bx * ww, cy + by * ww, pz)]; vis += [min(1, pz / 0.62)] * 2
            px += math.sin(ug) * L / seg; pz += math.cos(ug) * L / seg; ug += sav / seg
        for i in range(seg):
            q = p0 + i * 2; f.append((q, q + 1, q + 3, q + 2)); ton.append(t)
    me = bpy.data.meshes.new(f'busen_{k}'); me.from_pydata(v, [], f)
    me.attributes.new('visina', 'FLOAT', 'POINT').data.foreach_set('value', vis); me.attributes.new('ton', 'FLOAT', 'FACE').data.foreach_set('value', ton)
    me.materials.append(mat); o = bpy.data.objects.new(f'busen_{k}', me); c.objects.link(o)


def materijali():
    M = {}
    M['fasada'] = pbr('fasada', 'oak_wood_planks', 0.42, hue=0.505, sat=1.12, val=0.74, raspon=0.26, rough=(0.45, 0.95), nor=0.9, rot=math.pi / 2)
    M['plafon'] = pbr('plafon', 'silver_oak_veneer_01', 0.5, sat=0.80, val=0.80, raspon=0.12, rough=(0.4, 0.8), nor=0.5, rot=math.pi / 2)
    M['pod'] = pbr('pod', 'oak_veneer_01', 0.55, sat=0.78, val=1.02, raspon=0.13, rough=(0.28, 0.62), nor=0.6)
    M['deka'] = pbr('deka', 'white_oak_veneer', 0.6, sat=0.75, val=1.12, raspon=0.18, rough=(0.5, 0.95), nor=1.0)
    M['hrast'] = pbr('hrast', 'oak_veneer_01', 0.8, sat=0.82, val=0.98, raspon=0.05, rough=(0.35, 0.7), nor=0.5)
    M['tamni_hrast'] = pbr('tamni_hrast', 'white_oak_veneer', 0.8, sat=0.8, val=0.42, raspon=0.06, rough=(0.35, 0.7), nor=0.5)
    M['malter'] = pbr('malter', 'painted_plaster_wall', 0.35, sat=0.12, val=1.85, rough=(0.75, 1.0), nor=0.28, boja=(1.0, 0.985, 0.96))
    M['beton'] = pbr('beton', 'concrete_wall_008', 0.4, sat=0.3, val=1.0, rough=(0.55, 0.95), nor=0.8)
    M['lan'] = pbr('lan', 'rough_linen', 2.2, sat=0.0, val=1.12, rough=(0.8, 1.0), nor=0.9, boja=(0.80, 0.745, 0.66), sheen=0.25)
    M['lan_taman'] = pbr('lan_taman', 'rough_linen', 2.5, sat=0.0, val=0.55, rough=(0.8, 1.0), nor=0.7, boja=(0.62, 0.42, 0.28), sheen=0.25)
    M['tepih'] = pbr('tepih', 'rough_linen', 0.9, sat=0.0, val=1.35, rough=(0.9, 1.0), nor=1.6, boja=(0.72, 0.67, 0.59), sheen=0.4)
    M['lim'] = cist('lim', (0.018, 0.0185, 0.020), 0.55, metal=0.0, talas=0.10, sum_r=0.08)
    M['alu'] = cist('alu', (0.016, 0.0165, 0.018), 0.38, sum_r=0.05)
    M['celik'] = cist('celik', (0.012, 0.012, 0.013), 0.5, sum_r=0.1)
    M['kamen'] = cist('kamen', (0.055, 0.052, 0.05), 0.32, sum_r=0.1)
    M['kaljeno'] = cist('kaljeno', (0.55, 0.53, 0.5), 0.3, metal=1.0, sum_r=0.06)
    M['keramika'] = cist('keramika', (0.62, 0.58, 0.52), 0.55, sum_r=0.12)
    for k in ('lim', 'alu'): M[k].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.33
    M['staklo'] = staklo()
    M['sljunak'] = pbr('sljunak', 'gravel_floor_02', 0.9, sat=0.6, val=0.8, rough=(0.7, 1), nor=1.5)
    M['trava'] = suva_trava()
    M['sijalica'] = svijetli('sijalica', (1.0, 0.80, 0.56), 24)
    M['led'] = svijetli('led', (1.0, 0.80, 0.56), 13)
    z = nov('zavjesa'); m, nt, b = z
    tr = nt.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (0.86, 0.82, 0.75, 1)
    df = nt.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value = (0.84, 0.80, 0.73, 1)
    tp = nt.nodes.new('ShaderNodeBsdfTransparent')
    m1 = nt.nodes.new('ShaderNodeMixShader'); m1.inputs[0].default_value = 0.5
    m2 = nt.nodes.new('ShaderNodeMixShader'); m2.inputs[0].default_value = 0.22
    nt.links.new(df.outputs[0], m1.inputs[1]); nt.links.new(tr.outputs[0], m1.inputs[2])
    nt.links.new(m1.outputs[0], m2.inputs[1]); nt.links.new(tp.outputs[0], m2.inputs[2])
    nt.links.new(m2.outputs[0], nt.nodes['Material Output'].inputs[0])
    M['zavjesa'] = m
    return M


# otvori na dugim zidovima: (x0, x1, z0, z1) od kote poda
JUG = [(-7.0, -1.9, 0.0, 2.35), (1.05, 2.75, 0.0, 2.35), (4.75, 6.45, 0.0, 2.35)]
ISTOK = (-2.75, -1.55, 0.0, 2.35)
SJEVER = [(-4.3, -1.3, 1.05, 1.75), (0.55, 1.65, 0.0, 2.35), (3.0, 4.0, 1.5, 2.35)]


def dijelovi(u0, u1, z0, z1, otvori):
    """Uspravna traka bez otvora: vraća z-intervale."""
    r = [(z0, z1)]
    for a, b, c, d in otvori:
        if u1 > a + 1e-4 and u0 < b - 1e-4:
            n = []
            for p, q in r:
                if d <= p or c >= q:
                    n.append((p, q)); continue
                if c > p: n.append((p, c))
                if d < q: n.append((d, q))
            r = n
    return r


def kuca(M):
    K = col('KUCA')
    Kt, Kk, Kz, Kr, Ks, Ku = (col(n, K) for n in ('temelj', 'konstrukcija', 'fasada_', 'krov', 'stolarija', 'unutra'))
    otv = lambda L: [(a, b, POD + c, POD + d) for a, b, c, d in L]
    oj, os_ = otv(JUG), otv(SJEVER)

    # --- temelj i pod
    d = Dio('temelj', M['beton'], Kt, 0.008)
    d.kvadar(XZ + 0.06, XI - 0.06, YS + 0.06, YN - 0.06, -0.6, POD - 0.03)
    d.gotovo()
    d = Dio('pod', M['pod'], Ku, 0.0012, seg=1)
    y = YS + 0.28
    while y < YN - 0.28:
        x = XZ + 0.1 - rnd.random() * 1.8
        w = 0.19
        while x < XI - 0.28:
            l = rnd.uniform(1.6, 2.4)
            d.kvadar(max(x, XZ + 0.1), min(x + l - 0.0015, XI - 0.28), y, min(y + w - 0.0015, YN - 0.28), POD - 0.02, POD)
            x += l
        y += w
    d.gotovo()

    # --- zidovi (malter iznutra)
    d = Dio('zidovi', M['malter'], Kk, 0.004)
    for (y0, y1, L) in ((YS + 0.03, YS + 0.28, oj), (YN - 0.28, YN - 0.03, os_)):
        xs = sorted({XZ + 0.0, XI - 0.0} | {v for o in L for v in o[:2]})
        for a, b in zip(xs, xs[1:]):
            for p, q in dijelovi(a, b, POD - 0.02, krov_z(3.52) + 0.01, L):       # do plafona, inače ostaje crn procjep u uglu
                d.kvadar(a, b, y0, y1, p, q, (0, 0, 1), 0.5)
    zab = [(YS + 0.03, POD - 0.02), (YN - 0.03, POD - 0.02), (YN - 0.03, krov_z(3.77)), (0, krov_z(0)), (YS + 0.03, krov_z(3.77))]
    ia, ib = ISTOK[0], ISTOK[1]; iz = POD + ISTOK[3]
    for poly in ([(YS + 0.03, POD - 0.02), (ia, POD - 0.02), (ia, krov_z(ia)), (YS + 0.03, krov_z(3.77))],
                 [(ia, iz), (ib, iz), (ib, krov_z(ib)), (ia, krov_z(ia))],
                 [(ib, POD - 0.02), (YN - 0.03, POD - 0.02), (YN - 0.03, krov_z(3.77)), (0, krov_z(0)), (ib, krov_z(ib))]):
        d.profil(poly, XI - 0.28, XI - 0.03, 0.5)
    un = [(YS + 0.28, POD), (YN - 0.28, POD), (YN - 0.28, krov_z(3.52)), (0, krov_z(0)), (YS + 0.28, krov_z(3.52))]
    # pregrada dnevnog dijela sa vratima u hodnik (hodnik y -0.1..1.0)
    d.profil([(YS + 0.28, POD), (0.0, POD), (0.0, krov_z(0)), (YS + 0.28, krov_z(3.52))], -0.2, -0.08, 0.5)
    d.profil([(0.92, POD), (YN - 0.28, POD), (YN - 0.28, krov_z(3.52)), (0.92, krov_z(0.92))], -0.2, -0.08, 0.5)
    d.profil([(0.0, POD + 2.35), (0.92, POD + 2.35), (0.92, krov_z(0.92)), (0.0, krov_z(0))], -0.2, -0.08, 0.5)
    pl = POD + 2.6
    d.kvadar(-0.08, XI - 0.28, -0.18, -0.06, POD, pl, (0, 0, 1), 0.5)
    d.kvadar(-0.08, XI - 0.28, 1.04, 1.16, POD, pl, (0, 0, 1), 0.5)
    d.kvadar(3.72, 3.84, YS + 0.28, -0.18, POD, pl, (0, 0, 1), 0.5)
    for x in (2.0, 5.0):
        d.kvadar(x, x + 0.12, 1.16, YN - 0.28, POD, pl, (0, 0, 1), 0.5)
    d.kvadar(-0.08, XI - 0.28, YS + 0.28, YN - 0.28, pl, pl + 0.1, (1, 0, 0), 0.5)
    d.gotovo()

    # --- fasada: uspravne daske različite širine
    d = Dio('fasada', M['fasada'], Kz, 0.0022)
    deb = 0.026
    def niz(a, b):
        r, u = [], a
        while u < b - 0.02:
            w = rnd.choice((0.092, 0.118, 0.118, 0.144))
            r.append((u, min(u + w, b))); u += w + 0.007
        return r
    for lice, L, xx in ((YS, oj, (XZ, XI)), (YN, os_, (LODJA + 0.16, XI))):
        s = -1 if lice < 0 else 1
        for a, b in niz(*xx):
            for p, q in dijelovi(a, b, POD - 0.16, krov_z(3.8) - 0.015, L):
                if q - p > 0.03:
                    d.daska(a, b, p, q, q, min(lice, lice + s * deb), max(lice, lice + s * deb), 'x')
    for a, b in niz(YS - deb, YN + deb):
        if b > ISTOK[0] and a < ISTOK[1]:
            d.daska(a, b, POD + ISTOK[3], krov_z(a) - 0.015, krov_z(b) - 0.015, XI, XI + deb, 'y')
        else:
            d.daska(a, b, POD - 0.16, krov_z(a) - 0.015, krov_z(b) - 0.015, XI, XI + deb, 'y')
    # unutrašnja strana lođe na sjeveru
    for a, b in niz(LODJA + 0.16, XZ - 0.02):
        d.daska(a, b, POD - 0.05, krov_z(3.6) - 0.02, krov_z(3.6) - 0.02, YN - 0.20, YN - 0.175, 'x')
    d.gotovo()
    d = Dio('lodja_zid', M['alu'], Kk, 0.003)
    d.kvadar(LODJA + 0.16, XZ, YN - 0.172, YN - 0.002, POD - 0.2, krov_z(3.8) - 0.02)
    d.kvadar(LODJA + 0.13, LODJA + 0.16, YN - 0.205, YN + 0.03, POD - 0.2, krov_z(3.8) - 0.02)
    d.gotovo()

    # --- krov: lim sa stojećim falcom
    d = Dio('krov_lim', M['lim'], Kr, 0.004)
    ys = 3.8 + 0.07
    a0, a1 = 0.03, 0.30
    for s in (-1, 1):
        poly = [(s * ys, krov_z(ys, a0)), (0, krov_z(0, a0)), (0, krov_z(0, a1)), (s * ys, krov_z(ys, a1))]
        d.profil(poly if s > 0 else poly[::-1], LODJA, XI + 0.06, 0.5)
        x = LODJA + 0.012
        while x <= XI + 0.06:
            d.greda((x, s * ys, krov_z(ys, a1 + 0.012)), (x, s * 0.03, krov_z(0.03, a1 + 0.012)), 0.008, 0.028, (0, 0, 1), 0.5)
            x += 0.4735
        # skriveni oluk: tanka sjenka na strehi
        d.kvadar(LODJA, XI + 0.06, min(s * ys, s * (ys + 0.012)), max(s * ys, s * (ys + 0.012)), krov_z(ys, a0) - 0.03, krov_z(ys, a1) + 0.012, None, 0.5)
    d.greda((LODJA - 0.005, 0, krov_z(0, a1) + 0.0), (XI + 0.065, 0, krov_z(0, a1) + 0.0), 0.16, 0.03, (0, 0, 1), 0.5)
    for y in (2.6,):
        x = 5.4 + 0.6
        d.greda((x, y, krov_z(y, a1) - 0.05), (x, y, krov_z(y, a1) + 0.45), 0.11, 0.11, (1, 0, 0), 0.5)
    d.gotovo()

    # --- plafon od hrastovih dasaka, prelazi iz dnevnog dijela na lođu
    d = Dio('plafon', M['plafon'], Kr, 0.0015, seg=1)
    for s in (-1, 1):
        L = 3.6 / math.cos(NAGIB)
        k, w = 0.0, 0.118
        while k < L - 0.05:
            y0, y1 = s * k * math.cos(NAGIB), s * (k + w) * math.cos(NAGIB)
            for x0, x1 in ((LODJA + 0.02, XZ - 0.04), (XZ + 0.06, -0.2)):
                x = x0
                while x < x1 - 0.01:
                    l = min(rnd.uniform(1.8, 3.4), x1 - x)
                    ym = (y0 + y1) / 2
                    d.greda((x, ym, krov_z(ym, 0.005)), (x + l - 0.001, ym, krov_z(ym, 0.005)), w, 0.018, (0, -s * -math.sin(NAGIB), math.cos(NAGIB)))
                    x += l
            k += w + 0.006
    d.gotovo()

    # --- stolarija
    d = Dio('okviri', M['alu'], Ks, 0.0025)
    g = Dio('stakla', M['staklo'], Ks)
    def ram(x0, x1, z0, z1, lice, podjele, sprat=0.06):
        s = -1 if lice < 0 else 1
        f0, f1 = sorted((lice + s * 0.045, lice - s * 0.16))
        k = 0.055
        d.kvadar(x0, x1, f0, f1, z1 - k, z1, None, 0.5); d.kvadar(x0, x1, f0, f1, z0 - 0.02, z0 + 0.035, None, 0.5)
        d.kvadar(x0, x0 + k, f0, f1, z0, z1, None, 0.5); d.kvadar(x1 - k, x1, f0, f1, z0, z1, None, 0.5)
        c = lice - s * 0.09
        for i in range(1, podjele):
            x = x0 + (x1 - x0) * i / podjele
            d.kvadar(x - 0.032, x + 0.032, c - 0.035, c + 0.035, z0, z1, None, 0.5)
        g.kvadar(x0 + 0.03, x1 - 0.03, c - 0.002, c + 0.002, z0 + 0.01, z1 - 0.02, None, 0.5)
    for (a, b, z0, z1), n in zip(oj, (3, 1, 1)):
        ram(a, b, z0, z1, YS, n)
    ram(*os_[0], YN, 1); ram(*os_[2], YN, 1)
    # ulazna vrata
    a, b, z0, z1 = os_[1]
    d.kvadar(a, b, YN - 0.14, YN + 0.04, z1 - 0.05, z1, None, 0.5); d.kvadar(a, a + 0.05, YN - 0.14, YN + 0.04, z0, z1, None, 0.5); d.kvadar(b - 0.05, b, YN - 0.14, YN + 0.04, z0, z1, None, 0.5)
    v = Dio('vrata', M['tamni_hrast'], Ks, 0.003); v.kvadar(a + 0.05, b - 0.05, YN - 0.09, YN - 0.03, z0, z1 - 0.05); v.gotovo()

    # istočni prozor
    a, b, k, z0, z1 = ISTOK[0], ISTOK[1], 0.055, POD, POD + ISTOK[3]
    for q in ((a, b, z1 - k, z1), (a, b, z0 - 0.02, z0 + 0.035), (a, a + k, z0, z1), (b - k, b, z0, z1)):
        d.kvadar(XI - 0.16, XI + 0.045, *q, None, 0.5)
    g.kvadar(XI - 0.092, XI - 0.088, a + 0.03, b - 0.03, z0 + 0.01, z1 - 0.02, None, 0.5)
    # oluci na uglovima, kvaka, lampa kraj ulaza i betonski prag
    for x in (XI - 0.12, XZ + 0.10):
        for s in (-1, 1):
            if s < 0 and x < 0: continue
            y = s * 3.87
            d.kvadar(x - 0.04, x + 0.04, y - 0.035, y + 0.035, 0.05, krov_z(3.85) + 0.02, None, 0.5)
    a, b, z0, z1 = os_[1]
    d.kvadar(a + 0.12, a + 0.145, YN - 0.03, YN + 0.035, z0 + 0.75, z0 + 1.65, None, 0.5)
    d.kvadar(b + 0.22, b + 0.30, YN + 0.026, YN + 0.09, z0 + 1.75, z0 + 2.05, None, 0.5)
    pr = Dio('prag', M['beton'], Kt, 0.008); pr.kvadar(a - 0.35, b + 0.35, YN + 0.03, YN + 1.25, -0.2, POD - 0.17); pr.kvadar(a - 0.1, b + 0.1, YN + 0.03, YN + 0.40, POD - 0.17, POD - 0.03); pr.gotovo()

    # zastakljeni zapadni zabat
    X = XZ
    zp = POD + 2.35
    yy = [-3.5, -1.75, 0.0, 1.75, 3.5]
    for y in yy:
        t = krov_z(abs(y) if y else 0.02) - 0.02
        d.kvadar(X - 0.04, X + 0.06, y - 0.032, y + 0.032, POD - 0.02, t, None, 0.5)
    d.kvadar(X - 0.05, X + 0.07, -3.55, 3.55, zp - 0.05, zp + 0.05, None, 0.5)
    d.kvadar(X - 0.05, X + 0.07, -3.55, 3.55, POD - 0.03, POD + 0.035, None, 0.5)
    for s in (-1, 1):
        d.greda((X + 0.01, s * 3.62, krov_z(3.62) - 0.05), (X + 0.01, 0, krov_z(0) - 0.05), 0.11, 0.08, (0, 0, 1), 0.5)
        d.kvadar(X - 0.05, X + 0.07, min(s * 3.5, s * 3.8), max(s * 3.5, s * 3.8), POD - 0.2, krov_z(3.8), None, 0.5)
    g.profil([(-3.5, POD + 0.02), (3.5, POD + 0.02), (3.5, krov_z(3.5) - 0.03), (0, krov_z(0) - 0.05), (-3.5, krov_z(3.5) - 0.03)], X + 0.008, X + 0.012, 0.5)
    # čelični stub lođe i portal
    d.kvadar(LODJA + 0.08, LODJA + 0.16, YS + 0.02, YS + 0.10, POD - 0.06, krov_z(3.75), None, 0.5)
    d.gotovo(); g.gotovo()

    # --- terasa
    d = Dio('terasa', M['deka'], Kt, 0.004)
    y = -7.4
    while y < 3.55:
        x0 = LODJA - 0.75
        x1 = -1.4 if y < YS - 0.05 else XZ - 0.05
        x = x0
        while x < x1 - 0.02:
            l = min(rnd.uniform(2.4, 4.0), x1 - x)
            d.kvadar(x, x + l - 0.004, y, y + 0.138, POD - 0.065, POD - 0.037)
            x += l
        y += 0.144
    # čela i dva stepenika
    d.kvadar(LODJA - 0.78, -1.38, -7.43, -7.403, POD - 0.20, POD - 0.037)
    d.kvadar(LODJA - 0.777, LODJA - 0.752, -7.40, 3.56, POD - 0.20, POD - 0.037)
    d.kvadar(-1.398, -1.372, -7.40, YS - 0.03, POD - 0.20, POD - 0.037)
    for i in range(3):
        d.kvadar(-8.6, -4.2, -7.80 + i * 0.125, -7.68 + i * 0.125, 0.115, 0.143)
    d.kvadar(-8.6, -4.2, -7.82, -7.795, 0.0, 0.143)
    d.gotovo()
    d = Dio('sjenka_terase', M['celik'], Kt)
    d.kvadar(LODJA - 0.6, -1.5, -7.25, YS, -0.1, POD - 0.075); d.kvadar(LODJA - 0.6, XZ, YS, 3.5, -0.1, POD - 0.075)
    d.gotovo()
    # rasvjeta: LED u sljemenu i male zidne lampe
    d = Dio('led', M['led'], Kr); d.kvadar(XZ + 0.3, -0.4, -0.012, 0.012, krov_z(0) - 0.085, krov_z(0) - 0.08); d.gotovo()
    d = Dio('led_kuciste', M['alu'], Kr); d.kvadar(XZ + 0.28, -0.38, -0.025, 0.025, krov_z(0) - 0.079, krov_z(0) - 0.03); d.gotovo()
    return K


# ---------- namještaj ----------
def jastuk(ime, sx, sy, sz, M, c, loc, rot=(0, 0, 0), naduv=0.35, n=28, nabor=0.012, ostro=(5, 0.42)):
    """Meki jastuk: ispupčen u sredini, stisnut po šavu, sa blagim naborima."""
    from mathutils import noise
    v, f, uv = [], [], []
    seed = rnd.random() * 100
    for side in (1, -1):
        for j in range(n + 1):
            for i in range(n + 1):
                u, w = i / n * 2 - 1, j / n * 2 - 1
                e = max(0.0, (1 - abs(u) ** ostro[0])) ** ostro[1] * max(0.0, (1 - abs(w) ** ostro[0])) ** ostro[1]
                k = 1 - 0.035 * (abs(u) ** 3 * (1 - w * w) + 0)
                k2 = 1 - 0.035 * (abs(w) ** 3 * (1 - u * u))
                z = side * sz / 2 * (e * (1 - naduv) + naduv * e * (1 - u * u * 0.55) * (1 - w * w * 0.55))
                z += e * nabor * noise.noise(Vector((u * 2.2 + seed, w * 2.2, side * 3.0)))
                v.append((u * sx / 2 * (1 - 0.02 * (1 - e)) * (2 - k2 if False else 1), w * sy / 2, z))
    m = (n + 1) ** 2
    for s in (0, 1):
        for j in range(n):
            for i in range(n):
                a = s * m + j * (n + 1) + i
                q = (a, a + 1, a + n + 2, a + n + 1)
                f.append(q if s == 0 else q[::-1])
    me = bpy.data.meshes.new(ime); me.from_pydata(v, [], f)
    ul = me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            ul.data[li].uv = (co.x + seed, co.y)
    me.attributes.new('ton', 'FLOAT', 'FACE')
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0008); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(M)
    o = bpy.data.objects.new(ime, me); c.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o


def cijev(ime, tacke, r, M, c, ciklicno=False, taper=None):
    cu = bpy.data.curves.new(ime, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True; cu.resolution_u = 10
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(tacke) - 1); s.use_cyclic_u = ciklicno
    for i, (p, t) in enumerate(zip(s.bezier_points, tacke)):
        p.co = t; p.handle_left_type = p.handle_right_type = 'AUTO'
        p.radius = taper[i] if taper else 1
    cu.materials.append(M)
    o = bpy.data.objects.new(ime, cu); c.objects.link(o)
    return o


def stolica(M, c, x, y, rz):
    e = bpy.data.objects.new('stolica', None); c.objects.link(e)
    P = []
    z = 0.44
    for sx in (-1, 1):
        P.append(cijev('noga_p', [(sx * 0.235, -0.215, 0), (sx * 0.222, -0.20, 0.25), (sx * 0.215, -0.19, 0.655)], 0.0165, M['hrast'], c, taper=[0.7, 1.0, 0.85]))
        P.append(cijev('noga_z', [(sx * 0.215, 0.235, 0), (sx * 0.20, 0.205, 0.30), (sx * 0.215, 0.235, 0.70)], 0.0165, M['hrast'], c, taper=[0.7, 1.05, 0.85]))
        P.append(cijev('prečka', [(sx * 0.217, -0.195, 0.41), (sx * 0.20, 0.205, 0.41)], 0.012, M['hrast'], c))
    P.append(cijev('prečka2', [(-0.217, -0.195, 0.415), (0.217, -0.195, 0.415)], 0.012, M['hrast'], c))
    P.append(cijev('prečka3', [(-0.20, 0.205, 0.40), (0.20, 0.205, 0.40)], 0.012, M['hrast'], c))
    P.append(cijev('naslon', [(-0.275, -0.20, 0.665), (-0.29, 0.02, 0.675), (-0.21, 0.225, 0.70), (0, 0.295, 0.715), (0.21, 0.225, 0.70), (0.29, 0.02, 0.675), (0.275, -0.20, 0.665)], 0.0155, M['hrast'], c, taper=[0.8, 1, 1.25, 1.45, 1.25, 1, 0.8]))
    P.append(jastuk('sjediste', 0.46, 0.44, 0.045, M['lan_taman'], c, (0, 0, z), n=12, nabor=0.003))
    for o in P:
        o.parent = e
    e.location = (x, y, POD); e.rotation_euler = (0, 0, rz)


def zavjesa(M, c, x0, x1, y, z0, z1, osa='x', gust=9):
    n = int((x1 - x0) * 90); v, f = [], []
    ph = rnd.random() * 9
    for j in range(7):
        t = j / 6
        for i in range(n + 1):
            u = i / n; a = (x1 - x0) * u * gust * 2 * math.pi / 1.0 + ph
            amp = 0.032 + 0.018 * (1 - t) + 0.008 * math.sin(u * 13 + ph)
            d = math.sin(a + 0.7 * math.sin(u * 5 + ph + t)) * amp
            p = (x0 + (x1 - x0) * u + 0.012 * math.cos(a) * (1 - t), y + d, z0 + (z1 - z0) * t)
            v.append(p if osa == 'x' else (p[1], p[0], p[2]))
    for j in range(6):
        for i in range(n):
            a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    me = bpy.data.meshes.new('zavjesa'); me.from_pydata(v, [], f)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(M['zavjesa']); o = bpy.data.objects.new('zavjesa', me); c.objects.link(o)


def viseca(M, c, x, y, z):
    """Lampa: tanak kabl i spljoštena kapa od kaljenog čelika."""
    cijev('kabl', [(x, y, z + 0.12), (x, y, krov_z(y) - 0.02)], 0.0025, M['celik'], c)
    prof = [(0.018, 0.12), (0.03, 0.115), (0.06, 0.095), (0.13, 0.055), (0.17, 0.0), (0.165, 0.0), (0.125, 0.048), (0.055, 0.088), (0.015, 0.1)]
    n = 48; v, f = [], []
    for r, h in prof:
        for k in range(n):
            a = 2 * math.pi * k / n; v.append((x + r * math.cos(a), y + r * math.sin(a), z + h))
    for j in range(len(prof) - 1):
        for k in range(n):
            f.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    me = bpy.data.meshes.new('kapa'); me.from_pydata(v, [], f)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(M['celik']); o = bpy.data.objects.new('kapa', me); c.objects.link(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(x, y, z + 0.045), segments=24, ring_count=12)
    b = bpy.context.object; b.data.materials.append(M['sijalica'])
    for q in list(b.users_collection): q.objects.unlink(b)
    c.objects.link(b)
    l = bpy.data.lights.new('lampa', 'SPOT'); l.energy = 55; l.color = (1.0, 0.82, 0.62); l.spot_size = math.radians(140); l.spot_blend = 0.9; l.shadow_soft_size = 0.05
    lo = bpy.data.objects.new('lampa', l); lo.location = (x, y, z + 0.01); c.objects.link(lo)


def ognjiste(M, c):
    """Peć na drva: čelik, staklo, vatra i dimnjak kroz krov."""
    x, y = -0.62, -1.75
    d = Dio('pec', M['celik'], c, 0.004)
    z = POD
    d.kvadar(x - 0.30, x + 0.30, y - 0.52, y + 0.52, z + 0.02, z + 0.10)       # postolje
    d.kvadar(x - 0.28, x + 0.28, y - 0.50, y + 0.50, z + 0.10, z + 0.40)       # niša za drva: donji dio
    # ložište: kutija sa otvorom prema zapadu
    a, b = z + 0.44, z + 1.06
    d.kvadar(x - 0.283, x + 0.283, y - 0.503, y + 0.503, a, a + 0.05); d.kvadar(x - 0.283, x + 0.283, y - 0.503, y + 0.503, b - 0.06, b)
    d.kvadar(x - 0.28, x + 0.28, y - 0.50, y - 0.44, a + 0.01, b - 0.01); d.kvadar(x - 0.28, x + 0.28, y + 0.44, y + 0.50, a + 0.01, b - 0.01); d.kvadar(x + 0.22, x + 0.277, y - 0.49, y + 0.49, a + 0.01, b - 0.01)
    d.kvadar(x - 0.299, x - 0.28, y - 0.43, y + 0.43, a + 0.031, a + 0.065); d.kvadar(x - 0.299, x - 0.28, y - 0.43, y + 0.43, b - 0.075, b - 0.041)
    d.kvadar(x - 0.30, x - 0.28, y - 0.46, y - 0.425, a + 0.03, b - 0.04); d.kvadar(x - 0.30, x - 0.28, y + 0.425, y + 0.46, a + 0.03, b - 0.04)
    d.gotovo()
    k = Dio('kamen_peci', M['kamen'], c, 0.004); k.kvadar(x - 0.62, x + 0.36, y - 0.85, y + 0.85, z, z + 0.018); k.gotovo()
    g = Dio('staklo_peci', M['staklo'], c); g.kvadar(x - 0.292, x - 0.288, y - 0.43, y + 0.43, a + 0.06, b - 0.07); g.gotovo()
    # dimnjak
    bpy.ops.mesh.primitive_cylinder_add(radius=0.085, depth=krov_z(y) - b + 0.02, location=(x + 0.05, y, (krov_z(y) + b) / 2), vertices=64)
    o = bpy.context.object
    bpy.ops.mesh.primitive_cylinder_add(radius=0.125, depth=1.5, location=(x + 0.05, y, krov_z(y, 0.3) + 0.55), vertices=64)
    o2 = bpy.context.object
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.03, location=(x + 0.05, y, krov_z(y, 0.3) + 1.36), vertices=64)
    o3 = bpy.context.object
    for q in (o, o2, o3):
        for cc in list(q.users_collection): cc.objects.unlink(q)
        c.objects.link(q); q.data.materials.append(M['celik'])
        for p in q.data.polygons: p.use_smooth = len(p.vertices) == 4
    # cjepanice
    L = Dio('drva', M['tamni_hrast'], c, 0.01)
    for i, (dy, dz, r) in enumerate(((-0.12, 0.09, 0.2), (0.1, 0.09, -0.15), (0.0, 0.17, 0.35))):
        L.greda((x - 0.02 - 0.03 * i, y + dy - 0.2, a + dz), (x + 0.05, y + dy + 0.2, a + dz + 0.02 * i), 0.09, 0.085)
    L.gotovo()
    # plamen: tanke zakrivljene površine sa sopstvenim svjetlom
    m, nt, bs = nov('plamen'); N, Lk = nt.nodes, nt.links
    N.remove(bs)
    tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; no.inputs['Detail'].default_value = 4; no.inputs['Distortion'].default_value = 1.2
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.2, 0.7, 1)
    sx = N.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['UV'], mp.inputs[0]); Lk.new(mp.outputs[0], no.inputs['Vector']); Lk.new(tc.outputs['UV'], sx.inputs[0])
    e1 = N.new('ShaderNodeMath'); e1.operation = 'MULTIPLY_ADD'; e1.inputs[1].default_value = -1.0; Lk.new(sx.outputs[1], e1.inputs[0]); Lk.new(no.outputs[0], e1.inputs[2])
    # sužavanje po stranama
    ab = N.new('ShaderNodeMath'); ab.operation = 'PINGPONG'; ab.inputs[1].default_value = 0.5; Lk.new(sx.outputs[0], ab.inputs[0])
    e2 = N.new('ShaderNodeMath'); e2.operation = 'ADD'; Lk.new(e1.outputs[0], e2.inputs[0]); Lk.new(ab.outputs[0], e2.inputs[1])
    rp = N.new('ShaderNodeValToRGB'); Lk.new(e2.outputs[0], rp.inputs[0])
    cr = rp.color_ramp; cr.elements[0].position = 0.42; cr.elements[0].color = (0, 0, 0, 1); cr.elements[1].position = 0.95; cr.elements[1].color = (1, 0.78, 0.36, 1)
    q = cr.elements.new(0.58); q.color = (0.75, 0.13, 0.012, 1)
    em = N.new('ShaderNodeEmission'); em.inputs[1].default_value = 26; Lk.new(rp.outputs[0], em.inputs[0])
    tr = N.new('ShaderNodeBsdfTransparent'); ad = N.new('ShaderNodeAddShader'); Lk.new(em.outputs[0], ad.inputs[0]); Lk.new(tr.outputs[0], ad.inputs[1]); Lk.new(ad.outputs[0], N['Material Output'].inputs[0])
    for i in range(4):
        w, h = 0.62 - i * 0.08, 0.40 - i * 0.03
        v, f, uvs = [], [], []
        for j in range(9):
            for kk in range(9):
                uu, vv = kk / 8, j / 8
                v.append((x + 0.10 - i * 0.075 + 0.04 * math.sin(uu * 6 + i), y - w / 2 + w * uu + 0.03 * math.sin(vv * 5 + i * 2), a + 0.12 + h * vv)); uvs.append((uu, vv))
        for j in range(8):
            for kk in range(8):
                t = j * 9 + kk; f.append((t, t + 1, t + 10, t + 9))
        me = bpy.data.meshes.new('plamen'); me.from_pydata(v, [], f); ul = me.uv_layers.new(name='UVMap')
        for lp in me.loops: ul.data[lp.index].uv = uvs[lp.vertex_index]
        for p in me.polygons: p.use_smooth = True
        me.materials.append(m); o = bpy.data.objects.new('plamen', me); c.objects.link(o); o.visible_shadow = False
    l = bpy.data.lights.new('vatra', 'AREA'); l.energy = 45; l.color = (1.0, 0.42, 0.13); l.shape = 'RECTANGLE'; l.size = 0.7; l.size_y = 0.35
    lo = bpy.data.objects.new('vatra', l); lo.location = (x - 0.31, y, a + 0.3); lo.rotation_euler = (0, math.radians(90), 0); c.objects.link(lo)
    lo.visible_camera = False; lo.visible_glossy = False


def cijepano():
    """Čelo cijepanog drveta: godovi oko srži, pukotine i tamniji rub. UV = metri od srži."""
    m, nt, b = nov('celo_drveta'); N, L = nt.nodes, nt.links
    uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'UVMap'
    a = N.new('ShaderNodeAttribute'); a.attribute_name = 'ton'
    pom = N.new('ShaderNodeCombineXYZ'); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 50
    L.new(a.outputs['Fac'], mu.inputs[0]); L.new(mu.outputs[0], pom.inputs[2])
    v = N.new('ShaderNodeVectorMath'); L.new(uv.outputs[0], v.inputs[0]); L.new(pom.outputs[0], v.inputs[1])
    w = N.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'Z'; w.inputs['Scale'].default_value = 42; w.inputs['Distortion'].default_value = 1.6; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = 0.6
    L.new(uv.outputs[0], w.inputs['Vector'])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 26; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = 0.7; L.new(v.outputs[0], n.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    e[0].position = 0.25; e[0].color = (0.115, 0.058, 0.022, 1); e[1].position = 0.75; e[1].color = (0.42, 0.265, 0.13, 1)
    x = N.new('ShaderNodeMix'); x.inputs[0].default_value = 0.30; L.new(n.outputs[0], x.inputs[2]); L.new(w.outputs['Fac'], x.inputs[3]); L.new(x.outputs[0], r.inputs[0])
    h = N.new('ShaderNodeHueSaturation'); L.new(r.outputs[0], h.inputs['Color'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.55; mr.inputs['To Max'].default_value = 1.30; L.new(a.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs[0], h.inputs['Value'])
    ms = N.new('ShaderNodeMapRange'); ms.inputs['To Min'].default_value = 1.05; ms.inputs['To Max'].default_value = 0.75; L.new(a.outputs['Fac'], ms.inputs['Value']); L.new(ms.outputs[0], h.inputs['Saturation'])
    L.new(h.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.92
    u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = 0.7; u.inputs['Distance'].default_value = 0.004; L.new(x.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    return m


def drva(M, c):
    """Cijepana drva složena u čeličnom ramu uz sjeverni zid lođe."""
    x0, x1, z0, z1 = -9.75, -8.05, POD - 0.03, POD + 1.62
    r = Dio('ram_drva', M['celik'], c, 0.002)
    for x in (x0, x1): r.kvadar(x - 0.02, x + 0.02, 3.20, 3.58, z0, z1)
    r.kvadar(x0, x1, 3.20, 3.58, z0, z0 + 0.03); r.kvadar(x0 - 0.02, x1 + 0.02, 3.20, 3.58, z1, z1 + 0.012)
    r.kvadar(x0, x1, 3.565, 3.575, z0, z1); r.gotovo()
    mk = pbr('kora', 'white_oak_veneer', 2.0, sat=0.55, val=0.20, raspon=0.35, rough=(0.8, 1.0), nor=2.0)
    ms = pbr('cijepana_strana', 'oak_wood_planks', 1.6, sat=0.8, val=0.62, raspon=0.35, rough=(0.8, 1.0), nor=1.4)
    cela, kora, str_ = Dio('drva_cela', cijepano(), c), Dio('drva_kora', mk, c), Dio('drva_strane', ms, c)

    def cjepanica(tacke, srz, luk):
        """tacke: obris (x, z); luk: skup ivica koje su kora."""
        y = 3.215 + rnd.uniform(0, 0.055); y2 = 3.555; t = rnd.random(); b = len(tacke)
        cela._komad([(px, y, pz) for px, pz in tacke], [tuple(range(b))], (0.3, 0, 1), t)
        cela.uvs[-1] = [(px - srz[0], pz - srz[1]) for px, pz in tacke]
        P = [(px, y, pz) for px, pz in tacke] + [(px, y2, pz) for px, pz in tacke]
        for i in range(b):
            j = (i + 1) % b
            (kora if i in luk else str_)._komad([P[i], P[j], P[b + j], P[b + i]], [(0, 1, 2, 3)], (0, 1, 0), t)

    z = z0 + 0.032; red = 0
    while z < z1 - 0.075:
        vis = min(rnd.uniform(0.088, 0.112), z1 - 0.004 - z); x = x0 + 0.022
        while x < x1 - 0.06:
            w = min(rnd.uniform(0.10, 0.165), x1 - 0.022 - x)
            if w < 0.055: break
            j = lambda s=0.004: rnd.uniform(-s, s)
            tip = rnd.random()
            if tip < 0.16:                                     # oblica
                w = min(w, vis * 1.08); n = 14; cx, cz = x + w / 2, z + vis / 2; el = rnd.uniform(0.95, 1.0)
                T = [(cx + math.cos(6.2832 * k / n) * w / 2 + j(0.0025), cz + math.sin(6.2832 * k / n) * vis / 2 * el + j(0.0025)) for k in range(n)]
                cjepanica(T, (cx + j(0.012), cz + j(0.012)), set(range(n)))
            elif tip < 0.58:                                   # klin: ravan odozdo, kora gore
                n = 7; T = [(x + 0.002, z + 0.002 + j(0.003)), (x + w - 0.003, z + 0.002 + j(0.003))]
                for k in range(n + 1):
                    a = math.pi * (0.06 + 0.88 * k / n); T.append((x + w / 2 + math.cos(a) * w / 2 * 0.97, z + vis * 0.10 + math.sin(a) * vis * 0.86 + j(0.002)))
                cjepanica(T, (x + w * rnd.uniform(0.35, 0.65), z - 0.01), set(range(2, n + 2)))
            else:                                              # dva suprotna klina u istoj ćeliji
                m1, m2 = x + w * rnd.uniform(0.22, 0.4), x + w * rnd.uniform(0.6, 0.78)
                g = 0.0025
                cjepanica([(x + g, z + g), (m2 - g, z + g + abs(j())), (m1 - g, z + vis - g - abs(j(0.006))), (x + g + 0.006, z + vis * 0.72)], (m1, z + vis), {0})
                cjepanica([(m2 + g, z + g), (x + w - g, z + vis * 0.26), (x + w - g, z + vis - g - abs(j(0.006))), (m1 + g, z + vis - g)], (m2, z), {1, 2})
            x += w
        z += vis - 0.001; red += 1
    cela.gotovo(); kora.gotovo(); str_.gotovo()


def namjestaj(M):
    c = col('NAMJESTAJ')
    ognjiste(M, c)
    # tepih
    d = Dio('tepih', M['tepih'], c, 0.004); d.kvadar(-4.35, -1.45, -3.0, -0.5, POD, POD + 0.014, (1, 0, 0)); d.gotovo()
    # sofa okrenuta vatri (prema istoku)
    sx, sy = -4.0, -1.75
    d = Dio('sofa_noge', M['celik'], c, 0.003)
    for a in (-0.40, 0.38):
        for b in (-1.2, 1.2):
            d.kvadar(sx + a - 0.012, sx + a + 0.012, sy + b - 0.012, sy + b + 0.012, POD, POD + 0.14)
    d.gotovo()
    d = Dio('sofa_tijelo', M['lan'], c, 0.032, seg=5)
    d.kvadar(sx - 0.48, sx + 0.44, sy - 1.33, sy + 1.33, POD + 0.13, POD + 0.27, (0, 1, 0), 0.5)
    d.kvadar(sx - 0.50, sx - 0.34, sy - 1.34, sy + 1.34, POD + 0.145, POD + 0.70, (0, 0, 1), 0.5)
    for s in (-1, 1):
        d.kvadar(sx - 0.49, sx + 0.46, min(sy + s * 1.19, sy + s * 1.35), max(sy + s * 1.19, sy + s * 1.35), POD + 0.14, POD + 0.56, (0, 0, 1), 0.5)
    d.gotovo()
    for i in (-1, 1):
        jastuk('sjed', 0.82, 1.175, 0.19, M['lan'], c, (sx + 0.06, sy + i * 0.592, POD + 0.355), n=48, naduv=0.12, ostro=(14, 0.30), nabor=0.008)
        jastuk('ledja', 0.44, 1.15, 0.19, M['lan'], c, (sx - 0.215, sy + i * 0.585, POD + 0.645), (0, math.radians(-77), 0), n=48, naduv=0.28, ostro=(10, 0.34), nabor=0.014)
    jastuk('uk1', 0.46, 0.46, 0.15, M['lan_taman'], c, (sx - 0.02, sy + 0.90, POD + 0.65), (math.radians(8), math.radians(-66), math.radians(14)), naduv=0.7, nabor=0.03)
    jastuk('uk2', 0.50, 0.38, 0.13, M['tepih'], c, (sx - 0.02, sy - 0.86, POD + 0.62), (math.radians(-6), math.radians(-64), math.radians(-10)), naduv=0.7, nabor=0.03)
    # prebačen pled
    # (dodaje se kasnije, tek kad može da izgleda stvarno)
    # niski sto: puna hrastova ploča
    d = Dio('stocic', M['tamni_hrast'], c, 0.012, seg=3)
    d.kvadar(-2.95, -2.25, -2.35, -1.15, POD + 0.27, POD + 0.32, (0, 1, 0)); d.kvadar(-2.80, -2.40, -2.15, -2.10, POD + 0.014, POD + 0.27); d.kvadar(-2.80, -2.40, -1.40, -1.35, POD + 0.014, POD + 0.27)
    d.gotovo()
    # trpezarijski sto uz zabat
    tx, ty = -6.05, 0.35
    d = Dio('trpeza', M['hrast'], c, 0.006, seg=3)
    d.kvadar(tx - 0.46, tx + 0.46, ty - 1.2, ty + 1.2, POD + 0.71, POD + 0.745, (0, 1, 0))
    for a in (-0.36, 0.36):
        for b in (-1.02, 1.02):
            d.greda((tx + a * 1.05, ty + b * 1.05, POD), (tx + a, ty + b, POD + 0.71), 0.05, 0.05, (1, 0, 0))
    d.kvadar(tx - 0.36, tx + 0.36, ty - 1.035, ty - 1.005, POD + 0.64, POD + 0.71); d.kvadar(tx - 0.36, tx + 0.36, ty + 1.005, ty + 1.035, POD + 0.64, POD + 0.71)
    d.gotovo()
    for i, b in enumerate((-0.72, 0.0, 0.72)):
        stolica(M, c, tx - 0.68, ty + b, math.radians(90 + rnd.uniform(-5, 5))); stolica(M, c, tx + 0.68, ty + b, math.radians(-90 + rnd.uniform(-5, 5)))
    for b in (-0.55, 0.55):
        viseca(M, c, tx, ty + b, POD + 1.62)
    # kuhinja: sjeverni zid i ostrvo
    zk = POD
    d = Dio('kuhinja', M['hrast'], c, 0.002)
    x = -4.6
    while x < -0.95:
        w = 0.6
        for a, b in ((0.10, 0.36), (0.365, 0.62), (0.625, 0.86)) if int((x + 4.6) / 0.6) % 2 else ((0.10, 0.86),):
            d.kvadar(x + 0.0015, x + w - 0.0015, 2.89, 2.91, zk + a, zk + b, (0, 0, 1), 0.5)
        x += w
    d.kvadar(-0.94, -0.22, 2.86, 3.52, zk + 0.08, zk + 2.25, (0, 0, 1), 0.4)
    d.kvadar(-4.6, -1.0, 3.28, 3.52, zk + 1.86, zk + 1.89, (1, 0, 0))   # polica
    ox0, ox1, oy0, oy1 = -3.95, -1.55, 0.95, 1.85
    x = ox0
    while x < ox1 - 0.01:                                               # letvice ostrva
        d.kvadar(x, x + 0.028, oy0 - 0.012, oy0 + 0.02, zk + 0.06, zk + 0.88, (0, 0, 1)); d.kvadar(x, x + 0.028, oy1 - 0.02, oy1 + 0.012, zk + 0.06, zk + 0.88, (0, 0, 1)); x += 0.04
    d.gotovo()
    d = Dio('kuhinja_tijelo', M['celik'], c, 0.002)
    d.kvadar(-4.6, -0.95, 2.915, 3.52, zk + 0.02, zk + 0.88); d.kvadar(ox0 + 0.02, ox1 - 0.02, oy0 + 0.02, oy1 - 0.02, zk + 0.02, zk + 0.88)
    d.kvadar(-0.90, -0.26, 2.852, 2.86, zk + 0.95, zk + 1.52)
    d.gotovo()
    d = Dio('ploce', M['kamen'], c, 0.003)
    d.kvadar(-4.62, -0.95, 2.875, 3.52, zk + 0.88, zk + 0.90); d.kvadar(ox0 - 0.03, ox1 + 0.03, oy0 - 0.04, oy1 + 0.04, zk + 0.88, zk + 0.91)
    d.kvadar(-4.6, -0.95, 3.50, 3.52, zk + 0.90, zk + 1.05)
    d.kvadar(ox0 - 0.03, ox0, oy0 - 0.04, oy1 + 0.04, zk, zk + 0.88); d.kvadar(ox1, ox1 + 0.03, oy0 - 0.04, oy1 + 0.04, zk, zk + 0.88)
    d.gotovo()
    cijev('slavina', [(-2.8, 3.38, zk + 0.90), (-2.8, 3.38, zk + 1.16), (-2.8, 3.30, zk + 1.24), (-2.8, 3.20, zk + 1.19)], 0.011, M['celik'], c)
    for a in (-3.35, -2.15):
        viseca(M, c, a, 1.4, POD + 1.72)
    # LED ispod police
    d = Dio('led_kuh', M['led'], c); d.kvadar(-4.5, -1.05, 3.30, 3.312, zk + 1.852, zk + 1.858); d.gotovo()
    # sitnice iz biblioteke
    def stavi(ime, x, y, z, rz=0.0, sk=1.0, novo=None):
        o = spoji(ucitaj(ime, c), novo or ime); o.location = (x, y, z); o.rotation_euler = (0, 0, rz); o.scale = (sk,) * 3; return o
    stavi('mid_century_lounge_chair', -2.55, -0.05, POD + 0.014, math.radians(-25))
    # tri knjige i činija na stolu
    for i, (w, l, h_, b, r) in enumerate(((0.24, 0.31, 0.032, (0.42, 0.36, 0.28), 0.12), (0.21, 0.28, 0.026, (0.10, 0.11, 0.10), -0.05), (0.19, 0.25, 0.022, (0.40, 0.13, 0.06), 0.22))):
        z0 = POD + 0.32 + (0, 0.032, 0.058)[i]
        k = Dio('knjiga', cist(f'korice{i}', b, 0.6), c, 0.0015); s_ = Dio('listovi', cist('listovi', (0.62, 0.57, 0.47), 0.9), c)
        for q in (k, s_): pass
        k.kvadar(-w / 2, w / 2, -l / 2, l / 2, 0, 0.003); k.kvadar(-w / 2, w / 2, -l / 2, l / 2, h_ - 0.003, h_); k.kvadar(-w / 2, -w / 2 + 0.003, -l / 2, l / 2, 0, h_)
        s_.kvadar(-w / 2 + 0.003, w / 2 - 0.005, -l / 2 + 0.004, l / 2 - 0.004, 0.003, h_ - 0.003)
        for o in (k.gotovo(), s_.gotovo()): o.location = (-2.58, -1.95, z0); o.rotation_euler = (0, 0, r)
    stavi('ceramic_vase_03', tx, ty - 0.1, POD + 0.745, 0.4, 0.75)
    stavi('ceramic_vase_01', -4.2, 3.4, zk + 1.89, 0, 0.6)
    stavi('wooden_bowl_01', -2.9, 1.45, zk + 0.91, 0.3)
    stavi('wicker_basket_01', -0.72, -0.48, POD, 0.2, 0.8)
    # zavjese
    zavjesa(M, c, -1.98, -1.45, YS + 0.40, POD + 0.01, POD + 2.42)
    for a, b in ((0.75, 1.25), (2.55, 3.05), (4.45, 4.95), (6.25, 6.75)):
        zavjesa(M, c, a, b, YS + 0.42, POD + 0.01, POD + 2.45)
    zavjesa(M, c, 3.05, 3.5, XZ + 0.17, POD + 0.01, POD + 2.3, 'y')
    # spavaće sobe: krevet i lampa, vide se kroz prozor
    for x0, l in ((1.9, 1.7), (5.6, 1.5)):
        d = Dio('krevet', M['hrast'], c, 0.006); d.kvadar(x0 - l / 2, x0 + l / 2, -2.35, -0.25, POD + 0.12, POD + 0.28); d.kvadar(x0 - l / 2 - 0.1, x0 + l / 2 + 0.1, -0.25, -0.2, POD, POD + 1.0); d.gotovo()
        jastuk('dusek', l - 0.04, 2.0, 0.28, M['lan'], c, (x0, -1.32, POD + 0.40), n=24, naduv=0.1)
        for s in (-1, 1):
            jastuk('jst', 0.62, 0.42, 0.16, M['tepih'], c, (x0 + s * l * 0.24, -0.55, POD + 0.60), (math.radians(28), 0, 0), naduv=0.6, nabor=0.02)
        lp = bpy.data.lights.new('soba', 'POINT'); lp.energy = 26; lp.color = (1.0, 0.80, 0.58); lp.shadow_soft_size = 0.12
        lo = bpy.data.objects.new('soba', lp); lo.location = (x0 + 0.95, -0.55, POD + 1.0); c.objects.link(lo)
    drva(M, c)
    for i, (x, y, r) in enumerate(((-9.35, 0.95, 100), (-9.15, -0.75, 74))):
        stavi('modern_arm_chair_01', x, y, POD - 0.037, math.radians(r - 180), 1.0, f'stolica_terasa{i}')
    # zavjesa istočnog prozora i lampa kraj ulaza
    zavjesa(M, c, -1.75, -1.2, XI - 0.42, POD + 0.01, POD + 2.45, 'y')
    lp = bpy.data.lights.new('ulaz', 'SPOT'); lp.energy = 30; lp.color = (1.0, 0.80, 0.58); lp.spot_size = math.radians(120); lp.spot_blend = 1; lp.shadow_soft_size = 0.04
    lo = bpy.data.objects.new('ulaz', lp); lo.location = (1.91, YN + 0.10, POD + 1.74); c.objects.link(lo)
    lp = bpy.data.lights.new('hodnik', 'POINT'); lp.energy = 9; lp.color = (1.0, 0.82, 0.62); lp.shadow_soft_size = 0.1
    lo = bpy.data.objects.new('hodnik', lp); lo.location = (3.2, 0.5, POD + 2.35); c.objects.link(lo)
    # led svjetlo sljemena kao površina
    l = bpy.data.lights.new('sljeme', 'AREA'); l.energy = 95; l.color = (1.0, 0.84, 0.66); l.shape = 'RECTANGLE'; l.size = 6.6; l.size_y = 0.05
    lo = bpy.data.objects.new('sljeme', l); lo.location = (-3.9, 0, krov_z(0) - 0.09); c.objects.link(lo); lo.visible_camera = False; lo.visible_glossy = False
    return c


# ---------- teren ----------
def teren(M, gusto=1.0, drvece=True, kam=(-19, -14), krug=None):
    from mathutils import noise
    c = col('TEREN')
    def h(x, y):
        dx = max(0, abs(x + 1.5) - 11.5); dy = max(0, abs(y + 1.6) - 7.0)
        k = min(1, math.hypot(dx, dy) / 14); k = k * k * (3 - 2 * k)
        return (-0.015 + k * (0.9 * noise.noise(Vector((x * 0.035, y * 0.035, 1.3))) + 0.22 * noise.noise(Vector((x * 0.13, y * 0.13, 4.1)))) + 0.02 * noise.noise(Vector((x * 0.9, y * 0.9, 0))))
    # mreža: gušća blizu kuće
    N = 220; R = 170
    def g(i): t = i / N * 2 - 1; return math.copysign(abs(t) ** 2.0, t) * R
    v = [(g(i), g(j), h(g(i), g(j))) for j in range(N + 1) for i in range(N + 1)]
    f = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]
    me = bpy.data.meshes.new('teren'); me.from_pydata(v, [], f)
    ul = me.uv_layers.new(name='UVMap')
    for lp in me.loops:
        co = me.vertices[lp.vertex_index].co; ul.data[lp.index].uv = (co.x, co.y)
    for p in me.polygons: p.use_smooth = True
    m = pbr('zemlja', 'withered_grass', 0.28, sat=1.25, val=0.42, rough=(0.8, 1), nor=1.0)
    me.materials.append(m); o = bpy.data.objects.new('teren', me); c.objects.link(o)

    d = Dio('sljunak', M['sljunak'], c)
    for q in ((-1.35, 8.1, -4.4, -3.7), (7.4, 8.1, -4.4, 4.4), (-10.2, 8.1, 3.7, 4.4)):
        d.kvadar(*q, -0.1, 0.035, None, 0.5)
    d.gotovo()
    # staza od betonskih ploča do stepenika
    d = Dio('staza', M['beton'], c, 0.006)
    for i in range(9):
        y = -8.55 - i * 0.78; x = -6.4 - 0.05 * i * i * 0.6
        d.kvadar(x - 0.62, x + 0.62, y - 0.27, y + 0.27, -0.08, 0.035 + h(x, y) + 0.015)
    for i in range(11):                         # prilaz do ulaznih vrata
        y = 5.55 + i * 0.74; x = 1.1 + 0.022 * i * i
        d.kvadar(x - 0.62, x + 0.62, y - 0.27, y + 0.27, -0.08, 0.035 + h(x, y) + 0.015)
    d.gotovo()
    staza = [(-6.4 - 0.03 * i * i, -8.55 - i * 0.78) for i in range(9)] + [(1.1 + 0.022 * i * i, 5.55 + i * 0.74) for i in range(11)]

    skl = bpy.data.collections.new('IZVORI')
    def izvor(ime, model, filt=None, ton=None):
        q = bpy.data.collections.new(ime); skl.children.link(q)
        for o in ucitaj(model, q):
            if filt and not filt(o.name):
                me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me) if not me.users else None; continue
            o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
        if ton:
            for o in q.objects:
                for ms in o.material_slots:
                    oboji(ms.material, *ton)
        print(ime, len(q.objects), sum(len(o.data.polygons) for o in q.objects))
        return q

    def slobodno(x, y, m=0.0):
        if -10.95 - m < x < -1.3 + m and -7.5 - m < y < 3.65 + m: return False
        if -7.6 - m < x < 8.1 + m and -4.35 - m < y < 4.35 + m: return False
        if -8.7 < x < -4.1 and -7.95 < y < -7.3: return False
        if any(abs(x - a) < 0.66 + m * 0.2 and abs(y - b) < 0.31 + m * 0.2 for a, b in staza): return False
        return True
    kx, ky = kam
    busen = bpy.data.collections.new('busen'); skl.children.link(busen)
    for i in range(8): vlati(M['trava'], busen, i)
    ugao0 = math.atan2(-1 - ky, -3 - kx)
    sir = math.radians(62)
    TT = []
    for r0, r1, gust, sk in ((1.2, 14, 30, 0.95), (14, 34, 17, 1.05), (34, 75, 6.0, 1.35), (75, 160, 1.6, 2.0)):
        n = int(sir * (r1 * r1 - r0 * r0) * gust * gusto)
        for _ in range(n):
            r = math.sqrt(rnd.uniform(r0 * r0, r1 * r1)); a = ugao0 + rnd.uniform(-sir, sir)
            x, y = kx + r * math.cos(a), ky + r * math.sin(a)
            if not slobodno(x, y): continue
            q = noise.noise(Vector((x * 0.11, y * 0.11, 9))); q2 = noise.noise(Vector((x * 0.5, y * 0.5, 3)))
            if q2 < -0.42: continue
            s = sk * rnd.uniform(0.5, 1.08) * (1 + 0.75 * q)
            dk = max(max(-10.95 - x, x + 1.3, -7.5 - y, y - 3.65), max(-7.6 - x, x - 8.1, -4.35 - y, y - 4.35))
            dk = min(max(-10.95 - x, x + 1.3, -7.5 - y, y - 3.65), max(-7.6 - x, x - 8.1, -4.35 - y, y - 4.35))
            if dk < 1.6: s *= 0.38 + 0.39 * max(dk, 0) / 1.0 if dk < 1.0 else 0.77 + 0.23 * (dk - 1) / 0.6
            if min((x - a_) ** 2 + (y - b_) ** 2 for a_, b_ in staza) < 1.7: s *= 0.42
            TT.append((x, y, h(x, y) - 0.02, rnd.uniform(0, 6.28), s, rnd.randrange(8)))
    if krug:                                   # ravnomjerno oko kuće, najgušće ispod putanje kamere
        TT = []
        for r0, r1, gust, sk in ((4, krug - 8, 13, 1.0), (krug - 8, krug + 3, 20, 1.0), (krug + 3, 48, 7.5, 1.25), (48, 95, 1.7, 1.9)):
            for _ in range(int(math.pi * (r1 * r1 - r0 * r0) * gust * gusto)):
                r = math.sqrt(rnd.uniform(r0 * r0, r1 * r1)); a = rnd.uniform(0, 6.2832); x, y = -1.3 + r * math.cos(a), r * math.sin(a) - 0.8
                if not slobodno(x, y): continue
                q = noise.noise(Vector((x * 0.11, y * 0.11, 9)))
                if noise.noise(Vector((x * 0.5, y * 0.5, 3))) < -0.42: continue
                s = sk * rnd.uniform(0.5, 1.08) * (1 + 0.75 * q)
                dk = min(max(-10.95 - x, x + 1.3, -7.5 - y, y - 3.65), max(-7.6 - x, x - 8.1, -4.35 - y, y - 4.35))
                if dk < 1.6: s *= 0.38 + 0.39 * max(dk, 0) if dk < 1.0 else 0.77 + 0.23 * (dk - 1) / 0.6
                if min((x - a_) ** 2 + (y - b_) ** 2 for a_, b_ in staza) < 1.7: s *= 0.42
                TT.append((x, y, h(x, y) - 0.02, rnd.uniform(0, 6.28), s, rnd.randrange(8)))
    print('busenova', len(TT))
    zasadi('sadnja_trava', busen, TT, c); TT.clear()

    if drvece:
        jela = izvor('jela', 'fir_tree_01', re.compile(r'tree_01_[abc]_LOD1$').search, ton=(0.49, 0.9, 1.1))
        nj = len(jela.objects)
        if nj:
            print([(o.name, len(o.data.polygons), round(o.dimensions.z, 1)) for o in jela.objects])
            D = [(x, y, h(x, y) - 0.15, rnd.uniform(0, 6.28), s, i % nj) for i, (x, y, s) in enumerate((
                (-3.5, 17, 0.62), (1.5, 21, 0.8), (5.0, 16.5, 0.55), (9.5, 22, 0.75), (14, 15.5, 0.66), (18.5, 20, 0.85), (17.5, 9.5, 0.5),
                (24, 13, 0.72), (12.5, 29, 0.95), (3, 32, 0.9), (21.5, 27, 1.0), (30, 20, 0.9), (27, 5, 0.6), (-9, 26, 0.7), (36, 9, 0.8), (7.5, 38, 1.0)) if not krug else (
                (-7, 33, 0.7), (-2, 36, 0.85), (2.5, 32, 0.6), (6, 39, 0.95), (10, 33, 0.72), (15, 37, 0.9), (18, 31, 0.62), (22, 35, 1.0), (27, 29, 0.8), (-12, 41, 0.9),
                (31, 24, 0.7), (35, 30, 1.0), (33, 15, 0.62), (39, 20, 0.92), (12, 46, 1.05), (0, 47, 1.0), (28, 41, 1.05), (41, 10, 0.75), (-20, 38, 0.65), (45, 27, 1.0)))]
            zasadi('sadnja_jela', jela, D, c)
        kam_ = izvor('kamen_', 'rock_moss_set_01', ton=(0.5, 0.6, 0.8)); nk = len(kam_.objects)
        S = [(x, y, h(x, y) - 0.16, rnd.uniform(0, 6.28), s, i % nk) for i, (x, y, s) in enumerate(((-11.9, -8.2, 0.55), (-12.5, -7.5, 0.3), (0.3, -5.6, 0.4), (0.9, -5.1, 0.22), (-15.5, -6.5, 0.35)))]
        zasadi('sadnja_kamen', kam_, S, c)
    return c, h


def oboji(m, hue, sat, val):
    """Pomjera boju skeniranog modela bez diranja teksture."""
    if not m or not m.node_tree or m.get('obojeno'): return
    m['obojeno'] = True
    nt = m.node_tree
    for b in [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED']:
        i = b.inputs['Base Color']
        if i.is_linked:
            src = i.links[0].from_socket
            h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value, h.inputs['Saturation'].default_value, h.inputs['Value'].default_value = hue, sat, val
            nt.links.new(src, h.inputs['Color']); nt.links.new(h.outputs[0], i)


def ocisti():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if not bpy.context.scene.world:
        bpy.context.scene.world = bpy.data.worlds.new('nebo')
