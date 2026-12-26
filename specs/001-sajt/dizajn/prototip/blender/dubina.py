# blender -b -P dubina.py -- <ime.exr> <izlaz.u16> <kolona> <redova> : dubina iz sirovog kadra u mali Uint16 (inverzna, 0 = nebo)
import numpy as np, sys, os
def dubina(exr, izlaz, C, R, najblize=0.35):
    import OpenImageIO as oiio
    f = oiio.ImageInput.open(exr); i = 0; d = None
    while f.seek_subimage(i, 0):
        s = f.spec()
        ch = [k for k, n in enumerate(s.channelnames) if 'Depth' in n]
        if ch: d = np.asarray(f.read_image(i, 0, ch[0], ch[0] + 1, 'float')).reshape(s.height, s.width); break
        i += 1
    f.close()
    if d is None: print('NEMA DUBINE', exr); return
    H, W = d.shape; inv = np.where((d > 0.01) & (d < 900), 1 / np.maximum(d, 0.01), 0)
    if izlaz.endswith('.npy'): np.save(izlaz, inv[::2, ::2].astype(np.float16)); print('DUBINA', izlaz, flush=True); return
    # medijan po polju: bez šuma, a ivice ostaju oštre
    ys = (np.arange(R) + 0.5) / R * H; xs = (np.arange(C) + 0.5) / C * W; k = max(1, int(min(H / R, W / C) // 2))
    st = np.stack([inv[np.clip(ys + a, 0, H - 1).astype(int)][:, np.clip(xs + b, 0, W - 1).astype(int)] for a in (-k / 2, 0, k / 2) for b in (-k / 2, 0, k / 2)])
    q = np.median(st, 0); np.clip(q * najblize * 65535, 0, 65535).astype('<u2').tofile(izlaz)
    print('DUBINA', os.path.basename(izlaz), C, R, 'min/max m', round(float(1 / max(q.max(), 1e-6)), 2), round(float(1 / max(q[q > 0].min(), 1e-6)), 1), 'nebo %', round(float((q == 0).mean() * 100), 1), flush=True)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; dubina(a[0], a[1], *(map(int, a[2:4]) if len(a) > 3 else (0, 0)))
