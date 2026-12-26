# python pripremi.py : od rendera pravi slike za pravce (pravci/slike). Obrađuje samo ono što je gotovo i novije od izlaza.
import os, sys, json, glob, subprocess
import numpy as np
from PIL import Image, ImageFilter
R, S = 'renderi/', 'pravci/slike/'
K = 'zora rosa jutro prisoje podne hlad zavjetrina predah suton sumrak mjesecina ponoc'.split()
for d in ('s', 'l', 'n', 'z', 'e', 'c'): os.makedirs(S + d, exist_ok=True)
def novo(iz, u): return os.path.exists(iz) and (not os.path.exists(u) or os.path.getmtime(iz) > os.path.getmtime(u))
def ravno(im, cilj=None): # šum u jednobojnoj podlozi se svede na jednu boju, da kompresija ne ostavi mrlje; sjenke ostaju
    a = np.asarray(im).astype(float); b = np.median(np.concatenate([a[:40, :40].reshape(-1, 3), a[:40, -40:].reshape(-1, 3), a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)]), 0) if cilj is None else np.array(cilj, float)
    m = np.asarray(im.filter(ImageFilter.GaussianBlur(6))).astype(float); t = np.clip((np.maximum(np.abs(m - b).max(2), np.abs(a - b).max(2) * .6) - 4) / 5, 0, 1)[..., None]
    return Image.fromarray((b + (a - b) * t).round().clip(0, 255).astype('uint8'))
def web(iz, u, w, q=82, cista=False):
    if not novo(iz, u): return
    im = Image.open(iz).convert('RGB'); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width != w else im; im = ravno(im) if cista else im; im.save(u, quality=q, method=6)
M = json.load(open(S + 'mjere.json')) if os.path.exists(S + 'mjere.json') else {'boje': {}, 'mini': {}}
for k in K:
    p = R + f'ponuda/s_{k}.png'; web(p, S + f's/{k}.webp', 1600, 84, True); web(p, S + f's/{k}-m.webp', 800, 84, True)
    if os.path.exists(p):
        a = np.asarray(Image.open(p).convert('RGB')).astype(float); h, w = a.shape[:2]; r = np.concatenate([a[:40, :40].reshape(-1, 3), a[:40, -40:].reshape(-1, 3), a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)])
        M['boje'][k] = '#%02x%02x%02x' % tuple(int(round(x)) for x in np.median(r, 0)); M.setdefault('uglovi', {})[k] = [[int(round(x)) for x in np.median(q.reshape(-1, 3), 0)] for q in (a[:40, :40], a[:40, -40:], a[-40:, :40], a[-40:, -40:])]
    z = R + f'z_{k}.png'; u = S + f'z/{k}.webp'
    if os.path.exists(p) and os.path.exists(z) and (novo(p, u) or novo(z, u)):
        al = Image.open(z).getchannel('A').filter(ImageFilter.MinFilter(3)).resize((800, 500), Image.LANCZOS); im = Image.open(p).convert('RGB').resize(al.size, Image.LANCZOS); im.putalpha(al); b = al.point(lambda v: 255 if v > 24 else 0).getbbox(); im.crop(b).save(u, quality=88, method=6); M['mini'][k] = [b[2] - b[0], b[3] - b[1]]
    for n, w, wm in (('', 1920, 1280), ('_m', 900, 700)):
        t = '-p' if n else ''; web(R + f'ponuda/l_{k}{n}.png', S + f'l/{k}{t}.webp', w, 80)
        m, u = R + f'm_{k}{n}.png', S + f'n/{k}{t}.webp'
        if novo(m, u):
            al = Image.open(m).getchannel('A').point(lambda v: 255 - v); al = al.resize((wm, round(al.height * wm / al.width)), Image.LANCZOS); im = Image.new('RGBA', al.size, (255, 255, 255, 0)); im.putalpha(al); im.save(u, quality=60, method=6, alpha_quality=80)
    if not os.path.exists(S + f'l/{k}-s.webp') or novo(R + f'ponuda/l_{k}.png', S + f'l/{k}-s.webp'): web(R + f'ponuda/l_{k}.png', S + f'l/{k}-s.webp', 960, 78)
os.makedirs(S + 'p', exist_ok=True)                                        # ponuda: svaka kuća na svom mjestu (blender/mjesta.sh); Panorama 100 je isječak snimka sa livade
for k in 'zora rosa jutro prisoje podne hlad zavjetrina predah sumrak mjesecina ponoc'.split():
    p = R + f'mjesta/p_{k}.png'
    if os.path.exists(p): web(p, S + f'p/{k}.webp', 1800, 82); web(p, S + f'p/{k}-s.webp', 960, 80)
for n in ('dnevna', 'vatra', 'trpeza', 'terasa'): web(R + f'ponuda/e_{n}.png', S + f'e/{n}.webp', 1600, 82)
for n in ('o_suton', 'o_suton_a'):
    web(R + f'ponuda/{n}.png', S + f'e/{n}.webp', 1600, 86)
    if os.path.exists(R + f'ponuda/{n}.png'): a = np.asarray(Image.open(R + f'ponuda/{n}.png').convert('RGB')).astype(float); M['boje'][n] = '#%02x%02x%02x' % tuple(int(round(x)) for x in np.median(np.concatenate([a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)]), 0))
# bijela osnova za pravac A: papir se posvijetli do boje stranice, da slika nema ivicu
p, u = R + 'ponuda/o_suton_a.png', S + 'e/o_suton_a.webp'
if os.path.exists(p):
    a = np.asarray(Image.open(p).convert('RGB')).astype(float); b = np.median(np.concatenate([a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)]), 0); a[np.abs(a - b).max(2) < 5] = b; Image.fromarray(np.clip(a * (np.array([0xec, 0xee, 0xed]) / b), 0, 255).round().astype('uint8')).save(u, quality=88, method=6); M['boje']['o_suton_a'] = '#eceeed'
f = sorted(glob.glob(R + 'sklapanje/c_studio_[0-9]*.png'))
for i, x in enumerate(f):
    os.makedirs(S + 'c/v', exist_ok=True); os.makedirs(S + 'c/m', exist_ok=True); web(x, S + f'c/v/{os.path.basename(x)[-7:-4]}.webp', 1600, 78, True)
    if i % 2 or i == 0: web(x, S + f'c/m/{os.path.basename(x)[-7:-4]}.webp', 960, 76, True)
for v, d in (('c_livada', 'sklapanje'), ('c_livada_m', 'sklapanje-p')):
    f = sorted(glob.glob(R + f'sklapanje/{v}_[0-9][0-9][0-9].png'))
    if len(f) == 72 and novo(f[-1], S + f'c/{d}.mp4'):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', R + f'sklapanje/{v}_%03d.png', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', S + f'c/{d}.mp4'], check=True); Image.open(f[0]).convert('RGB').save(S + f'c/{d}.webp', quality=80)
M['uvod'] = os.path.exists(S + 'c/sklapanje.mp4'); M['uvod-p'] = os.path.exists(S + 'c/sklapanje-p.mp4'); M['niz'] = len(glob.glob(S + 'c/v/*.webp'))
json.dump(M, open(S + 'mjere.json', 'w'), indent=1); open(S + 'mjere.js', 'w').write('window.MJERE=' + json.dumps(M))
print(M['boje'], M['mini'])
