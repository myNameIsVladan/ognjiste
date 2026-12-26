# python provjeri.py [skloni] : traži kadrove sa ljubičastim mrljama (nedostaje tekstura) i sa neuklonjenim šumom
import os, sys, glob, re, shutil, numpy as np
from PIL import Image, ImageFilter
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../renderi')
def mjere(f):
    im = Image.open(f).convert('RGB'); W, H = im.size; a = np.asarray(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; roze = float(((r > 170) & (b > 170) & (g < np.minimum(r, b) - 38)).mean() * 100)
    g1 = im.convert('L'); d = np.abs(np.asarray(g1).astype(np.int16) - np.asarray(g1.filter(ImageFilter.MedianFilter(3))).astype(np.int16))
    # šum = zrna usamljenih piksela u dijelu slike bez trave (gornjih 55 %)
    gore = d[: int(H * .55)] if 'k_' in os.path.basename(f) else d[int(H * .1): int(H * .4)]
    return roze, float((gore > 9).mean() * 100)
if __name__ == '__main__':
    lose = []; svi = {f: mjere(f) for f in sorted(glob.glob(K + '/krug/k_*.png') + glob.glob(K + '/p4_*.png'))}
    red = lambda f: (re.sub(r'\d+\.png', '', f), int(m[1]) if (m := re.search(r'(\d+)\.png', os.path.basename(f))) else 0)
    for f, (r, s) in svi.items():
        # oko kuće se količina detalja mijenja postepeno, pa šum odaje kadar koji odskače od susjeda
        if os.path.basename(f).startswith('k_'):
            n = 72; sus = sorted((min(abs(red(x)[1] - red(f)[1]), n - abs(red(x)[1] - red(f)[1])), v[1]) for x, v in svi.items() if x != f and red(x)[0] == red(f)[0])[:4]
            sumi = bool(sus) and s > 1.6 * float(np.median([v for _, v in sus])) + 0.8
        else: sumi = s > 8
        l = r > 0.05 or sumi or os.path.getsize(f) < 9e5
        # isti kadar drugi put 'šuman' = takav je motiv, ne greška
        if l and r <= 0.05 and os.path.getsize(f) >= 9e5 and os.path.exists(os.path.join(K, 'staro/lose2', os.path.basename(f))): l = False
        if l or 'sve' in sys.argv: print(f"{os.path.basename(f):24s} roze {r:6.2f}  sum {s:5.2f} {'LOSE' if l else ''}")
        if l: lose.append(f)
    if 'skloni' in sys.argv:
        os.makedirs(K + '/staro/lose', exist_ok=True)
        os.makedirs(K + '/staro/lose2', exist_ok=True)
        for f in lose:
            c = os.path.join(K, 'staro/lose', os.path.basename(f))
            if os.path.exists(c): c = c.replace('staro/lose', 'staro/lose2')
            shutil.move(f, c)
    print('LOSIH', len(lose))
