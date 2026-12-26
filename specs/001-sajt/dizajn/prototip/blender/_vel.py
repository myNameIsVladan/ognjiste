import numpy as np, io, zlib
from PIL import Image
try: import brotli; br=lambda b: len(brotli.compress(b,quality=11))
except ImportError: br=lambda b: len(zlib.compress(b,9))
a=np.load('../renderi/dubina/r_000.npy').astype(np.float32); print(a.shape,a.max(),1/a.max())
def med(a,C,R):
    H,W=a.shape; k=W//C; ys=(np.arange(R)*k+k//2); xs=(np.arange(C)*k+k//2)
    st=np.stack([a[np.clip(ys+i,0,H-1)][:,np.clip(xs+j,0,W-1)] for i in(-1,0,1) for j in(-1,0,1)]); return np.median(st,0)
for C,R in((640,360),(426,240),(320,180)):
    q=med(a,C,R)*3
    for bit in (12,11,10):
        v=np.clip(np.round(q*(2**bit-1)),0,2**bit-1).astype(np.uint16)
        d=np.diff(v.astype(np.int32),axis=1,prepend=0); d[1:,0]=v[1:,0].astype(int)-v[:-1,0]; d=(d&0xffff).astype('<u2'); hl=np.ascontiguousarray(d).view(np.uint8).reshape(-1,2)
        im=np.zeros((R,C,3),np.uint8); im[...,1]=v>>4 if bit==12 else v>>(bit-8); im[...,0]=v&(15 if bit==12 else (1<<(bit-8))-1); b=io.BytesIO(); Image.fromarray(im).save(b,'WEBP',lossless=True,quality=100,method=6)
        print(C,R,bit,'raw',br(v.tobytes())//1024,'delta',(br(hl[:,0].tobytes())+br(hl[:,1].tobytes()))//1024,'webp',len(b.getvalue())//1024,'KB')
