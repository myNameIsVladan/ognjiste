# blender -b -P mjesta.py -- <kuca,kuca> [w=1800] [h=1200] [uz=64] [suf=]
# Ponuda: svaka kuća na svom mjestu, po danu, iz svog ugla. Kamera je vodoravna (uspravne linije ostaju uspravne), a kadar se sam namjesti na kuću.
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livada import *
from alat import PH
from bpy_extras.object_utils import world_to_camera_view as wv
straza(350)
# nebo, pravac na snimku neba (stepeni slijeva), jačina, vrh sjaja, zasićenost | ugao kamere, udaljenost, visina, udio kuće u širini | sunce (visina, ugao od kamere, jačina, boja, mekoća) | trava | jačina svjetala u kući
ZEL, LIV, SUV = dict(boja='zelena', sk=.42, gust=5.0, rub=14), dict(boja='livada', sk=.7, gust=2.0, rub=14), dict(boja='suva', sk=.85, gust=1.2)
MJ = dict(
    zora=dict(n='snowy_field', g=98, jac=1.0, vrh=3, sat=.9, az=202, R=27, z=1.7, sir=.50, sun=(24, 48, 3.4, (1, .93, .84), 1), tr=dict(snijeg=1, rub=14), sv=.8),
    rosa=dict(n='misty_pines', g=105, jac=1.0, vrh=4, sat=1, az=236, R=17, z=1.6, sir=.56, sun=None, tr=dict(boja='suma', sk=.55, gust=3.2, paprat=1, rub=9), sv=.8),
    jutro=dict(n='meadow_2', g=60, jac=.9, vrh=3, sat=.95, az=238, R=24, z=1.7, sir=.60, sun=(38, -52, 4.0, (1, .95, .88), .8), tr=ZEL, sv=.35),
    prisoje=dict(n='lythwood_field', g=300, jac=1.0, vrh=3, sat=1, az=226, R=26, z=1.7, sir=.62, sun=(42, 50, 1.6, (1, .97, .93), 9), tr=ZEL, sv=.5),
    podne=dict(n='champagne_castle_1', g=125, jac=1.3, vrh=4, sat=.9, az=218, R=26, z=1.7, sir=.60, sun=(36, 46, 3.6, (1, .92, .82), 1), tr=LIV, sv=.4),
    hlad=dict(n='bell_park_pier', g=238, jac=1.1, vrh=4, sat=1, az=224, R=24, z=2.3, sir=.64, sun=(40, -48, 3.4, (1, .95, .88), 1), tr=LIV, sv=.5),
    zavjetrina=dict(n='alps_field', g=215, jac=.8, vrh=3, sat=.95, az=206, R=29, z=1.8, sir=.62, sun=(40, 44, 4.4, (1, .96, .90), .8), tr=ZEL, sv=.35),
    predah=dict(n='immenstadter_horn', g=212, jac=1.0, vrh=4, sat=1, az=210, R=22, z=1.7, sir=.54, sun=(34, 52, 2.4, (1, .95, .88), 4), tr=LIV, sv=.7),
    sumrak=dict(n='tiergarten', g=40, jac=.9, vrh=3, sat=1, az=232, R=32, z=1.7, sir=.68, sun=(38, 40, 1.8, (1, .96, .90), 9), tr=ZEL, sv=.7),
    mjesecina=dict(n='dry_orchard_meadow', g=120, jac=.9, vrh=3, sat=.95, az=208, R=28, z=1.7, sir=.54, sun=(40, 48, 4.0, (1, .95, .88), .8), tr=LIV, sv=.4),
    ponoc=dict(n='lythwood_field', g=205, jac=1.0, vrh=3, sat=1, az=228, R=28, z=1.7, sir=.56, sun=(40, 46, 1.6, (1, .97, .93), 9), tr=ZEL, sv=.6))
RAZ = dict(zora=(.65, 6300, 8), rosa=(.5, 6300, 8), jutro=(.35, 6300, 8), prisoje=(.3, 6300, 8), podne=(.35, 6400, 8), hlad=(.3, 6400, 8), zavjetrina=(.45, 6300, 8), predah=(.35, 6400, 8), sumrak=(.35, 6300, 8), mjesecina=(.35, 6300, 8), ponoc=(.3, 6300, 8))
RAMPA = dict(zelena=((.038, .052, .014), (.110, .142, .036), (.205, .232, .062), (.300, .310, .105)), suma=((.028, .040, .016), (.070, .092, .034), (.120, .146, .058), (.170, .192, .085)), livada=((.030, .042, .010), (.080, .105, .026), (.165, .175, .050), (.330, .275, .110)))

def komadi(bus, c, R_, broj=8, busena=64, pol=1.45):
    """Spaja po 64 busena u jedan komad travnjaka: ista trava, a mnogo manje instanci u memoriji."""
    import numpy as np; I = []
    for o in bus.objects:
        me = o.data; n = len(me.vertices); m = len(me.polygons); a = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', a); f = np.empty(m * 4, np.int32); me.loops.foreach_get('vertex_index', f); v = np.empty(n, np.float32); me.attributes['visina'].data.foreach_get('value', v); w = np.empty(m, np.float32); me.attributes['ton'].data.foreach_get('value', w); I.append((a.reshape(-1, 3), f.reshape(-1, 4), v, w, me.materials[0]))
    for k in range(broj):
        A, F, V, W_, s0 = [], [], [], [], 0
        for i in range(busena):
            a, f, v, w, mat = I[R_.randrange(len(I))]; r = pol * math.sqrt((i + R_.random()) / busena); u = i * 2.39996 + R_.uniform(-.4, .4); g = R_.uniform(0, 6.28); s = R_.uniform(.7, 1.12); co, si = math.cos(g) * s, math.sin(g) * s
            A.append(np.stack((a[:, 0] * co - a[:, 1] * si + r * math.cos(u), a[:, 0] * si + a[:, 1] * co + r * math.sin(u), a[:, 2] * s), 1)); F.append(f + s0); V.append(v); W_.append(w); s0 += len(a)
        A, F, V, W_ = map(np.concatenate, (A, F, V, W_)); me = bpy.data.meshes.new(f'komad_{k}'); me.vertices.add(len(A)); me.vertices.foreach_set('co', A.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, np.int32)); me.update(calc_edges=True)
        me.attributes.new('visina', 'FLOAT', 'POINT').data.foreach_set('value', V.astype(np.float32)); me.attributes.new('ton', 'FLOAT', 'FACE').data.foreach_set('value', W_.astype(np.float32)); me.materials.append(mat); c.objects.link(bpy.data.objects.new(f'komad_{k}', me))

def zemlja(M, zone, kam, boja='suva', sk=1.0, gust=1.0, snijeg=0, paprat=0, rub=None):
    R_ = random.Random(11); alat.rnd.seed(5); c = col('TEREN'); kx, ky = kam; dalj = math.hypot(kx, ky); ux, uy = -kx / dalj, -ky / dalj
    def h(x, y):
        dx = max(0, abs(x) - 11.5); dy = max(0, abs(y) - 8.0); k = min(1, math.hypot(dx, dy) / 14); k = k * k * (3 - 2 * k)
        z = -0.015 + k * (0.45 * noise.noise(Vector((x * 0.035, y * 0.035, 1.3))) + 0.12 * noise.noise(Vector((x * 0.13, y * 0.13, 4.1)))) + (0.05 if snijeg else 0.02) * noise.noise(Vector((x * (.35 if snijeg else .9), y * (.35 if snijeg else .9), 0)))
        if rub: d = x * ux + y * uy - rub - 5 * noise.noise(Vector((x * .13, y * .13, 7))); z -= max(0, d) ** 1.35 * .16                       # iza kuće se teren spušta ka vodi
        return z
    N, R = 220, 170; g = lambda i: math.copysign(abs(i / N * 2 - 1) ** 2.0, i / N * 2 - 1) * R
    v = [(g(i), g(j), h(g(i), g(j))) for j in range(N + 1) for i in range(N + 1)]; f = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]
    me = bpy.data.meshes.new('teren'); me.from_pydata(v, [], f); ul = me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv', [q for lp in me.loops for q in me.vertices[lp.vertex_index].co[:2]])
    for p in me.polygons: p.use_smooth = True
    if snijeg:
        m = cist('snijeg', (.86, .89, .93), .55); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value = .25; b.inputs['Subsurface Radius'].default_value = (.05, .07, .1)
        nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 9; t.inputs['Detail'].default_value = 8; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .05; oc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(oc.outputs['Object'], t.inputs['Vector']); nt.links.new(t.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], b.inputs['Normal']); me.materials.append(m)
    elif boja == 'suva': me.materials.append(pbr('zemlja', 'withered_grass', 0.28, sat=1.25, val=0.42, rough=(0.8, 1), nor=1.0))
    else: me.materials.append(pbr('zemlja', 'leafy_grass', 0.28, sat=1.0, hue=.56, val=.17 if boja != 'livada' else .24, rough=(0.8, 1), nor=1.0))
    c.objects.link(bpy.data.objects.new('teren', me)); skl = bpy.data.collections.new('IZVORI')
    if boja in RAMPA:
        for n in M['trava'].node_tree.nodes:
            if n.type == 'VALTORGB':
                for e, q in zip(n.color_ramp.elements, RAMPA[boja]): e.color = (*q, 1)
    cilj = lambda x, y: min(max(q[0] - x, x - q[1], q[2] - y, y - q[3]) for q in zone)
    a0, sir = math.atan2(-ky, -kx), math.radians(33)
    if not snijeg:
        bus = bpy.data.collections.new('busen'); skl.children.link(bus); kom = bpy.data.collections.new('komad'); skl.children.link(kom); T_, K_ = [], []
        for i in range(8): vlati(M['trava'], bus, i)
        komadi(bus, kom, R_)
        for r0, r1, gg, s0 in ((1.5, 14, 26, .82), (14, 34, 18, 1.0), (34, 75, 7.0, 1.25), (75, 160, 1.8, 1.9)):
            for i_ in range(int(sir * (r1 * r1 - r0 * r0) * gg * gust * .6)):
                sit = i_ % 11 != 0                                  # komadi pokrivaju polje, a pojedinačni buseni samo pojas uz kuću
                r = math.sqrt(R_.uniform(r0 * r0, r1 * r1)); a = a0 + R_.uniform(-sir, sir); x, y = kx + r * math.cos(a), ky + r * math.sin(a); dk = cilj(x, y)
                if (sit and dk > 1.5) or (not sit and dk < s0 * sk * 1.35) or dk < 0.03 or (boja not in ('zelena', 'suma') and noise.noise(Vector((x * 0.5, y * 0.5, 3))) < -0.42): continue
                s = s0 * sk * R_.uniform(0.5, 1.08) * (1 + (.6 if boja == 'livada' else .22) * noise.noise(Vector((x * 0.11, y * 0.11, 9))))
                if dk < 1.6 and sk > .5: s *= 0.42 + 0.36 * dk
                (T_ if sit else K_).append((x, y, h(x, y) - 0.02, R_.uniform(0, 6.28), s, R_.randrange(8)))
        zasadi('sadnja_trava', bus, T_, c); zasadi('sadnja_komad', kom, K_, c); print('TRAVA', len(T_), len(K_), flush=True)
    if paprat:
        fe = bpy.data.collections.new('paprat'); skl.children.link(fe); n = 0
        for o in ucitaj('fern_02', fe): o.location = (0, 0, 0)
        n = len(fe.objects); P = []
        for _ in range(420):
            r = math.sqrt(R_.uniform(36, 2000)); a = a0 + R_.uniform(-sir, sir); x, y = kx + r * math.cos(a), ky + r * math.sin(a)
            if cilj(x, y) > .7 and noise.noise(Vector((x * .22, y * .22, 5))) > .02: P.append((x, y, h(x, y), R_.uniform(0, 6.28), R_.uniform(.7, 1.5), R_.randrange(n)))
        zasadi('sadnja_paprat', fe, P, c)

def isjecak(n, g):
    """Iza kuće se vidi oštar isječak neba, a svjetlo i odrazi dolaze iz manje slike istog neba."""
    nt = bpy.context.scene.world.node_tree; N, L = nt.nodes, nt.links; e = next(x for x in N if x.type == 'TEX_ENVIRONMENT'); h = next(x for x in N if x.type == 'HUE_SAT'); mp = next(x for x in N if x.type == 'MAPPING')
    def m(op, a, b=None, c=None):
        x = N.new('ShaderNodeMath'); x.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: L.new(v, x.inputs[i])
        return x.outputs[0]
    s = N.new('ShaderNodeSeparateXYZ'); L.new(mp.outputs[0], s.inputs[0]); X, Y, Z = s.outputs
    u = m('SUBTRACT', .5, m('DIVIDE', m('ARCTAN2', Y, X), 2 * math.pi)); u = m('DIVIDE', m('FRACT', m('ADD', u, 1 - ((g - 40) % 360) / 360)), 80 / 360)
    v = m('DIVIDE', m('ADD', m('DIVIDE', m('ARCSINE', Z), math.pi), 14 / 180), 54 / 180)
    c = N.new('ShaderNodeCombineXYZ'); L.new(u, c.inputs[0]); L.new(v, c.inputs[1]); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(PH, 'hdri', f'{n}_g{g}.exr')); t.extension = 'EXTEND'; L.new(c.outputs[0], t.inputs[0])
    lp = N.new('ShaderNodeLightPath'); k = m('MULTIPLY', lp.outputs['Is Camera Ray'], m('MULTIPLY', m('MULTIPLY', m('GREATER_THAN', u, .001), m('LESS_THAN', u, .999)), m('MULTIPLY', m('GREATER_THAN', v, .001), m('LESS_THAN', v, .999))))
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(k, x.inputs[0]); L.new(e.outputs[0], x.inputs[6]); L.new(t.outputs[0], x.inputs[7]); L.new(x.outputs[2], h.inputs['Color'])

def namjesti(kam, sir, W, H):
    """Vodoravna kamera: žiža se bira tako da kuća zauzme zadati dio kadra, a pomjeranje objektiva je stavi malo ispod sredine."""
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = W, H
    cam = kamera('m', kam, (0, 0, kam[2]), 40); cam.data.sensor_fit = 'HORIZONTAL'; s.camera = cam
    T = [o.matrix_world @ Vector(b) for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.name in s.objects and o.name not in ('teren',) and not o.name.startswith('sadnja') for b in o.bound_box]
    for _ in range(4):
        bpy.context.view_layer.update(); P = [wv(s, cam, t) for t in T]; x0, x1, y0, y1 = min(p.x for p in P), max(p.x for p in P), min(p.y for p in P), max(p.y for p in P)
        cam.data.lens *= min(sir / (x1 - x0), .56 / (y1 - y0)); bpy.context.view_layer.update(); P = [wv(s, cam, t) for t in T]; x0, x1, y0, y1 = min(p.x for p in P), max(p.x for p in P), min(p.y for p in P), max(p.y for p in P)
        cam.data.shift_x += (x0 + x1) / 2 - .5; cam.data.shift_y += ((y0 + y1) / 2 - .47) * H / W
    print('KADAR', round(cam.data.lens, 1), round(cam.data.shift_x, 3), round(cam.data.shift_y, 3), flush=True); return cam

if __name__ == '__main__':
    for ime in arg[0].split(','):
        t = time.time(); q = {**MJ[ime]}
        for k in ('g', 'az', 'R', 'z', 'sir', 'jac'):
            if k in par: q[k] = float(par[k])
        q['g'] = int(q['g'])
        M, zone = napravi(ime); cx, cy = (min(a[0] for a in zone) + max(a[1] for a in zone)) / 2, (min(a[2] for a in zone) + max(a[3] for a in zone)) / 2; P = Matrix.Translation((-cx, -cy, 0))
        for o in bpy.data.objects:
            if o.parent is None: o.matrix_world = P @ o.matrix_world
        zone = [(a - cx, b - cx, c - cy, d - cy) for a, b, c, d in zone]; a = math.radians(q['az']); kam = (q['R'] * math.cos(a), q['R'] * math.sin(a), q['z'])
        bpy.context.view_layer.update(); cam = namjesti(kam, q['sir'], W, H); zemlja(M, zone, kam[:2], **q['tr'])
        hdr = q['n'] + '_4k.exr'; nebo2(hdr, 180 - q['g'] - (q['az'] - 180), q['jac'], q['vrh'], q['sat']); isjecak(q['n'], q['g'])
        if q['sun']: el, od, ja, bo, me_ = q['sun']; sunce(el, q['az'] + od, ja, bo, me_)
        for l in bpy.data.lights:
            if l.type != 'SUN': l.energy *= q['sv'] * 1.4
        podesi(W, H, int(par.get('uz', 64)), 0, prag=0.045); male_teksture()
        s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512; s.cycles.device = 'CPU' if par.get('dev') == 'cpu' else 'GPU'; s.render.threads_mode, s.render.threads = 'FIXED', 6
        javi(f'{ime} sklopljena {time.time() - t:.0f}s'); renderuj(cam, f'p_{ime}{suf}.png')
