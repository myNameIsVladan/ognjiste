# blender -b -P sklapanje.py -- <studio|livada> <od> <do> [n=72] [w= h= uz=] [korak=1] [suf=]
# Suton se sklapa od svojih elemenata: podloga, zidovi, zabati, krov, pa se na kraju upali svjetlo. Kadrovi c_<vrsta>_000...
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livada import *
vrsta, od, do = arg[0], int(arg[1]), int(arg[2]); N = int(par.get('n', 72)); st = vrsta == 'studio'


def ostrva(o, klasa):
    """Dijeli mrežu na djelove po povezanim komadima. klasa(središte) vraća ime grupe."""
    import bmesh
    me = o.data; r = list(range(len(me.vertices)))
    def nadji(i):
        while r[i] != i: r[i] = r[r[i]]; i = r[i]
        return i
    for p in me.polygons:
        a = nadji(p.vertices[0])
        for v in p.vertices[1:]: r[nadji(v)] = a
    g = {}
    for i, v in enumerate(me.vertices): g.setdefault(nadji(i), []).append(v.co)
    gr = {k: klasa(Vector([(min(c[j] for c in L) + max(c[j] for c in L)) / 2 for j in range(3)])) for k, L in g.items()}; izl = {}
    for ime in set(gr.values()):
        q = o.copy(); q.data = me.copy(); bpy.context.scene.collection.objects.link(q); bm = bmesh.new(); bm.from_mesh(q.data); bm.verts.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if gr[nadji(v.index)] != ime], context='VERTS'); bm.to_mesh(q.data); bm.free(); izl[ime] = q
    bpy.data.objects.remove(o); return izl


M, zone = napravi('suton'); G = {}
strana = lambda c: 'S' if c.y < YS + .36 else 'N' if c.y > YN - .36 else 'E' if c.x > XI - .36 else 'W' if c.x < XZ + .36 else 'IN'
krov_ = lambda c: 'KN' if c.y > .02 else 'KS'
nam = set(bpy.data.collections['NAMJESTAJ'].all_objects)
for o in list(bpy.data.objects):
    if o.type == 'LIGHT' or o.parent: continue
    n = o.name.split('.')[0]
    if o in nam: G.setdefault('NAM', []).append(o)
    elif n in ('zidovi', 'fasada', 'okviri', 'stakla', 'vrata', 'lodja_zid'):
        for k, q in ostrva(o, strana).items(): G.setdefault(k, []).append(q)
    elif n in ('krov_lim', 'plafon'):
        for k, q in ostrva(o, krov_).items(): G.setdefault(k, []).append(q)
    elif n in ('led', 'led_kuciste'): G.setdefault('KS', []).append(o)
    elif n in ('terasa', 'sjenka_terase'): G.setdefault('TER', []).append(o)
    else: G.setdefault('TEM', []).append(o)
print('GRUPE', {k: len(v) for k, v in G.items()}, flush=True)

# pomak na početku i vrijeme sjedanja (početak, kraj) u dijelovima cijelog snimka
if st:
    P = dict(TEM=((0, 0, 0), 0, .01), TER=((-4.2, -2.6, 0), .04, .30), IN=((0, 0, 0), 0, .01), NAM=((0, 0, 0), 0, .01), N=((0, 5.2, 0), .10, .38), E=((5.6, 0, 0), .16, .44),
             W=((-4.6, 0, 0), .22, .50), S=((0, -5.4, 0), .28, .56), KN=((0, 2.4, 6.4), .44, .74), KS=((0, -2.0, 7.4), .54, .86))
else:
    P = dict(TEM=((0, 0, 0), 0, .01), TER=((0, 0, 0), 0, .01), NAM=((0, 0, 0), 0, .01), IN=((0, 0, 15), .06, .30), N=((0, 0, 15), .13, .38), E=((0, 0, 15), .19, .45),
             W=((0, 0, 15), .27, .54), S=((0, 0, 15), .35, .62), KN=((0, 0, 14), .48, .76), KS=((0, 0, 14), .58, .86))


def sjedi(t):
    """Brz dolazak, sporo primicanje, pa element sjedne na mjesto."""
    t = max(0, min(1, t)); return 1 - (1 - t) ** 3.2


for k, L in G.items():
    e = bpy.data.objects.new('grupa_' + k, None); bpy.context.scene.collection.objects.link(e)
    for o in L: o.parent = e
    p, a, b = P[k]
    for i in range(-1, N + 1): e.location = Vector(p) * (1 - sjedi((i / (N - 1) - a) / (b - a))); e.keyframe_insert('location', frame=i)
sv = list(bpy.data.lights)
if st:
    podloga(PAPIR['suton']); nebo2('autumn_hill_view_4k.exr', 40, 0.62); sunce(38, 250, 3.4); E0 = {l.name: l.energy * 1.6 for l in sv}
else:
    cx, cy = (min(q[0] for q in zone) + max(q[1] for q in zone)) / 2, (min(q[2] for q in zone) + max(q[3] for q in zone)) / 2
    a = math.radians(212); kam = (36 * math.cos(a), 36 * math.sin(a)); s = bpy.context.scene; s.frame_set(N); ex, ey = centriraj(50, 4.1, kam, -cx, -cy); cx -= ex; cy -= ey
    r = bpy.data.objects.new('sve', None); bpy.context.scene.collection.objects.link(r)
    for o in list(bpy.data.objects):
        if o.parent is None and o is not r: o.parent = r
    r.location = (-cx, -cy, 0)
    travnjak(M, [(q[0] - cx, q[1] - cx, q[2] - cy, q[3] - cy) for q in zone], kam, .6); nebo(D, 68, 1.0); E0 = {l.name: l.energy * 1.2 * 1.4 for l in sv}
W, H = int(par.get('w', 1600)), int(par.get('h', 1000 if st else 900)); podesi(W, H, int(par.get('uz', 48)), 0, prag=0.05); male_teksture()
s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .4
cam = kam_studio(212, 22, float(par.get('mm', 54)), cilj=(-1.6, -1.2, 3.9)) if st else kamera('l', (*kam, 1.95), (0, 0, float(par.get('cz', 4.1))), float(par.get('mm', 50)))
if st: cam.data.shift_x = -.07
cam.data.sensor_fit = 'HORIZONTAL'
led = [m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for m in bpy.data.materials if m.name in ('led', 'sijalica')]; L0 = [x.default_value for x in led]
for i in range(od, do, int(par.get('korak', 1))):
    ime = f'c_{vrsta}{suf}_{i:03d}'; f = os.path.join(OUT, 'sirovo', ime + '.exr')
    if (os.path.exists(f) and os.path.getsize(f) > 3e5) or os.path.exists(os.path.join(OUT, 'sklapanje', ime + '.png')): continue
    q = max(0, min(1, (i / (N - 1) - .88) / .10)); q = .04 + .96 * q * q * (3 - 2 * q)      # vatra gori od početka, ostala svjetla se upale na kraju
    for l in sv: l.energy = E0[l.name] * (1 if l.name.startswith('vatra') else q)
    for x, v in zip(led, L0): x.default_value = v * q
    s.frame_set(i); renderuj(cam, ime + '.png')
javi('kraj')
