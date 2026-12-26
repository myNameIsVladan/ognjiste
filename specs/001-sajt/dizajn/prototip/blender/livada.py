# blender -b -P livada.py -- <kuca,kuca> [w=1920] [h=1080] [uz=64] [suf=] [mob=1]
# Dvanaest kuća na istom mjestu: ista kamera, ista livada, a svjetlo ide od zore do ponoći (pravac A).
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import noise
D, V_ = 'rolling_hills_8k.exr', 'rolling_hills_vece.exr'
# nebo, jačina, vrh sjaja, zasićenost, sunce (visina, azimut, jačina, boja), svjetla u kući
SAT = dict(
    zora=(V_, 1.0, 9, .75, None, .85), rosa=(D, .55, 1.6, .75, (9, 296, 2.8, (1, .78, .58)), .6), jutro=(D, .75, 2.2, .85, (20, 285, 3.6, (1, .88, .74)), .4), prisoje=(D, .85, 2.4, .9, (34, 262, 4.4, (1, .94, .86)), .3),
    podne=(D, .95, 2.6, .9, (56, 235, 5.2, (1, .97, .93)), .3), hlad=(D, .92, 2.6, .9, (48, 200, 5.0, (1, .96, .90)), .3), zavjetrina=(D, .85, 2.4, .95, (32, 178, 4.6, (1, .92, .82)), .4), predah=(D, .75, 2.2, 1.0, (18, 172, 4.4, (1, .82, .62)), .7),
    suton=(D, 1.0, None, 1.0, None, 1.2), sumrak=(V_, 1.0, 9, 1.0, None, .62), mjesecina=(V_, .55, 9, .8, (40, 150, .10, (.72, .82, 1)), .42), ponoc=(V_, .26, 9, .6, (50, 170, .06, (.72, .82, 1)), .26))
NOC = ('zora', 'sumrak', 'mjesecina', 'ponoc')
# ekspozicija, bijela, nijansa pri razvijanju
RAZVOJ = dict(zora=(1.6, 7400, 14), rosa=(.7, 6000, 10), jutro=(.45, 6300, 10), prisoje=(.3, 6300, 8), podne=(.15, 6100, 8), hlad=(.2, 6200, 8), zavjetrina=(.3, 6500, 10), predah=(.4, 7000, 10), suton=(.35, 7000, 10), sumrak=(1.6, 6500, 10), mjesecina=(1.7, 6100, 8), ponoc=(1.7, 6000, 8))

def centriraj(mm, cz, kam, dx, dy):
    """Koliko još pomjeriti kuću ulijevo ili udesno da u kadru stoji tačno u sredini (kamera i predio miruju)."""
    c = Vector((*kam, 1.95)); q = (Vector((0, 0, cz)) - c).to_track_quat('-Z', 'Y').to_matrix(); des, nap = q.col[0], -q.col[2]; P = []; bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.type not in ('MESH', 'CURVE') or o.name not in bpy.context.scene.objects: continue
        for b in o.bound_box: v = o.matrix_world @ Vector(b) + Vector((dx, dy, 0)) - c; P.append(v.dot(des) / v.dot(nap))
    t = -(min(P) + max(P)) / 2 * 36; return t * des.x, t * des.y

def travnjak(M, zone, kam, gusto=0.6):
    """Ista livada za svaku kuću: raspored je uvijek isti, a trava izostaje samo tamo gdje stoji kuća."""
    R_ = random.Random(11); alat.rnd.seed(5); c = col('TEREN'); kx, ky = kam
    def h(x, y):
        dx = max(0, abs(x) - 11.5); dy = max(0, abs(y) - 8.0); k = min(1, math.hypot(dx, dy) / 14); k = k * k * (3 - 2 * k)
        return -0.015 + k * (0.7 * noise.noise(Vector((x * 0.035, y * 0.035, 1.3))) + 0.18 * noise.noise(Vector((x * 0.13, y * 0.13, 4.1)))) + 0.02 * noise.noise(Vector((x * 0.9, y * 0.9, 0)))
    N, R = 220, 170; g = lambda i: math.copysign(abs(i / N * 2 - 1) ** 2.0, i / N * 2 - 1) * R
    v = [(g(i), g(j), h(g(i), g(j))) for j in range(N + 1) for i in range(N + 1)]; f = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]
    me = bpy.data.meshes.new('teren'); me.from_pydata(v, [], f); ul = me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv', [q for lp in me.loops for q in me.vertices[lp.vertex_index].co[:2]])
    for p in me.polygons: p.use_smooth = True
    me.materials.append(pbr('zemlja', 'withered_grass', 0.28, sat=1.25, val=0.42, rough=(0.8, 1), nor=1.0)); c.objects.link(bpy.data.objects.new('teren', me))
    skl = bpy.data.collections.new('IZVORI'); bus = bpy.data.collections.new('busen'); skl.children.link(bus)
    for i in range(8): vlati(M['trava'], bus, i)
    a0, sir, T_ = math.atan2(-ky, -kx), math.radians(31), []
    for r0, r1, gust, sk in ((1.5, 14, 26, .82), (14, 34, 18, 1.0), (34, 75, 7.0, 1.25), (75, 160, 1.8, 1.9)):
        for _ in range(int(sir * (r1 * r1 - r0 * r0) * gust * gusto)):
            r = math.sqrt(R_.uniform(r0 * r0, r1 * r1)); a = a0 + R_.uniform(-sir, sir); w, rz, i = R_.uniform(0.5, 1.08), R_.uniform(0, 6.28), R_.randrange(8); x, y = kx + r * math.cos(a), ky + r * math.sin(a)
            dk = min(max(q[0] - x, x - q[1], q[2] - y, y - q[3]) for q in zone)
            if dk < 0.03 or noise.noise(Vector((x * 0.5, y * 0.5, 3))) < -0.42: continue
            s = sk * w * (1 + 0.75 * noise.noise(Vector((x * 0.11, y * 0.11, 9))))
            if dk < 1.6: s *= 0.38 + 0.39 * dk if dk < 1.0 else 0.77 + 0.23 * (dk - 1) / 0.6
            T_.append((x, y, h(x, y) - 0.02, rz, s, i))
    zasadi('sadnja_trava', bus, T_, c)
    j = bpy.data.collections.new('jela'); skl.children.link(j)
    for o in ucitaj('fir_tree_01', j):
        if not re.search(r'tree_01_[abc]_LOD1$', o.name): me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me) if not me.users else None; continue
        o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
    for o in j.objects:
        for m in o.material_slots: oboji(m.material, .49, .9, 1.1)
    n = len(j.objects); zasadi('sadnja_jela', j, [(x, y, h(x, y) - .15, R_.uniform(0, 6.28), s, i % n) for i, (x, y, s) in enumerate(((6, 44, .8), (12, 50, 1.0), (17, 41, .7), (24, 47, .95), (2, 55, 1.05), (31, 38, .75), (38, 45, 1.0), (45, 33, .8), (52, 41, 1.05), (58, 24, .85), (63, 36, 1.1), (49, 12, .7)))], c)

if __name__ == '__main__':
    mob = 'mob' in par
    for ime in arg[0].split(','):
        t = time.time(); M, zone = napravi(ime); n0, jac, vrh, sat, su, sv = SAT[ime]
        cx, cy = (min(q[0] for q in zone) + max(q[1] for q in zone)) / 2, (min(q[2] for q in zone) + max(q[3] for q in zone)) / 2; a = math.radians(212); Rk = 36; kam = (Rk * math.cos(a), Rk * math.sin(a)); ex, ey = centriraj(50, 4.1, kam, -cx, -cy); cx -= ex; cy -= ey; P = Matrix.Translation((-cx, -cy, 0))
        for o in bpy.data.objects:
            if o.parent is None: o.matrix_world = P @ o.matrix_world                # svaka kuća stoji tačno na istom mjestu
        zone = [(a - cx, b - cx, c - cy, d - cy) for a, b, c, d in zone]
        travnjak(M, zone, kam, float(par.get('gusto', .6)))
        if vrh is None: nebo(n0, 68, jac)
        else: nebo2(n0, 68, jac, vrh, sat)
        if su: sunce(*su)
        for l in bpy.data.lights:
            if l.type != 'SUN':
                l.energy *= sv * 1.4
                if ime in NOC: l.color = (1.0, .66, .36)
        podesi(W, H, int(par.get('uz', 64)), 0, prag=0.045); male_teksture(); s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
        cam = kamera('l', (*kam, 1.95), (0, 0, float(par.get('cz', 4.1))), float(par.get('mm', 50))); cam.data.sensor_fit = 'HORIZONTAL'; javi(f'{ime} sklopljena {time.time() - t:.0f}s'); 
        if 'maska' in par:                      # samo providnost neba, za slova koja stoje iza kuće
            s.camera = cam; s.render.film_transparent = True; s.cycles.samples = 24; s.cycles.use_adaptive_sampling = False; s.cycles.max_bounces = 0
            s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = os.path.join(OUT, f'm_{ime}{suf}.png'); bpy.ops.render.render(write_still=True); print('RENDER maska', ime, flush=True)
        else: renderuj(cam, f'l_{ime}{suf}.png')
