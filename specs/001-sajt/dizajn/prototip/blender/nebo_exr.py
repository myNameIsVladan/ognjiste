# blender -b -P nebo_exr.py [-- ime g ime g ...] : od preuzetog neba (.hdr) pravi <ime>_4k.exr za svjetlo i <ime>_g<g>.exr, oštar isječak koji se vidi iza kuće (80° × 54° oko pravca g).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import OpenImageIO as oiio
from alat import PH
D = os.path.join(PH, 'hdri'); a = sys.argv[sys.argv.index('--') + 1:]
def pisi(p, px):
    o = oiio.ImageOutput.create(p); s = oiio.ImageSpec(px.shape[1], px.shape[0], 3, 'half'); s.attribute('compression', 'dwaa'); o.open(p, s); o.write_image(np.ascontiguousarray(px.astype(np.float32))); o.close(); print('NEBO', os.path.basename(p), px.shape, flush=True)
for n, g in zip(a[::2], a[1::2]):
    q4, qg = os.path.join(D, n + '_4k.exr'), os.path.join(D, f'{n}_g{g}.exr')
    if os.path.exists(q4) and os.path.exists(qg): continue
    i = oiio.ImageInput.open(os.path.join(D, n + '_8k.exr')); s = i.spec(); W, H = s.width, s.height; px = np.asarray(i.read_image(0, 3, 'half') if s.nchannels > 3 else i.read_image('half')).reshape(H, W, 3); i.close()
    if not os.path.exists(q4): f = [px[y:y + 256].astype(np.float32).reshape(-1, 2, W // 2, 2, 3).mean((1, 3)) for y in range(0, H, 256)]; pisi(q4, np.concatenate(f)); del f
    x0 = int(((float(g) - 40) % 360) / 360 * W); w = int(80 / 360 * W); y0, y1 = int((90 - 40) / 180 * H), int((90 + 14) / 180 * H); pisi(qg, np.take(px[y0:y1], np.arange(x0, x0 + w) % W, 1)); del px
