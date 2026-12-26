# blender -b -P enterijer.py -- <kadar,kadar> [w=1600] [h=1000] [uz=96] [suf=]
# Mirni kadrovi iz Sutona, isti model i isto svjetlo kao u obilasku (pano.py). Izlaz: sirovo/e_<kadar><suf>.exr
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *
from memorija import straza
straza()
KADAR = {  # ime: (doba, oko, cilj, mm)
    'dnevna': ('vece', (-0.75, -2.95, POD + 1.38), (-6.2, 0.75, POD + 1.22), 21),
    'vatra': ('dan', (-4.75, 1.15, POD + 1.32), (-0.5, -1.65, POD + 1.12), 23),
    'trpeza': ('dan', (-2.9, -2.7, POD + 1.36), (-5.9, 2.0, POD + 1.10), 24),
    'terasa': ('vece', (-9.9, -4.9, 1.75), (-5.2, 0.6, 1.95), 24)}
if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--') + 1:]; par = dict(a.split('=', 1) for a in arg if '=' in a)
    W, H, uz, suf = int(par.get('w', 1600)), int(par.get('h', 1000)), int(par.get('uz', 96)), par.get('suf', '')
    for k in arg[0].split(','):
        doba, oko, cilj, mm = KADAR[k]; dan = doba == 'dan'
        ocisti(); M = materijali(); kuca(M); namjestaj(M); teren(M, 0.35, krug=22)
        nebo('rolling_hills_8k.exr' if dan else 'rolling_hills_vece.exr', 68, 1.0)
        for l in bpy.data.lights: l.energy *= (0.75 if dan else 0.5) * (1 if dan or not l.name.startswith('vatra') else 3.5)
        podesi(W, H, uz, 0, prag=0.02); s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
        renderuj(kamera(k, oko, cilj, mm), f'e_{k}{suf}.png')
