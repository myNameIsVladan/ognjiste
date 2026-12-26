# blender -b -P osnova.py -- <kuca,kuca> [w=1600] [h=1000] [uz=64] [rez=1.45] [suf=]
# Osnova kao pravi presjek: model se siječe na visini rez iznad poda i snima odozgo, uvijek u istoj razmjeri.
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio import *
import bmesh


def presijeci(z):
    crno = cist('presjek', (.02, .021, .02), .9)
    for o in list(bpy.data.objects):
        if o.name not in bpy.context.scene.objects or o.type == 'LIGHT': continue
        n = o.name.split('.')[0]; P = [o.matrix_world @ Vector(b) for b in o.bound_box] if o.type in ('MESH', 'CURVE') else []
        if not P: continue
        if min(p.z for p in P) >= z or n in ('kabl', 'kapa', 'Sphere', 'plafon_plafon', 'krov_lim'): bpy.data.objects.remove(o); continue
        if o.type != 'MESH' or max(p.z for p in P) <= z: continue
        if o.data.users > 1: o.data = o.data.copy()
        me = o.data; inv = o.matrix_world.inverted(); c = inv @ Vector((0, 0, z)); nn = (inv.to_3x3() @ Vector((0, 0, 1))).normalized(); bm = bmesh.new(); bm.from_mesh(me)
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=nn, clear_outer=True)
        iv = [e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if iv and n not in ('zavjesa',):
            f = bmesh.ops.edgeloop_fill(bm, edges=iv)['faces']
            if any(k in n for k in ('zidovi', 'fasada', 'konstr', 'obloga', 'pregrade', 'lodja', 'umetak')):
                me.materials.append(crno); i = len(me.materials) - 1
                for q in f: q.material_index = i
        bm.to_mesh(me); bm.free()


if __name__ == '__main__':
    for ime in arg[0].split(','):
        M, zone = napravi(ime); bpy.context.view_layer.update(); presijeci(POD + float(par.get('rez', 1.45))); podloga(PAPIR[par.get('papir', ime)]); tam = ime in ('sumrak', 'mjesecina', 'ponoc')
        for l in list(bpy.data.lights):
            if tam: l.energy *= .5
            else: l.energy = 0
        nebo2('autumn_hill_view_4k.exr', 40, 0.62 if not tam else 0.30); sunce(50, 250, 3.1 if not tam else 1.0, (1, .95, .88) if not tam else (.80, .88, 1))
        podesi(W, H, int(par.get('uz', 64)), 0, prag=0.04); male_teksture(); s = bpy.context.scene; s.cycles.use_auto_tile = True; s.cycles.tile_size = 512
        x, y = (min(q[0] for q in zone) + max(q[1] for q in zone)) / 2, (min(q[2] for q in zone) + max(q[3] for q in zone)) / 2 + 0.55
        cam = kamera('o', (x, y, 60), (x, y, 0), 50); cam.rotation_euler = (0, 0, 0); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 23.5; renderuj(cam, f'o_{ime}{suf}.png')
