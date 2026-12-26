# python pakuj.py : iz renderi/krug i panorama pravi lagane datoteke za pregledač (webp + dubina) i popis.json
import os, json, glob, re, sys, numpy as np
from PIL import Image, ImageFilter as IF
class nd:       # mali rang filteri preko PIL-a
    r = staticmethod(lambda a, f: np.asarray(Image.fromarray(a.astype(np.float32), 'F').filter(f)))
    median_filter = staticmethod(lambda a, n: nd.r(a, IF.MedianFilter(n)))
    maximum_filter = staticmethod(lambda a, n: nd.r(a, IF.MaxFilter(n)))
    grey_closing = staticmethod(lambda a, size: nd.r(nd.r(a, IF.MaxFilter(size[0])), IF.MinFilter(size[0])))
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(B, '../renderi/krug'); N = os.path.join(B, '../renderi'); I = os.path.join(B, '../proba/mediji'); os.makedirs(I, exist_ok=True)
def dubina(inv, C, R, bliz, bit, izlaz):
    """Inverzna dubina u webp bez gubitaka: medijan 3x3 oko sredine polja, viši bitovi u zelenom, niži u crvenom kanalu."""
    if bit == 11:       # krug: krošnje postaju cjelina (nebo između iglica ide sa drvetom), trava se smiri, prednje ivice prošire za tačku
        inv = nd.median_filter(inv, 5); dal = np.where(inv < 1 / 25, inv, 0); zat = nd.grey_closing(dal, size=(15, 15)); inv = np.where(inv < 1 / 25, np.maximum(inv, zat), inv)
        inv = nd.grey_closing(inv, size=(5, 5)); inv = nd.maximum_filter(inv, 3)
    H, W = inv.shape; ky, kx = H / R, W / C; ys = ((np.arange(R) + .5) * ky).astype(int); xs = ((np.arange(C) + .5) * kx).astype(int)
    st = np.stack([inv[np.clip(ys + i, 0, H - 1)][:, np.clip(xs + j, 0, W - 1)] for i in (-1, 0, 1) for j in (-1, 0, 1)])
    v = np.clip(np.round(np.median(st, 0) * bliz * (2 ** bit - 1)), 0, 2 ** bit - 1).astype(np.uint16); o = np.zeros((R, C, 3), np.uint8)
    o[..., 1] = v >> (bit - 8); o[..., 0] = v & ((1 << (bit - 8)) - 1); Image.fromarray(o).save(izlaz, 'WEBP', lossless=True, quality=100, method=6, exact=True)
def svjez(a, b): return os.path.exists(b) and os.path.getmtime(b) >= os.path.getmtime(a)
DIO = next((tuple(map(int, x[4:].split('/'))) for x in sys.argv if x.startswith('dio=')), None)     # dio=0/3 : samo svaki treći kadar, bez popisa (za rad u više procesa)
popis = {'racunar': {'n': 72, 'R': 22, 'c': [-1.6, -0.9], 'z': 2.35, 'cilj': 2.75, 'mm': 30, 'omjer': 16 / 9, 'C': 640, 'Rd': 360, 'bliz': 3, 'kadrovi': []},
         'telefon': {'n': 72, 'R': 25, 'c': [-1.6, -0.9], 'z': 2.35, 'cilj': 3.3, 'mm': 39, 'omjer': 4 / 5, 'C': 360, 'Rd': 450, 'bliz': 3, 'kadrovi': []}, 'pano': {}}
for vrsta, s in (('racunar', ''), ('telefon', '_m')):
    for i in range(popis[vrsta]['n']):
        if DIO and (i // 2 if vrsta == 'racunar' else i) % DIO[1] != DIO[0]: continue
        a = [os.path.join(K, f'k_{d}{s}_{i:03d}.png') for d in ('dan', 'vece')]
        u = os.path.join(N, 'dubina', f'{"m" if s else "r"}_{i:03d}.npy')
        if not os.path.exists(u) or not all(os.path.exists(x) and os.path.getsize(x) > (9e5 if s else 1.2e6) for x in a): continue
        for x, d in zip(a, ('d', 'v')):
            c = os.path.join(I, f'k{s}_{i:03d}_{d}.webp')
            if not svjez(x, c): Image.open(x).convert('RGB').save(c, quality=80, method=6)
        c = os.path.join(I, f'k{s}_{i:03d}_z.webp')
        if not svjez(u, c) or 'dubina' in sys.argv: dubina(np.load(u).astype(np.float32), popis[vrsta]['C'], popis[vrsta]['Rd'], 3, 11, c)
        popis[vrsta]['kadrovi'].append(i)
if DIO: sys.exit()
for p in glob.glob(os.path.join(N, 'p4_dan_*.png')):
    t = re.search(r'p4_dan_(\w+)\.png', p)[1]; v = p.replace('_dan_', '_vece_')
    if not os.path.exists(v) or not os.path.exists(p[:-4] + '.npy'): continue
    for x, d in ((p, 'd'), (v, 'v')):
        c = os.path.join(I, f'p_{t}_{d}.webp')
        if not svjez(x, c): Image.open(x).convert('RGB').save(c, quality=84, method=6)
    u = p[:-4] + '.npy'; c = os.path.join(I, f'p_{t}_z.webp')
    if not svjez(u, c): dubina(np.load(u).astype(np.float32), 1024, 512, .35, 12, c)
    popis['pano'][t] = True
json.dump(popis, open(os.path.join(I, 'popis.json'), 'w'))
print('racunar', len(popis['racunar']['kadrovi']), 'telefon', len(popis['telefon']['kadrovi']), 'pano', list(popis['pano']), 'MB', round(sum(os.path.getsize(f) for f in glob.glob(I + '/*')) / 1e6, 1))
