# blender -b -P smanji.py : pravi teksture upola manje (najviše 1024 px) u izvor/polyhaven/mala, za kadrove izdaleka. HDRI ostaje pun.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import OpenImageIO as oiio
from alat import PH
n = 0
for koren in ('tex', 'mod'):
    for d, _, f in os.walk(os.path.join(PH, koren)):
        for x in f:
            if not x.lower().endswith(('.jpg', '.jpeg', '.png', '.exr')): continue
            p = os.path.join(d, x); q = os.path.join(PH, 'mala', os.path.relpath(p, PH))
            if os.path.exists(q): continue
            i = oiio.ImageInput.open(p)
            if not i: print('NE', p); continue
            s = i.spec(); w, h, fmt = s.width, s.height, s.format; i.close()
            if max(w, h) <= 1024: continue
            k = 1024 / max(w, h); b = oiio.ImageBufAlgo.resize(oiio.ImageBuf(p), roi=oiio.ROI(0, round(w * k), 0, round(h * k), 0, 1, 0, s.nchannels))
            os.makedirs(os.path.dirname(q), exist_ok=True); b.set_write_format(fmt)
            if q.lower().endswith(('jpg', 'jpeg')): b.specmod().attribute('CompressionQuality', 95)
            if not b.write(q): print('GRESKA', q, b.geterror())
            n += 1
print('SMANJENO', n)
