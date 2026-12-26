import sys, os, OpenImageIO as oiio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alat import PH
d = os.path.join(PH, 'hdri')
for f in sorted(os.listdir(d)):
    i = oiio.ImageInput.open(os.path.join(d, f))
    if i: s = i.spec(); print('HDR', f, s.width, s.height, s.format, s.nchannels, s.tile_width, os.path.getsize(os.path.join(d, f)) >> 20)
