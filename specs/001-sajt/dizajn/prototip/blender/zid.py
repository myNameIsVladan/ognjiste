# blender -b -P zid.py -- <od> <do> [w=1400] [h=1000] [uz=48] [n=24]
# Zid po slojevima: kadar 0 = sastavljen, n-1 = rastavljen. Uz to piše renderi/zid.json sa mjestom svakog sloja na slici.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
from mathutils import noise
N_ = int(par.get('n', 24)); X0, X1, ZV = -0.72, 0.72, 1.92

def talas(ime, mat, y, amp, gust=60):
    """Tanka folija ili meka ploča sa blago neravnom površinom."""
    me = bpy.data.meshes.new(ime); n = gust; v, f = [], []
    for s_, yy in ((0, y[0]), (1, y[1])):
        for j in range(n + 1):
            for i in range(n + 1):
                x, z = X0 + (X1 - X0) * i / n, ZV * j / n; k = min(1, min(i, n - i, j, n - j) / 3); v.append((x, yy + (amp * noise.noise(Vector((x * 3.1, z * 2.3, 2))) + amp * .5 * noise.noise(Vector((x * 9, z * 7, 5)))) * k, z))
    m = (n + 1) ** 2
    for j in range(n):
        for i in range(n):
            a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1)); f.append((m + a, m + a + n + 1, m + a + n + 2, m + a + 1))
    rub = [j * (n + 1) for j in range(n + 1)]; des = [j * (n + 1) + n for j in range(n + 1)]; dno = list(range(n + 1)); vrh = [n * (n + 1) + i for i in range(n + 1)]
    for L in (rub, des, dno, vrh): f += [(a, b, m + b, m + a) for a, b in zip(L, L[1:])]
    me.from_pydata(v, [], f); ul = me.uv_layers.new(name='UVMap')
    for lp in me.loops: q = me.vertices[lp.vertex_index].co; ul.data[lp.index].uv = (q.x, q.z)
    for p in me.polygons[:2 * n * n]: p.use_smooth = True
    me.materials.append(mat); o = bpy.data.objects.new(ime, me); bpy.context.scene.collection.objects.link(o); return o

def slojevi(M):
    """Od spolja ka unutra. Vraća [(ime, y0, y1, [objekti])]; spolja je manje y."""
    S = []; y = 0.0; K = bpy.context.scene.collection
    def sloj(ime, deb, objekti): nonlocal y; S.append((ime, y, y + deb, objekti)); y += deb
    d = Dio('fasada', M['fasada'], K, .0015, seg=1); x = X0
    while x < X1 - .01: b = min(x + .114, X1); d.kvadar(x, b, y, y + .022, 0, ZV, (0, 0, 1)); x += .12
    sloj('fasada', .022, [d.gotovo()])
    d = Dio('letve', M['smreka'], K, .002)
    for x in (X0 + .03, -.03, X1 - .09): d.kvadar(x, x + .06, y + .025, y + .05, 0, ZV)
    for i in range(4): z = .08 + i * (ZV - .22) / 3; d.kvadar(X0, X1, y, y + .025, z, z + .06)
    sloj('letve', .05, [d.gotovo()])
    fol = cist('folija', (.035, .04, .046), .62, sum_r=.12); sloj('folija', .003, [talas('folija', fol, (y, y + .003), .006)])
    vl = pbr('vlakna', 'rough_linen', 1.7, sat=0.0, val=1.0, rough=(.9, 1), nor=1.5, boja=(.42, .27, .15))
    d = Dio('vlakna', vl, K, .003)
    for a, b in ((0, .62), (.622, 1.29), (1.292, ZV)): d.kvadar(X0, X1, y, y + .06, a, b)
    sloj('vlakna', .06, [d.gotovo()])
    d = Dio('ram', M['smreka'], K, .003); st = [X0, -.03, X1 - .06]
    for x in st: d.kvadar(x, x + .06, y, y + .2, .06, ZV - .06)
    for z in (0, ZV - .06): d.kvadar(X0, X1, y, y + .2, z, z + .06)
    o1 = d.gotovo(); vu = pbr('vuna', 'rough_linen', .9, sat=0.0, val=1.0, rough=(.95, 1), nor=2.4, boja=(.66, .56, .40), sheen=.3); O = [o1]
    for a, b, h in ((X0 + .062, -.032, ZV - .062), (.032, X1 - .062, ZV - .062)):
        d = Dio('vuna', vu, K, .012, seg=3); z = .062
        while z < h - .02: e = min(z + .6, h); d.kvadar(a, b, y + .006, y + .194, z, e - .003); z = e
        o = d.gotovo(); m = o.modifiers.new('sitno', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = m.render_levels = 4
        t = bpy.data.textures.new('pahulje', 'CLOUDS'); t.noise_scale = .035; q = o.modifiers.new('pahulje', 'DISPLACE'); q.texture = t; q.strength = .014; q.mid_level = .6; O.append(o)
    sloj('ram', .2, O)
    d = Dio('ploca', M['plafon'], K, .002)
    for a, b in ((X0, -.002), (.002, X1)): d.kvadar(a, b, y, y + .015, 0, ZV)
    tr = Dio('traka', cist('traka', (.10, .16, .15), .5), K); tr.kvadar(-.035, .035, y + .0151, y + .0157, 0, ZV)
    sloj('ploca', .015, [d.gotovo(), tr.gotovo()])
    d = Dio('instalacije', M['smreka'], K, .002)
    for i in range(4): z = .02 + i * (ZV - .09) / 3; d.kvadar(X0, X1, y, y + .05, z, z + .05)
    ob = [d.gotovo()]; gum = cist('gibljiva', (.42, .13, .03), .5); siva = cist('kutija', (.05, .055, .06), .5)
    for x in (.18, .24): ob.append(cijev('cijev', [(x, y + .064, ZV), (x, y + .064, 1.2), (x + .02, y + .064, .7), (.3, y + .05, .38)], .0125, gum, K))
    k = Dio('kutija', siva, K, .006); k.kvadar(.262, .338, y + .004, y + .05, .28, .356); ob.append(k.gotovo()); sloj('instalacije', .08, ob)
    d = Dio('gips', cist('gips_ploca', (.74, .735, .715), .9, sum_r=.04), K, .0015); d.kvadar(X0, X1, y, y + .0125, 0, ZV); d.kvadar(X0, X1, y + .013, y + .0255, 0, ZV); sloj('gips', .0255, [d.gotovo()])
    return S

ocisti(); M = jos_materijala(materijali()); S = slojevi(M); podloga(PAPIR['podne']); n = len(S); RAZ = float(par.get('raz', .30))
def polozaj(t):
    """Slojevi se odvajaju spolja prema unutra, svaki malo poslije prethodnog; spoljni odlazi najdalje."""
    for i, (_, _, _, obj) in enumerate(S):
        q = 0
        for j in range(i, n - 1): p = max(0, min(1, (t - j * .07) / (1 - (n - 2) * .07))); q += RAZ * p * p * (3 - 2 * p)
        for o in obj: o.delta_location = (0, -q, 0)
nebo2('autumn_hill_view_4k.exr', 40, .62); sunce(40, 195, 3.2, (1, .95, .88), 1.2)
polozaj(1); bpy.context.view_layer.update(); y1 = S[-1][2]; sre = Vector((0, (y1 - RAZ * (n - 1)) / 2, ZV * .47))
az, vis = math.radians(float(par.get('az', 212))), math.radians(float(par.get('vis', 20))); R = 14
cam = kamera('z', sre + R * Vector((math.cos(vis) * math.cos(az), math.cos(vis) * math.sin(az), math.sin(vis))), sre, float(par.get('mm', 118))); u_sredinu(cam, W, H)
from bpy_extras.object_utils import world_to_camera_view as wv
s = bpy.context.scene; tac = {}
for i, (ime, a, b, obj) in enumerate(S):
    q = RAZ * (n - 1 - i); v = [wv(s, cam, Vector((X0, (a + b) / 2 - q, z))) for z in (0, ZV)]; g = wv(s, cam, Vector((X0 + .0, a - q, ZV * .5))); tac[ime] = dict(vrh=[round(v[1].x * 100, 2), round(100 - v[1].y * 100, 2)], dno=[round(v[0].x * 100, 2), round(100 - v[0].y * 100, 2)])
json.dump(tac, open(os.path.join(OUT, 'zid.json'), 'w'), indent=1)
podesi(W, H, int(par.get('uz', 48)), 0, prag=.03); male_teksture()
for f in range(int(arg[0]), int(arg[1])):
    if os.path.exists(os.path.join(OUT, 'sirovo', f'z_zid_{f:03d}.exr')) and 'opet' not in par: continue
    polozaj(f / (N_ - 1)); renderuj(cam, f'z_zid_{f:03d}.png')
