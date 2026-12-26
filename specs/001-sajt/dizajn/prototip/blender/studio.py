# blender -b -P studio.py -- <kuca,kuca> [w=1600] [h=1000] [uz=64] [az=212] [vis=22] [mm=85] [boja=r,g,b] [prov=1]
# Kuća na jednobojnoj podlozi, uvijek ista kamera i ista razmjera (pravac B i sličice u ponudi).
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kuce import *
from memorija import straza, javi
straza()
arg = sys.argv[sys.argv.index('--') + 1:]; par = dict(a.split('=', 1) for a in arg if '=' in a)
W, H = int(par.get('w', 1600)), int(par.get('h', 1000)); suf = par.get('suf', '')
PJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'papir.json'); import json; PAPIR = json.load(open(PJ)) if os.path.exists(PJ) else {}      # pravi ga boje.py

def nebo2(hdr, rot, jac, vrh=2.0, sat=0.35):
    bg = nebo(hdr, rot, jac); nt = bpy.context.scene.world.node_tree; N, L = nt.nodes, nt.links; e = next(n for n in N if n.type == 'TEX_ENVIRONMENT')
    h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; c = N.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'DARKEN'; c.inputs[0].default_value = 1; c.inputs[7].default_value = (vrh, vrh, vrh, 1)
    L.new(e.outputs[0], h.inputs['Color']); L.new(h.outputs[0], c.inputs[6]); L.new(c.outputs[2], bg.inputs[0]); return bg

def sunce(el, az, jac, boja=(1, .95, .88), ugao=0.8):
    l = bpy.data.lights.new('sunce', 'SUN'); l.energy = jac; l.color = boja; l.angle = math.radians(ugao); o = bpy.data.objects.new('sunce', l); bpy.context.scene.collection.objects.link(o)
    e, a = math.radians(el), math.radians(az); o.rotation_euler = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))).to_track_quat('Z', 'Y').to_euler(); return o

def podloga(boja):
    m = cist('papir', boja, 1.0); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.0; me = bpy.data.meshes.new('papir'); R = 400; me.from_pydata([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('papir', me); bpy.context.scene.collection.objects.link(o); return o

def u_sredinu(cam, W, H, cilj=(0.5, 0.5)):
    """Pomjera kameru u njenoj ravni tako da kuća (sa terasom) bude tačno u sredini kadra; razmjera ostaje ista."""
    from bpy_extras.object_utils import world_to_camera_view as wv
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = W, H; s.camera = cam; bpy.context.view_layer.update()
    P = [wv(s, cam, o.matrix_world @ Vector(b)) for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.name not in ('papir', 'teren') and o.name in s.objects for b in o.bound_box]
    x, y = (min(p.x for p in P) + max(p.x for p in P)) / 2, (min(p.y for p in P) + max(p.y for p in P)) / 2; R = sum(p.z for p in P) / len(P); w = R * cam.data.sensor_width / cam.data.lens
    m = cam.matrix_world.to_3x3(); cam.location += m @ Vector(((x - cilj[0]) * w, (y - cilj[1]) * w * H / W, 0)); bpy.context.view_layer.update()

def kam_studio(az=212, vis=22, mm=85, R=62, cilj=(-0.6, -1.0, 2.2)):
    a, v = math.radians(az), math.radians(vis); c = Vector(cilj); return kamera('st', c + R * Vector((math.cos(v) * math.cos(a), math.cos(v) * math.sin(a), math.sin(v))), c, mm)

if __name__ == '__main__':
    for ime in arg[0].split(','):
        t = time.time(); M, zone = napravi(ime); b = tuple(map(float, par['boja'].split(','))) if 'boja' in par else PAPIR[ime]; podloga(b); tam = ime in ('sumrak', 'mjesecina', 'ponoc')
        nebo2('autumn_hill_view_4k.exr', 40, 0.62 if not tam else 0.30); sunce(38, 250, 3.4 if not tam else 1.0, (1, .95, .88) if not tam else (.80, .88, 1))
        for l in bpy.data.lights:
            if l.type != 'SUN': l.energy *= (1.6 if not tam else 1.3)
        podesi(W, H, int(par.get('uz', 64)), 0, prag=0.04); male_teksture(); s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
        cam = kam_studio(float(par.get('az', 212)), float(par.get('vis', 22)), float(par.get('mm', 85))); u_sredinu(cam, W, H, (.5, .5))
        javi(f'{ime} sklopljena {time.time() - t:.0f}s'); renderuj(cam, f's_{ime}{suf}.png')
