# blender -b -P render_suton.py -- <kadar> <sirina> <uzoraka> [bez-terena]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from suton import *

arg = sys.argv[sys.argv.index('--') + 1:]
kadar, sirina, uz = arg[0], int(arg[1]), int(arg[2])
brzo = 'brzo' in arg
ocisti()
M = materijali()
kuca(M)
if 'prazno' not in arg: namjestaj(M)

K = {
    # ime: (pozicija, cilj, mm, omjer, nebo_rot, nebo_jacina, ekspozicija, unutrašnje svjetlo)
    'zabat': ((-21.5, -12.5, 1.75), (-2.6, -0.6, 2.35), 32, 16 / 9, 0, 1.0, 0.3, 1.0),
    'jug': ((-9.0, -19.0, 1.7), (-1.6, 0, 2.2), 30, 16 / 9, 0, 1.0, 0.3, 1.0),
    'dnevna': ((-6.9, -3.1, POD + 1.35), (-1.2, 0.4, POD + 1.25), 21, 16 / 9, 0, 1.0, 1.6, 1.0),
    'vatra': ((-6.6, 2.2, POD + 1.35), (-0.9, -1.8, POD + 1.05), 26, 16 / 9, 0, 1.0, 1.6, 1.0),
    'lodja': ((-13.6, -4.4, 1.75), (-7.6, 1.7, 1.75), 30, 16 / 9, 0, 1.0, 0.3, 1.0),
    'sjever': ((14.5, 15.5, 2.0), (0.2, 0, 2.2), 32, 16 / 9, 0, 1.0, 0.3, 1.0),
    'odozgo': ((-24, -22, 15), (-1, 0, 1.5), 32, 16 / 9, 0, 1.0, 0.3, 1.0),
}
poz, cilj, mm, om, rot, jac, eks, un = K[kadar]
for a in arg:
    if a.startswith('rot='): rot = float(a[4:])
    if a.startswith('eks='): eks = float(a[4:])
    if a.startswith('un='): un = float(a[3:])
    if a.startswith('nebo='): jac = float(a[5:])
if 'bez-terena' not in arg:
    teren(M, 0.5 if brzo else 1.0, drvece='bez-drveca' not in arg, kam=poz[:2] if kadar not in ('dnevna', 'vatra', 'odozgo') else (-19, -14), krug=22 if 'krug' in arg or kadar == 'sjever' else None)
hdr = next((a[4:] for a in arg if a.startswith('hdr=')), 'rolling_hills_8k.exr')
nebo(hdr, rot, jac)
for l in bpy.data.lights:
    l.energy *= un
podesi(sirina, int(sirina / om), uz, eks, prag=0.05 if brzo else 0.012)
cam = kamera(kadar, poz, cilj, mm)
if 'snimi' in arg:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, 'izvor', 'suton.blend'), compress=True)
nast = next((a[4:] for a in arg if a.startswith('ime=')), kadar)
renderuj(cam, nast + '.png')
