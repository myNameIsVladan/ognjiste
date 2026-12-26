# blender -b -P pano.py -- <dan|vece> <tacka> <sirina> <uzoraka> [proba] : 360 panorama iz jedne tačke, za obilazak
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *
from memorija import straza
straza()
TACKE = {  # ime: (x, y, z oka)
    'ognjiste': (-2.45, -3.05, POD + 1.5), 'trpeza': (-4.6, 0.25, POD + 1.5), 'terasa': (-8.9, -2.6, POD + 1.5), 'soba': (3.3, -2.2, POD + 1.45)}
if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--') + 1:]
    doba, tac, W, uz = arg[0], arg[1], int(arg[2]), int(arg[3])
    ocisti(); M = materijali(); kuca(M); namjestaj(M)
    teren(M, 0.35, krug=22)
    dan = doba == 'dan'
    nebo('rolling_hills_8k.exr' if dan else 'rolling_hills_vece.exr', 68, 1.0)
    for l in bpy.data.lights:
        l.energy *= (0.75 if dan else 0.5) * (1 if dan or not l.name.startswith('vatra') else 3.5)
    podesi(W, W // 2, uz, 0, prag=0.02 if 'proba' not in arg else 0.06)
    s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
    d = bpy.data.cameras.new('p'); o = bpy.data.objects.new('p', d); s.collection.objects.link(o)
    d.type = 'PANO'; d.panorama_type = 'EQUIRECTANGULAR'; o.location = TACKE[tac]; o.rotation_euler = (math.radians(90), 0, 0)   # sredina slike gleda na sjever (+Y)
    ime = f'p{W // 1024}_{doba}_{tac}'
    if not (os.path.exists(os.path.join(OUT, 'sirovo', ime + '.exr')) and os.path.getsize(os.path.join(OUT, 'sirovo', ime + '.exr')) > 3e7) or 'proba' in arg:
        renderuj(o, ime + '.png')
