# blender -b -P dubine.py -- [mob] : precizna dubina za sve kadrove kruga (jedan uzorak, bez neba i svjetla), u renderi/dubina/*.npy (inverzna, float16)
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *
from memorija import straza
import numpy as np
straza()
arg = sys.argv[sys.argv.index('--') + 1:]; mob = 'mob' in arg; n = 72
IZ = os.path.join(OUT, 'dubina'); os.makedirs(IZ, exist_ok=True)
ocisti(); M = materijali(); kuca(M); namjestaj(M); teren(M, 0.6, krug=25 if mob else 22)
s = bpy.context.scene; podesi(720 if mob else 1280, 900 if mob else 720, 1, 0); c = s.cycles
c.use_adaptive_sampling = False; c.max_bounces = 8; c.transmission_bounces = 8; c.diffuse_bounces = 0; c.glossy_bounces = 0; s.cycles.filter_width = 0.02
for l in list(bpy.data.lights): l.energy = 0
R, cx, cy = (25.0 if mob else 22.0), -1.6, -0.9
cam = kamera('krug', (0, -10, 2), (0, 0, 2), 39 if mob else 30)
if mob: cam.data.sensor_fit = 'HORIZONTAL'
import OpenImageIO as oiio
for i in range(n):
    f = os.path.join(IZ, f'{"m" if mob else "r"}_{i:03d}.npy')
    if os.path.exists(f): continue
    a = math.radians(212 + 360 * i / n); cam.location = (cx + R * math.cos(a), cy + R * math.sin(a), 2.35)
    cam.rotation_euler = (Vector((cx, cy, 2.75 if not mob else 3.3)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    renderuj(cam, f'_dub{"m" if mob else ""}.png')
    e = oiio.ImageInput.open(os.path.join(OUT, 'sirovo', f'_dub{"m" if mob else ""}.exr')); j = 0; d = None
    while e.seek_subimage(j, 0):
        sp = e.spec(); ch = [k for k, x in enumerate(sp.channelnames) if 'Depth' in x]
        if ch: d = np.asarray(e.read_image(j, 0, ch[0], ch[0] + 1, 'float')).reshape(sp.height, sp.width); break
        j += 1
    e.close(); inv = np.where((d > .01) & (d < 900), 1 / np.maximum(d, .01), 0); np.save(f, inv.astype(np.float16))
    print('DUBINA', i, round(float(1 / inv.max()), 2), round(float((inv == 0).mean()), 3), flush=True)
