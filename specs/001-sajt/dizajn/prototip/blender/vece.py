# blender -b -P vece.py : od dnevnog HDR-a istog predjela pravi veče (isti obrisi brda, sunce zašlo). Puna rezolucija, po trakama.
import bpy, os, numpy as np
H = os.path.join(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../..')), 'izvor', 'polyhaven', 'hdri')
im = bpy.data.images.load(os.path.join(H, 'rolling_hills_8k.exr')); W, V = im.size; prostor = im.colorspace_settings.name
a = np.empty(W * V * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(V, W, 4); bpy.data.images.remove(im)
T = np.array([0.2126, 0.7152, 0.0722], np.float32); red = lambda e: int((e + 90) / 180 * V); el = (np.arange(V, dtype=np.float32) + 0.5) / V * 180 - 90
sx = int(np.argmax((a[red(2):red(16), :, :3] @ T).max(0)))
# greben ispod sunca preslikan sa obje strane (bez zraka)
hw = int(9 / 360 * W); lo, hi = red(-12), red(16); k = np.arange(-hw, hw + 1)
lijevo = a[lo:hi, (sx - hw - (k + hw)) % W, :3].copy(); desno = a[lo:hi, (sx + hw + (hw - k)) % W, :3].copy()
w = np.clip((k + hw * 0.35) / (hw * 0.7), 0, 1)[None, :, None]; w = w * w * (3 - 2 * w)
a[lo:hi, (sx + k) % W, :3] = lijevo * (1 - w) + desno * w
az = (np.arange(W) - sx) / W * 2 * np.pi; AZ = np.abs((az + np.pi) % (2 * np.pi) - np.pi) * 57.2958
# maska neba: samo pojas 0-14 stepeni je neizvjestan; od vrha ka dolje, čim počne brdo nema više neba
b0, b1 = red(-1), red(14); P = a[b0:b1, :, :3]; L = P @ T; e = el[b0:b1, None]
prag = np.interp(e, [-1, 2, 10, 90], [0.6, 0.42, 0.30, 0.12]); m = np.clip((L - prag * 0.8) / (prag * 0.4), 0, 1)
topla = np.clip((P[..., 0] / np.maximum(P[..., 2], 1e-4) - 1.02) / 0.12, 0, 1); m = m * (1 - topla * (AZ[None] > 55))
m = np.minimum.accumulate(m[::-1], 0)[::-1]
m[1:-1] = (m[:-2] + 2 * m[1:-1] + m[2:]) / 4; m = (np.roll(m, 1, 1) + 2 * m + np.roll(m, -1, 1)) / 4
def rampa(q):
    x = np.linspace(-90, 90, 1801); r = np.interp(x, [0, 3, 8, 16, 32, 60, 90], q); g = np.exp(-np.linspace(-3, 3, 81) ** 2 / 2); g /= g.sum()
    return np.interp(el, x, np.convolve(np.pad(r, 40, 'edge'), g, 'valid')).astype(np.float32)
RGB = [rampa([0.62, 0.52, 0.34, 0.185, 0.085, 0.045, 0.035]), rampa([0.36, 0.33, 0.27, 0.195, 0.115, 0.07, 0.056]), rampa([0.26, 0.29, 0.33, 0.315, 0.225, 0.15, 0.125])]
ka = (0.5 + 0.5 * np.cos(az)).astype(np.float32) ** 2
for r in range(0, V, 128):
    s = slice(r, r + 128); e = el[s, None]; c = np.minimum(a[s, :, :3], 1.2); l = np.minimum(a[s, :, :3] @ T, 1.2)
    ds = np.hypot(AZ[None], e - 6); f = np.minimum(1, np.interp(ds, [0, 9, 16, 24], [0.05, 0.07, 0.25, 1.2]) / np.maximum(l, 1e-4)); l = l * f
    q = 0.4 / np.sqrt(np.maximum(l, 1e-4)); f = (f * q)[..., None]; l = (l * q)[..., None]
    tlo = (c * f * 0.45 + l * 0.55) * np.array([0.085, 0.105, 0.165], np.float32)
    n = np.where(np.arange(r, r + 128)[:, None] >= b1, 1.0, 0.0) * np.ones((1, W)); i0, i1 = max(r, b0), min(r + 128, b1)
    if i1 > i0: n[i0 - r:i1 - r] = m[i0 - b0:i1 - b0]
    sj = ka[None] * np.exp(-np.clip(e, 0, 90) / 16)
    sky = np.stack([RGB[0][s, None] * (0.62 + 1.25 * sj), RGB[1][s, None] * (0.70 + 0.62 * sj), RGB[2][s, None] * (0.92 + 0.10 * sj)], -1)
    a[s, :, :3] = tlo * (1 - n[..., None]) + sky * n[..., None]
o = bpy.data.images.new('vece', W, V, float_buffer=True, alpha=False); o.colorspace_settings.name = prostor; o.pixels.foreach_set(a.ravel())
s = bpy.context.scene; st = s.render.image_settings; st.file_format = 'OPEN_EXR'; st.color_depth = '16'; st.exr_codec = 'DWAA'
o.save_render(os.path.join(H, 'rolling_hills_vece.exr'), scene=s)
q = np.clip(a[::4, ::4, :3] * 2.2, 0, 1) ** (1 / 2.2); v = bpy.data.images.new('pv', q.shape[1], q.shape[0]); z = np.ones((*q.shape[:2], 4), np.float32); z[:, :, :3] = q; v.pixels.foreach_set(z.ravel())
v.filepath_raw = os.path.join(os.path.dirname(H), 'pregled', 'vece.png'); v.file_format = 'PNG'; v.save(); print('GOTOVO', W, V, sx)
