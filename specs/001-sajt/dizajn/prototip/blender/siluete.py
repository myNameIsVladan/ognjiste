# blender -b -P siluete.py -- <kuca,kuca> [w=800] [h=500] : tačan obris kuće iz iste kamere kao studio.py, za izrezivanje minijatura. Izlaz: renderi/z_<kuca>.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
for ime in arg[0].split(','):
    napravi(ime); podesi(W, H, 16, 0, prag=0.1); s = bpy.context.scene
    cam = kam_studio(); u_sredinu(cam, W, H); s.camera = cam; s.render.film_transparent = True; s.cycles.samples = 16; s.cycles.use_adaptive_sampling = False; s.cycles.max_bounces = 0; s.cycles.use_denoising = False
    bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, float(par.get('tlo', 0)))); bpy.context.object.name = 'tlo_zaklon'; bpy.context.object.is_holdout = True   # zemlja sakriva temelj
    i = s.render.image_settings; i.file_format = 'PNG'; i.color_mode = 'RGBA'; s.render.filepath = os.path.join(OUT, f'z_{ime}.png'); bpy.ops.render.render(write_still=True); print('RENDER obris', ime, flush=True)
