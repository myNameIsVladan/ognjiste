# blender -b -P boje.py : traži boju papira (odbijanje svjetla) tako da u gotovoj slici bude tačno zadata boja; piše papir.json
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1] + ['--', 'x']
from studio import *
CILJ = dict(zora='DDC3B4', rosa='A7BAB0', jutro='E0D6B2', prisoje='BCCFD6', podne='E7E7E2', hlad='7E9779', zavjetrina='8CABBD', predah='CF9C52', suton='B34E2A', sumrak='594E5C', mjesecina='26405E', ponoc='141E1C')
lin = lambda h: np.array([((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)])
import numpy as np
R = {}
for tam in (0, 1):
    L = [k for k in CILJ if (k in ('sumrak', 'mjesecina', 'ponoc')) == bool(tam)]; al = {k: np.clip(lin(CILJ[k]), .01, .8) for k in L}
    for krug in range(9):
        ocisti(); s = bpy.context.scene
        for i, k in enumerate(L):
            o = podloga(tuple(al[k])); o.data.materials[0].name = k; o.scale = (.0012, 1, 1); o.location = ((i - (len(L) - 1) / 2) * 1.0, 0, 0)
        nebo2('autumn_hill_view_4k.exr', 40, 0.62 if not tam else 0.30); sunce(38, 250, 3.4 if not tam else 1.0, (1, .95, .88) if not tam else (.80, .88, 1))
        podesi(len(L) * 8, 8, 256, float(0.5), prag=0.005); c = kamera('c', (0, 0, 20), (0, 0.0001, 0), 50); c.data.type = 'ORTHO'; c.data.ortho_scale = len(L); c.rotation_euler = (0, 0, 0); s.camera = c
        s.render.image_settings.file_format = 'PNG'; s.render.filepath = os.path.join(OUT, '_boje.png'); bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(s.render.filepath); im.colorspace_settings.name = 'Non-Color'; a = np.array(im.pixels[:]).reshape(8, len(L) * 8, 4)[..., :3]
        g = 0
        for i, k in enumerate(L):
            v = a[2:6, i * 8 + 2:i * 8 + 6].mean((0, 1)); l = np.where(v > .04, ((v + .055) / 1.055) ** 2.4, v / 12.92); t = lin(CILJ[k]); al[k] = np.clip(al[k] * np.clip(t / np.maximum(l, 1e-4), .3, 3) ** .8, .001, .97); g = max(g, np.abs(v * 255 - [int(CILJ[k][j:j + 2], 16) for j in (0, 2, 4)]).max()); R[k] = [round(float(x), 4) for x in al[k]]
        print('KRUG', tam, krug, round(float(g), 1), flush=True)
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'papir.json'), 'w')); print(R)
