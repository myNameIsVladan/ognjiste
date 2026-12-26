# python objava/napravi.py : pravi objava/paket/, gotov sajt za server (samo ono što demo koristi)
import os, re, shutil, gzip, sys
from PIL import Image
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = os.path.join(K, 'objava', 'paket')
ADRESA = os.environ.get('SAJT_ADRESA', 'https://ognjiste.vladandjurovic.com')
STRANE = ['pocetna', 'kuca', 'panorama-100', 'plac', 'put', 'upit']          # dijelovi.html i pravci ostaju interni
if os.path.isdir(C): shutil.rmtree(C)
os.makedirs(C)
def kopiraj(a, b): os.makedirs(os.path.dirname(os.path.join(C, b)), exist_ok=True); shutil.copyfile(os.path.join(K, a), os.path.join(C, b))
for f in os.listdir(os.path.join(K, 'ekrani')):
    if f.endswith(('.css', '.js')): kopiraj(f'ekrani/{f}', f)
for f in os.listdir(C):
    if f.endswith('.js'):
        p = os.path.join(C, f); x = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8', newline='\n').write(x.replace('pocetna.html', './'))
kopiraj('tokeni.css', 'tokeni.css'); kopiraj('proba/motor.js', 'proba/motor.js')
bez = shutil.ignore_patterns('*.json.bak', '__pycache__', '*.py')
shutil.copytree(os.path.join(K, 'ekrani/slike'), os.path.join(C, 'slike'), ignore=bez)
shutil.copytree(os.path.join(K, 'proba/mediji'), os.path.join(C, 'proba/mediji'), ignore=bez)
shutil.copytree(os.path.join(K, 'pravci/pismo'), os.path.join(C, 'pravci/pismo'), ignore=bez)
for d in 'celps': shutil.copytree(os.path.join(K, 'pravci/slike', d), os.path.join(C, 'pravci/slike', d), ignore=bez)
kopiraj('pravci/slike/mjere.js', 'pravci/slike/mjere.js')

s = Image.open(os.path.join(K, 'pravci/slike/l/suton.webp')).convert('RGB'); w, h = s.size; v = min(h, round(w * 630 / 1200)); y = (h - v) // 2
s.crop((0, y, w, y + v)).resize((1200, 630), Image.LANCZOS).save(os.path.join(C, 'dijeljenje.jpg'), quality=86, optimize=True)
for n in STRANE:
    t = open(os.path.join(K, 'ekrani', n + '.html'), encoding='utf-8').read().replace('pocetna.html', './')
    nas = re.search(r'<title>(.*?)</title>', t).group(1); op = re.search(r'name="description" content="(.*?)"', t)
    op = op.group(1) if op else 'Dvanaest montažnih kuća od 32 do 160 m², sa cijenama i kućom koju možeš da okreneš.'
    og = f'<meta property="og:type" content="website"><meta property="og:title" content="{nas}"><meta property="og:description" content="{op}"><meta property="og:image" content="{ADRESA}/dijeljenje.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
    assert t.count('</head>') == 1 and 'noindex' in t, n
    open(os.path.join(C, 'index.html' if n == 'pocetna' else n + '.html'), 'w', encoding='utf-8', newline='\n').write(t.replace('</head>', og + '</head>'))
open(os.path.join(C, '404.html'), 'w', encoding='utf-8', newline='\n').write('<!doctype html><html lang="sr-Latn-ME"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nema te stranice | Ognjište</title><link rel="stylesheet" href="/tokeni.css"><link rel="stylesheet" href="/dijelovi.css"></head><body><main style="padding:clamp(48px,10vw,140px) var(--rub)"><h1>Ove stranice nema</h1><p style="margin:20px 0 28px">Možda je link pogrešno prepisan.</p><a class="dugme" href="/">Pogledaj kuće</a></main></body></html>\n')
open(os.path.join(C, 'robots.txt'), 'w', newline='\n').write('User-agent: *\nDisallow: /\n')

n = b = 0
for r, _, fs in os.walk(C):
    for f in fs:
        p = os.path.join(r, f); b += os.path.getsize(p); n += 1
        if f.endswith(('.html', '.css', '.js', '.json', '.u16')):
            with open(p, 'rb') as i, open(p + '.gz', 'wb') as o: o.write(gzip.compress(i.read(), 9, mtime=0))
print(f'{n} fajlova, {b / 1e6:.1f} MB')
