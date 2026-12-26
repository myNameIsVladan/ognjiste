# blender -b -P izgled.py -- <sta,sta> [w=1920] [h=1080] [uz=64]
# Konfigurator: Suton na istoj livadi, istom kamerom i svjetlom kao l_suton, a mijenja se samo jedan materijal.
# sta: fasada_siva, fasada_ugalj, fasada_krec, krov_rdja, krov_siva, stolarija_bijela, stolarija_hrast, maska (R fasada, G krov, B stolarija), prazno, temelj, isjecak (kuća bez predjela, sa sjenkom)
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livada import *

def zamijeni(M, sta, novo):
    n = 0
    for o in bpy.data.objects:
        for sl in getattr(o, 'material_slots', []):
            if sl.material and sl.material.name == M[sta].name: sl.material = novo; n += 1
    print('ZAMJENA', sta, n, flush=True)

def boja_id(ime, b):
    m, nt, _ = nov(ime); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*b, 1); nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); return m

IZBOR = dict(fasada_siva=('fasada', 'aris'), fasada_ugalj=('fasada', 'ugalj'), fasada_krec=('fasada', 'krec'), krov_rdja=('lim', 'lim_r'), krov_siva=('lim', 'lim_s'), stolarija_bijela=('alu', None), stolarija_hrast=('alu', 'tamni_hrast'))
for sta in arg[0].split(','):
    M, zone = napravi('suton'); n0, jac, vrh, sat, su, sv = SAT['suton']; a = math.radians(212); Rk = 36; kam = (Rk * math.cos(a), Rk * math.sin(a))
    cx, cy = (min(q[0] for q in zone) + max(q[1] for q in zone)) / 2, (min(q[2] for q in zone) + max(q[3] for q in zone)) / 2; ex, ey = centriraj(50, 4.1, kam, -cx, -cy); cx -= ex; cy -= ey; P = Matrix.Translation((-cx, -cy, 0))
    for o in bpy.data.objects:
        if o.parent is None: o.matrix_world = P @ o.matrix_world
    zone = [(q - cx, b - cx, c - cy, d - cy) for q, b, c, d in zone]
    if sta in ('prazno', 'temelj'):                       # prazna livada, odnosno samo ploca i terasa
        ostaje = ('temelj', 'terasa', 'sjenka_terase', 'staza', 'sljunak') if sta == 'temelj' else ()
        for o in list(bpy.data.objects):
            if o.name.split('.')[0] not in ostaje: bpy.data.objects.remove(o)
        if sta == 'prazno': zone = [(400, 401, 400, 401)]
    if sta != 'isjecak': travnjak(M, zone, kam, .6)
    if sta in IZBOR:
        k, v = IZBOR[sta]; zamijeni(M, k, M[v] if v else cist('bijela', (.62, .62, .60), .42, sum_r=.05))
    nebo(n0, 68, jac)
    for l in bpy.data.lights:
        if l.type != 'SUN': l.energy *= sv * 1.4
    podesi(W, H, int(par.get('uz', 64)), 0, prag=0.045); male_teksture(); s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
    cam = kamera('l', (*kam, 1.95), (0, 0, 4.1), 50); cam.data.sensor_fit = 'HORIZONTAL'; s.camera = cam; st = s.render.image_settings
    if sta == 'maska':
        B = {M['fasada'].name: boja_id('id_f', (1, 0, 0)), M['lim'].name: boja_id('id_k', (0, 1, 0)), M['alu'].name: boja_id('id_s', (0, 0, 1))}; c0 = boja_id('id_0', (0, 0, 0)); st_ = M['staklo'].name
        for o in bpy.data.objects:
            for sl in getattr(o, 'material_slots', []):
                if sl.material and sl.material.name != st_: sl.material = B.get(sl.material.name, c0)
        t = M['staklo'].node_tree; tr = t.nodes.new('ShaderNodeBsdfTransparent'); t.links.new(tr.outputs[0], t.nodes['Material Output'].inputs[0])
        s.world.node_tree.nodes.clear(); s.view_settings.view_transform = 'Raw'; s.view_settings.look = 'None'; s.view_settings.exposure = 0; s.cycles.samples = 48; s.cycles.use_adaptive_sampling = False; s.cycles.max_bounces = 0
        st.file_format = 'PNG'; st.color_mode = 'RGB'; s.render.filepath = os.path.join(OUT, 'i_maska.png'); bpy.ops.render.render(write_still=True); print('RENDER i_maska.png', flush=True)
    elif sta == 'isjecak':
        me = bpy.data.meshes.new('tlo'); me.from_pydata([(-60, -60, .02), (60, -60, .02), (60, 60, .02), (-60, 60, .02)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('tlo', me); s.collection.objects.link(o); o.is_shadow_catcher = True
        s.render.film_transparent = True; s.cycles.film_transparent_glass = True; s.cycles.use_denoising = True; s.cycles.samples = 160; s.view_settings.exposure = .35
        s.view_settings.use_white_balance = True; s.view_settings.white_balance_temperature = 7000; s.view_settings.white_balance_tint = 10
        st.file_format = 'PNG'; st.color_mode = 'RGBA'; s.render.filepath = os.path.join(OUT, 'i_isjecak.png'); bpy.ops.render.render(write_still=True); print('RENDER i_isjecak.png', flush=True)
    else: renderuj(cam, f'i_{sta}.png')
