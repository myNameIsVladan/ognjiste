import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from alat import *; from memorija import moja,slobodno
import threading,time
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.mesh.primitive_cube_add(); m=[0]
def p():
    while 1: m[0]=max(m[0],moja()[0]); time.sleep(.1)
threading.Thread(target=p,daemon=True).start()
podesi(300,200,8,0,prag=.1); s=bpy.context.scene; s.camera=kamera('a',(5,5,3),(0,0,0),35); s.render.filepath='//_x.png'; s.render.image_settings.file_format='PNG'; s.render.filepath=os.path.join(OUT,'_x.png'); a=moja()[0]; bpy.ops.render.render(write_still=True); print('MJERA prije',a,'vrh',m[0],flush=True)
