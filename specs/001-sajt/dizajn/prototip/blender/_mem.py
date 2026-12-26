import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *; from memorija import javi
javi('start'); ocisti(); M = materijali(); javi('materijali'); kuca(M); javi('kuca'); namjestaj(M); javi('namjestaj'); teren(M, 0.6, krug=22); javi('teren')
nebo('rolling_hills_8k.exr', 68, 1.0); javi('nebo')
print('SLIKE', sorted([(i.name, i.size[0] if i.has_data else 0) for i in bpy.data.images if i.users], key=lambda x: -x[1])[:60], len(bpy.data.images))
print('MREZE', len(bpy.data.meshes), sorted([(m.name, len(m.polygons)) for m in bpy.data.meshes], key=lambda x: -x[1])[:25])
print('OBJEKTI bez scene', len([o for o in bpy.data.objects if not o.users_scene]), 'svi', len(bpy.data.objects))
import threading, time, os
from memorija import moja, slobodno
def prati():
    while True:
        time.sleep(1.5); a, b = moja(); print(f'   t {a} vrh {b} slob {slobodno()}', flush=True)
        if slobodno() < 250: print('PREKID', flush=True); os._exit(3)
threading.Thread(target=prati, daemon=True).start()
podesi(1600, 900, 8, 0, prag=0.05); bpy.context.scene.cycles.use_auto_tile=True; bpy.context.scene.cycles.tile_size=int(os.environ.get('PLOCA','2048')); cam = kamera('k', (-20.3, -12.6, 2.35), (-1.6, -.9, 2.75), 30); renderuj(cam, 'mem_test.png'); javi('poslije')
