# python mreza.py izlaz.jpg kolona sirina ime1 ime2 ... : pregledna tabla rendera
import sys, os
from PIL import Image, ImageDraw
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../renderi')
izl, k, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); n = sys.argv[4:]
ims = [Image.open(os.path.join(O, x + '.png')).convert('RGB') for x in n]
h = int(ims[0].height * w / ims[0].width); s = Image.new('RGB', (k * w, h * ((len(n) + k - 1) // k)))
for i, (im, x) in enumerate(zip(ims, n)):
    im = im.resize((w, h)); ImageDraw.Draw(im).text((8, 8), x, fill='white'); s.paste(im, (i % k * w, i // k * h))
s.save(os.path.join(O, izl), quality=88)
