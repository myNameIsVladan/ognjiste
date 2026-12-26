# blender -b -P kruzenje.py -- <dan|vece> <broj> <od> <do> [mob] [uz=64] [sirina=1600]
# Kadrovi kruga oko kuće za pregledač. Preskače već gotove, pa se može prekinuti i nastaviti.
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *
from memorija import straza, javi
straza()
arg = sys.argv[sys.argv.index('--') + 1:]
doba, n, od, do = arg[0], int(arg[1]), int(arg[2]), int(arg[3])
par = dict(a.split('=') for a in arg if '=' in a); mob = 'mob' in arg
ocisti(); M = materijali(); kuca(M); javi('kuca'); namjestaj(M); javi('namjestaj')
c, h = teren(M, float(par.get('gusto', 0.6)), krug=25 if mob else 22); javi('teren')
dan = doba == 'dan'
nebo('rolling_hills_8k.exr' if dan else 'rolling_hills_vece.exr', 68, 1.0)
for l in bpy.data.lights:
    l.energy *= (1.2 if dan else 0.5) * (1 if dan or not l.name.startswith('vatra') else 3.5)
W = int(par.get('sirina', 900 if mob else 1600)); H = int(W * (5 / 4 if mob else 9 / 16))
podesi(W, H, int(par.get('uz', 64)), 0, prag=0.05 if dan else 0.04)
male_teksture()                                                      # kuća je 22 m daleko, 1024 px je i dalje sitnije od jedne tačke slike
bpy.context.scene.cycles.use_auto_tile = True; bpy.context.scene.cycles.tile_size = 512      # manji vrh memorije
R, cx, cy = (25.0 if mob else 22.0), -1.6, -0.9
cam = kamera('krug', (0, -10, 2), (0, 0, 2), 39 if mob else 30)
if mob: cam.data.sensor_fit = 'HORIZONTAL'
ima = lambda f, n: os.path.exists(f) and os.path.getsize(f) > n
gotovo = 0; red = []
for k in (8, 4, 2, 1): red += [i for i in range(0, n, k) if i not in red]
for i in red[od:do]:
    ime = f'k_{doba}{"_m" if mob else ""}_{i:03d}'
    if ima(os.path.join(OUT, 'sirovo', ime + '.exr'), 5e6) or ima(os.path.join(OUT, 'krug', ime + '.png'), 9e5 if mob else 1.2e6): continue
    if gotovo >= int(par.get('najvise', 5)): print('JOS IMA', flush=True); break
    gotovo += 1
    a = math.radians(212 + 360 * i / n)
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    cam.location = (x, y, 2.35)
    cam.rotation_euler = (Vector((cx, cy, 2.75 if not mob else 3.3)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    for pokusaj in range(3):
        renderuj(cam, ime + '.png')
        if os.path.getsize(os.path.join(OUT, 'sirovo', ime + '.exr')) > W * H * 7: break
        print('PONOVO', ime, flush=True); time.sleep(5)
javi('kraj')
