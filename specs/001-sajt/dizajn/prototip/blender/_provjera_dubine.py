import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *
import OpenImageIO as oiio
f = oiio.ImageInput.open(os.path.join(OUT, 'staro', 'k_vece_000.exr')); i = 0
while f.seek_subimage(i, 0):
    s = f.spec(); ch = [k for k, n in enumerate(s.channelnames) if 'Depth' in n]
    if ch: d = np.asarray(f.read_image(i, 0, ch[0], ch[0] + 1, 'float')).reshape(s.height, s.width); break
    i += 1
a = math.radians(212); P = Vector((-1.6 + 22 * math.cos(a), -0.9 + 22 * math.sin(a), 2.35)); fw = (Vector((-1.6, -0.9, 2.75)) - P).normalized(); r = fw.cross(Vector((0, 0, 1))).normalized(); u = r.cross(fw)
for ime, X in (('stub lodje', (LODJA + 0.08, YS + 0.02, 1.5)), ('ugao terase', (-1.4, -7.4, POD - 0.05)), ('dimnjak', None)):
    if not X: continue
    v = Vector(X) - P; z = v.dot(fw); px = int((0.5 + 0.5 * v.dot(r) / z / 0.6) * 1600); py = int((0.5 - 0.5 * v.dot(u) / z / 0.3375) * 900)
    q = d[max(0, py - 4):py + 5, max(0, px - 4):px + 5]; print('PROVJERA', ime, 'px', px, py, 'udaljenost', round(v.length, 2), 'z', round(z, 2), 'izmjereno', round(float(np.min(q)), 2), round(float(np.median(q)), 2))
