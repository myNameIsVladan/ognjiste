# python provjeri_medije.py : otvara svaki webp i uklanja nedovršene (ostaju kad se pakovanje prekine)
import glob, os
from PIL import Image
n = 0
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../proba/mediji/*.webp')):
    try: Image.open(f).load(); n += 1
    except Exception: print('NEDOVRSENA', os.path.basename(f)); os.remove(f)
print('ispravnih', n)
