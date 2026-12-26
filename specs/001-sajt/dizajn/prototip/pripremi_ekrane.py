# python pripremi_ekrane.py : od rendera pravi web slike za ekrani/ (boje sa maskama, zid, sklapanje, uzorci, isjecak)
import os, json, numpy as np
from PIL import Image, ImageFilter, ImageChops
K = os.path.dirname(os.path.abspath(__file__)); R = K + '/renderi/'; S = K + '/ekrani/slike/'; P = K + '/pravci/slike/'
for d in ('zid', 'skl', 'u', 'v'): os.makedirs(S + d, exist_ok=True)
ima = os.path.exists
PAPIR = np.array([0xec, 0xee, 0xed], float)


def na_papir(p, u, w):
    """Sivi papir iz rendera prelazi u boju stranice, a sjenke ostaju."""
    a = np.asarray(Image.open(p).convert('RGB')).astype(np.float32); h, W = a.shape[:2]; n = 30
    ugl = [np.median(a[y:y + n, x:x + n].reshape(-1, 3), 0) for y in (0, h - n) for x in (0, W - n)]
    ty, tx = np.linspace(0, 1, h, dtype=np.float32)[:, None, None], np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    b = (ugl[0] * (1 - tx) + ugl[1] * tx) * (1 - ty) + (ugl[2] * (1 - tx) + ugl[3] * tx) * ty
    o = a * (PAPIR / b); raz = np.abs(o - PAPIR).max(2, keepdims=True); t = np.clip((raz - 3) / 6, 0, 1); o = PAPIR + (o - PAPIR) * t
    m = Image.fromarray(np.clip(o, 0, 255).round().astype('uint8')); m.resize((w, round(h * w / W)), Image.LANCZOS).save(u, quality=84, method=6)


for i in range(24):
    p = R + f'zid/z_zid_{i:03d}.png'
    if ima(p): na_papir(p, S + f'zid/{i:02d}.webp', 1400)
if ima(R + 'zid.json'): open(S + 'zid.js', 'w').write('window.ZID=' + json.dumps(json.load(open(R + 'zid.json'))))
for i in range(25):
    p = R + f'sklapanje/c_livada_{min(71, i * 3):03d}.png'
    if ima(p): Image.open(p).convert('RGB').resize((1600, 900), Image.LANCZOS).save(S + f'skl/{i:02d}.webp', quality=76, method=6)

# boje: razlika od početne slike važi samo pod maskom svog materijala, pa se slobodno kombinuju
if ima(R + 'i_maska.png'):
    osn = Image.open(R + 'ponuda/l_suton.png').convert('RGB'); m = Image.open(R + 'i_maska.png').convert('RGB'); assert m.size == osn.size, (m.size, osn.size)
    MA = dict(zip(('fasada', 'krov', 'stolarija'), m.split()))
    for k, v in (('fasada', ('siva', 'ugalj', 'krec')), ('krov', ('siva', 'rdja')), ('stolarija', ('bijela', 'hrast'))):
        ost = ImageChops.lighter(*[MA[x] for x in MA if x != k])
        a = MA[k].filter(ImageFilter.MaxFilter(3)); a = ImageChops.subtract(a, ost).filter(ImageFilter.GaussianBlur(.6)); a = ImageChops.lighter(a, MA[k])
        for x in v:
            p = R + f'ponuda/i_{k}_{x}.png'
            if not ima(p): print('nema', p); continue
            im = Image.open(p).convert('RGB'); o = im.copy(); o.putalpha(a); o.save(S + f'{k}_{x}.webp', quality=82, method=6, alpha_quality=90, exact=False)
    # uzorci: isječak iste daske, lima ili okvira
    IS = dict(fasada=(1310, 660, 1375, 712), krov=(1000, 440, 1110, 528), stolarija=(1052, 640, 1074, 658))
    for k, b in IS.items():
        for x in {'fasada': ('topla', 'siva', 'ugalj', 'krec'), 'krov': ('crni', 'siva', 'rdja'), 'stolarija': ('crna', 'bijela', 'hrast')}[k]:
            p = R + f'ponuda/i_{k}_{x}.png'; im = osn if x in ('topla', 'crni', 'crna') else Image.open(p).convert('RGB') if ima(p) else None
            if im: im.crop(b).resize((260, 208), Image.LANCZOS).save(S + f'u/{k}_{x}.webp', quality=86)
for x, p in (('hrast', 'ponuda/e_trpeza.png'), ('orah', 'ponuda/i_pod_orah.png'), ('siv', 'ponuda/i_pod_siv.png')):
    if ima(R + p): im = Image.open(R + p).convert('RGB'); im.save(S + f'pod_{x}.webp', quality=82, method=6); im.crop((1160, 905, 1268, 991)).resize((260, 208), Image.LANCZOS).save(S + f'u/pod_{x}.webp', quality=86)
def isjecak():
    """Kuća za fotografiju placa: sjenka se gubi prije ivice, a vlati trave prelaze preko donje ivice terase, pa se kroz njih vidi trava sa kupčeve slike."""
    import random; from PIL import ImageDraw
    im = Image.open(R + 'i_isjecak.png').convert('RGBA'); a = np.asarray(im.getchannel('A')).astype(np.float32); H, W = a.shape; rgb = np.asarray(im.convert('RGB')).astype(np.float32)
    cvrsto = (a > 236); red = np.where(cvrsto.any(0), H - 1 - cvrsto[::-1].argmax(0), -1); kol = np.where(red > 0)[0]; x0, x1 = kol.min(), kol.max()
    a[:, :x0] *= np.clip((np.arange(x0) - 6) / max(1, x0 - 40), 0, 1)[None, :] ** 1.3
    # vlati: guste i niske uz ivicu, poneka viša
    k = 4; r = random.Random(7); tr = Image.new('L', (W * k, H * k), 0); d = ImageDraw.Draw(tr)
    d.line([(int(x) * k, int(red[x]) * k) for x in range(x0, x1, 3) if red[x] > 0], fill=255, width=4 * k)
    for _ in range(5200):
        x = r.uniform(x0 - 4, x1 + 4); xi = int(min(max(x, x0), x1)); y = red[xi]
        if y < 0: continue
        v = abs(r.gauss(0, 1)) * 6.5 + 3 + (r.random() < .06) * r.uniform(4, 13); n = r.gauss(.6, 2.2); s_ = r.uniform(.5, 1.3)
        d.polygon([((x - s_ / 2) * k, (y + 5) * k), ((x + n * .4) * k, (y - v * .55) * k), ((x + n) * k, (y - v) * k), ((x + n * .4 + s_ * .7) * k, (y - v * .55) * k), ((x + s_ / 2) * k, (y + 5) * k)], fill=255)
    t = np.asarray(tr.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255; a *= 1 - t * .96
    # meka sjenka na tlu odmah ispod ivice
    dno = Image.new('L', (W, H), 0); ImageDraw.Draw(dno).line([(int(x), int(red[x]) + 3) for x in range(x0, x1, 4) if red[x] > 0], fill=120, width=12); s2 = np.asarray(dno.filter(ImageFilter.GaussianBlur(8))).astype(np.float32) * .8
    sj = np.clip(s2 - a, 0, 255); uk = a + sj; rgb = rgb * (a / np.maximum(uk, 1))[..., None] + np.array([20, 16, 10], np.float32) * (sj / np.maximum(uk, 1))[..., None]
    return Image.fromarray(np.dstack([rgb, uk]).clip(0, 255).astype('uint8'), 'RGBA')


if ima(R + 'i_isjecak.png'):
    ISJ = isjecak(); ISJ.save(S + 'isjecak.webp', quality=88, method=6, alpha_quality=95)
    if ima(R + 'ponuda/i_plac_180.png'):
        # primjer je okrenut da sunce dolazi sa iste strane kao na kući; horizont je tačno na polovini
        f = Image.open(R + 'ponuda/i_plac_180.png').convert('RGB').transpose(Image.FLIP_LEFT_RIGHT); f.save(S + 'plac.webp', quality=82, method=6)
        w = round(f.width * .74); k = ISJ.resize((w, round(w / 1.6)), Image.LANCZOS); o = f.convert('RGBA'); o.alpha_composite(k, (round(f.width * .57 - w / 2), round(f.height * .5 - k.height * .6329))); o.convert('RGB').save(S + 'plac_sa.webp', quality=82, method=6); o.convert('RGB').save(R + '_plac_sa.jpg', quality=90)
for p, u in (('ponuda/i_prazno.png', 'livada'), ('ponuda/i_temelj.png', 'temelj')):
    if ima(R + p): Image.open(R + p).convert('RGB').save(S + u + '.webp', quality=80, method=6)

# veće minijature za poređenje veličine
for f in os.listdir(P + 'z'):
    k = f[:-5]; al = Image.open(R + f'z_{k}.png').getchannel('A'); al = al.resize((1600, 1000), Image.BICUBIC).filter(ImageFilter.MinFilter(3)); im = Image.open(R + f'ponuda/s_{k}.png').convert('RGB').resize(al.size, Image.LANCZOS); im.putalpha(al)
    im.crop(al.point(lambda v: 255 if v > 24 else 0).getbbox()).save(S + f'v/{k}.webp', quality=86, method=6)
print('gotovo', len(os.listdir(S)))
