# blender -b -P pod.py -- <hrast,orah,siv> [w=1600] [h=1000] [uz=96]
# Trpeza Sutona sa drugim podom: ista kamera i svjetlo kao enterijer.py, mijenja se samo pod. Izlaz: sirovo/i_pod_<ime>.exr
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enterijer import *
from suton import pbr
POD_ = {
    'hrast': None,
    'orah': dict(tex='oak_veneer_01', skala=0.55, hue=0.485, sat=1.0, val=0.40, raspon=0.20, rough=(0.28, 0.62), nor=0.6),
    'siv': dict(tex='white_oak_veneer', skala=0.55, sat=0.30, val=0.95, raspon=0.13, rough=(0.32, 0.68), nor=0.6)}
arg = sys.argv[sys.argv.index('--') + 1:]
par = dict(a.split('=', 1) for a in arg if '=' in a)
for ime in arg[0].split(','):
    doba, oko, cilj, mm = KADAR['trpeza']
    ocisti(); M = materijali()
    if POD_[ime]: M['pod'] = pbr('pod', **POD_[ime])
    kuca(M); namjestaj(M); teren(M, 0.35, krug=22)
    nebo('rolling_hills_8k.exr', 68, 1.0)
    for l in bpy.data.lights: l.energy *= 0.75
    podesi(int(par.get('w', 1600)), int(par.get('h', 1000)), int(par.get('uz', 96)), 0, prag=0.02)
    s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
    renderuj(kamera('pod', oko, cilj, mm), f'i_pod_{ime}.png')
