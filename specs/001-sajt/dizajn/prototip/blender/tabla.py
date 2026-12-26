# python tabla.py izlaz.jpg kolona sirina slika... : slaže slike u jednu tablu za pregled
import sys; from PIL import Image
o, k, w, f = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]; I = [Image.open(x).convert('RGB') for x in f]; I = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in I]; h = max(i.height for i in I)
t = Image.new('RGB', (k * w, -(-len(I) // k) * h)); [t.paste(i, (n % k * w, n // k * h)) for n, i in enumerate(I)]; t.save(o, quality=88)
