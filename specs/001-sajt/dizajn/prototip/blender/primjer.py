# blender -b -P primjer.py -- <azimut,azimut> [w=1800] [h=1200] [uz=16]
# Primjer fotografije placa: isti predio kao na sajtu, gledan u visini ociju, bez kuce. Vidno polje 65 stepeni kao na telefonu.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
for a in arg[0].split(','):
    ocisti(); nebo('rolling_hills_8k.exr', 68, 1.0); podesi(W, H, int(par.get('uz', 16)), 0, prag=0.1); r = math.radians(float(a))
    cam = kamera('p', (0, 0, 1.6), (10 * math.cos(r), 10 * math.sin(r), 1.6 + float(par.get('dz', 0))), 28.25); cam.data.sensor_fit = 'HORIZONTAL'; renderuj(cam, f'i_plac_{a}.png')
