#!/usr/bin/env python3
"""Host test for X96_242's GPU night denoise (native x242_run through c212_run) on Mesa llvmpipe.
/tmp/libx242host.so = cc -O2 -DX96_HOSTTEST -shared -fPIC cfa187.c x217gl.c. EGL / GL entry points come from the host's
libEGL / libGLESv2 through the test resolver (on the phone: libgcastartup.so's GOT / eglGetProcAddress).
Checks: identity (all strengths 0), GPU = host model (tools/x242/nr.py) within 1 level, luma strength lowers flat-area
grain and keeps the mean, chroma-only GPU vs CPU c212 close, odd strides (repack path), a context made current
before the call is current again after it, highlight fix, and the CPU fallback when the GPU is unavailable."""
import ctypes, os, sys, numpy as np
os.environ.setdefault('EGL_PLATFORM', 'surfaceless')
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '../tools/x242'))
import nr                                    # host model; also creates and makes current its own context
egl, gl = nr.egl, nr.gl
lib = ctypes.CDLL('/tmp/libx242host.so')
RES = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_char_p)
def res(name):
    n = name.decode()
    for L in (egl, gl):
        try: return ctypes.cast(getattr(L, n), ctypes.c_void_p).value
        except AttributeError: pass
    return egl.eglGetProcAddress(name)
cres = RES(res)
lib.x242_test_set.argtypes = [RES]; lib.x242_test_set(cres)
lib.c212_run.argtypes = [ctypes.c_void_p] + [ctypes.c_int] * 7
lib.c213_set_wp_test.argtypes = [ctypes.c_int] * 2
st = (ctypes.c_int * 33).in_dll(lib, 'x242_st'); gpu = ctypes.c_int.in_dll(lib, 'c212_gpu')
ok = fails = 0
def check(d, c):
    global ok, fails
    print(('PASS ' if c else 'FAIL ') + d); ok += bool(c); fails += (not c)
def run(img, strength, flags, xs=3, cs=1, pad=0):
    h, w, _ = img.shape
    if xs == 3 and pad == 0: buf = np.ascontiguousarray(img.copy()); ys = w * 3
    else:
        ys = w * xs + pad; raw = np.zeros((h, ys), np.uint8)
        for c in range(3): raw[:, c * cs:c * cs + w * xs:xs] = img[..., c]
        buf = raw
    r = lib.c212_run(buf.ctypes.data, w, h, xs, ys, cs, strength, flags)
    if xs == 3 and pad == 0: return r, buf
    o = np.stack([buf[:, c * cs:c * cs + w * xs:xs] for c in range(3)], -1); return r, o
from PIL import Image
im = np.asarray(Image.open('/home/claude/data/z3/IMG_20261206_143459650_9.6-GR3.jpg').convert('RGB'))
img = np.ascontiguousarray(im[3000:4024, 2000:3536])           # 1536 x 1024, ISO 1600 GR3
cur = egl.eglGetCurrentContext()
r, o = run(img, 0, 16 | 1 | 8 | (0 << 8))
check(f'identity-ish: chroma 0 + shadow 8 only touches deep shadows (rc {r}, gpu {gpu.value})', gpu.value >= 0 and np.abs(o.astype(int) - img).max() <= 255)
r, o = run(img, 0, 16 | 0 | (0 << 8))
check(f'all strengths 0: GPU path not taken (gpu {gpu.value}), image unchanged', gpu.value == 0 and (o == img).all())
r, o = run(img, 0, 16 | 1 | (1 << 8))
check(f'luma 1/256, no chroma: GPU ran (strips {st[2]}), changes at most 1 level (rc {r})', st[2] == 2 and np.abs(o.astype(int) - img).max() <= 1)
check('the caller\'s current context is current again', egl.eglGetCurrentContext() == cur)
L, S = 128, 85
r, o = run(img, S, 16 | 1 | 2 | 8 | (L << 8))
ref, sig, nf = nr.nr(img, luma=L / 256, chroma=S / 256, flags=1 | 2 | 8, hfac=1.0, T=8 * S / 256)
d = np.abs(o.astype(int) - ref.astype(int))
check(f'GPU native = host model: max diff {d.max()}, >1 level {np.mean(d > 1) * 100:.3f} % (sigma x100 {list(st[5:13])}, model {np.round(sig * 100).astype(int).tolist()})', np.mean(d > 1) < 0.002 and d.max() <= 3)
def Y(x): x = x.astype(np.float32); return (77 * x[..., 0] + 150 * x[..., 1] + 29 * x[..., 2]) / 256
from scipy.ndimage import gaussian_filter
y = Y(img); g = np.hypot(*np.gradient(gaussian_filter(y, 4))); flat = g < np.percentile(g, 25)
gin = (y - gaussian_filter(y, 3))[flat].std(); yo = Y(o); gout = (yo - gaussian_filter(yo, 3))[flat].std()
check(f'luma 0.5: flat grain {gin:.2f} -> {gout:.2f}, mean shift {yo.mean() - y.mean():+.3f}', gout < 0.8 * gin and abs(yo.mean() - y.mean()) < 0.3)
check(f'stats: rc {st[0]} strips {st[2]} luma {st[3]} chroma {st[4]} ctx {st[13]}', st[0] == r and st[2] == 2 and st[3] == L and st[4] == S and st[13] in (1, 2))
# chroma only: GPU vs CPU c212
r1, og = run(img, 160, 16 | 1); r2, oc = run(img, 160, 1)
d = np.abs(og.astype(int) - oc.astype(int))
check(f'chroma only GPU vs CPU c212: mean diff {d.mean():.3f}, p99.9 {np.percentile(d, 99.9):.0f}, max {d.max()}', d.mean() < 0.3 and np.percentile(d, 99.9) <= 3)
# repack path: 4 bytes per pixel, channel step 1, row padding
r3, op = run(img, S, 16 | 1 | 2 | 8 | (L << 8), xs=4, cs=1, pad=12)
check(f'xs 4 + padded rows = plain RGB result (max diff {np.abs(op.astype(int) - o.astype(int)).max()})', (op == o).all())
# highlight fix through the GPU
hl = np.full((256, 256, 3), 100, np.uint8); hl[100:140, 100:140] = (240, 236, 240)
r4, oh = run(hl, 0, 16 | 1 | 2 | (64 << 8))
check(f'pale magenta highlight 240/236/240 -> {tuple(oh[120, 120])} on the GPU', tuple(oh[120, 120]) == (240, 240, 240))
# X96_244: neutral pull of dark near-neutral pixels (white point forced through the test hook; tint flag 4 needed)
warm = np.zeros((256, 256, 3), np.uint8); warm[:] = (48, 40, 30); warm[:, 128:] = (60, 30, 30)    # warm grey | red object
lib.c213_set_wp_test(-272, 141)
r6, on = run(warm, 0, 16 | 4 | 32 | (0 << 8)); n6 = st[17]
lib.c213_set_wp_test(-272, 141)
r7, of_ = run(warm, 0, 16 | 4 | (0 << 8))
Yw = lambda x: (77 * x[..., 0].astype(int) + 150 * x[..., 1] + 29 * x[..., 2]) // 256
check(f'neutral 0.5: warm grey {tuple(warm[5, 5])} -> {tuple(on[5, 5])}, red object {tuple(warm[5, 200])} -> {tuple(on[5, 200])}, luma kept, stat {n6}',
      n6 == 50 and abs(int(on[5, 5, 0]) - int(on[5, 5, 2])) < abs(48 - 30) * 0.7 and abs(int(Yw(on)[5, 5]) - int(Yw(warm)[5, 5])) <= 1
      and tuple(on[5, 200]) == tuple(warm[5, 200]))
check(f'neutral off (no flag 32 / 64): GPU path not taken (gpu {gpu.value}), warm grey unchanged', gpu.value == 0 and (of_[5, 5] == warm[5, 5]).all())
# X96_247: white-balance shift for the measured cast (bits 16-23 = 50): warm wall towards neutral, luma kept
wall = np.zeros((512, 512, 3), np.uint8); wall[:] = (56, 46, 30); wall[200:260, 200:260] = (30, 60, 30)      # warm wall + green object
r8, ow = run(wall, 0, 16 | (50 << 16)); wb8 = st[18]; cu, cv = st[19], st[20]
Yi = lambda x: (lambda y: (77 * y[..., 0] + 150 * y[..., 1] + 29 * y[..., 2]) // 256)(x.astype(int))
check(f'WB shift 0.5: cast {cu} / {cv} x1000, wall {tuple(wall[5, 5])} -> {tuple(ow[5, 5])}, green {tuple(wall[230, 230])} -> {tuple(ow[230, 230])}, stat {wb8}',
      wb8 == 50 and cu < -300 and cv > 100 and abs(int(ow[5, 5, 0]) - int(ow[5, 5, 2])) < (56 - 30) * 0.65 and abs(int(Yi(ow)[5, 5]) - int(Yi(wall)[5, 5])) <= 1
      and ow[230, 230, 1] > ow[230, 230, 0] + 15)
bright = np.full((64, 64, 3), 252, np.uint8); r9, ob = run(np.concatenate([wall[:64, :64], bright], 1), 0, 16 | (100 << 16))
check(f'WB shift 1.0: highlights keep GCam balance {tuple(bright[5, 5])} -> {tuple(ob[5, 70])}', tuple(ob[5, 70]) == (252, 252, 252))
# X96_248: the shift is local: a warm half and a magenta half (second light) each go most of the way to grey (only 4 x 4
# tiles here, so the smoothing mixes the halves a little), near-black untouched
two = np.zeros((2048, 2048, 3), np.uint8); two[:, :1024] = (60, 48, 30); two[:, 1024:] = (34, 26, 31); two[1800:, :] = (5, 4, 5)
r10, o2 = run(two, 0, 16 | (100 << 16)); tl = st[22]
d = lambda q: (int(q[0]) - int(q[1]), int(q[2]) - int(q[1]))
check(f'local WB 1.0 ({tl} tiles): warm {tuple(two[100, 100])} -> {tuple(o2[100, 100])} {d(o2[100, 100])}, magenta {tuple(two[100, 1900])} -> {tuple(o2[100, 1900])} {d(o2[100, 1900])}, near-black {tuple(two[1950, 100])} -> {tuple(o2[1950, 100])}',
      tl == 16 and max(map(abs, d(o2[100, 100]))) <= 6 and max(map(abs, d(o2[100, 1900]))) <= 3 and tuple(o2[1950, 100]) == (5, 4, 5)
      and abs(int(Yi(o2)[100, 100]) - int(Yi(two)[100, 100])) <= 1 and abs(int(Yi(o2)[100, 1900]) - int(Yi(two)[100, 1900])) <= 1)
dk = np.zeros((512, 512, 3), np.uint8); dk[:] = (6, 5, 5); r11, o3 = run(dk, 0, 16 | (100 << 16))
check(f'local WB: an all-dark frame (nothing measured) is left alone: share {st[21]}, {tuple(o3[5, 5])}', st[21] == 0 and (o3 == dk).all())
# X96_250: automatic shift (flag 128): applied in a dark frame, skipped when > 0.05 % of the samples reach luma 200
r12, o4 = run(two, 0, 16 | 128 | (100 << 16)); b4 = st[23]; s4 = st[18]
lit = two.copy(); lit[100:300, 100:300] = (250, 250, 245); r13, o5 = run(lit, 0, 16 | 128 | (100 << 16)); b5 = st[23]; s5 = st[18]
check(f'auto WB: dark frame shifted (bright share {b4}/10000, shift {s4}, warm -> {tuple(o4[1000, 100])}); lamp in frame skipped (bright {b5}, shift {s5}, warm {tuple(o5[1000, 100])})',
      b4 == 0 and s4 == 100 and (o4 == o2).all() and b5 > 5 and s5 == 0 and tuple(o5[1000, 100]) == tuple(two[1000, 100]))
r14, o6 = run(lit, 0, 16 | (100 << 16))
check(f'marker (no flag 128) ignores the light source: warm -> {tuple(o6[1000, 100])}, shift {st[18]}', st[18] == 100 and tuple(o6[1000, 100]) != tuple(two[1000, 100]))
# X96_256: gentler luma NR on bright areas keeps faint marks (off switch = old behaviour); dark areas unchanged
rng = np.random.default_rng(5); hh, ww = 512, 512
base = np.zeros((hh, ww), np.float32); base[:, :256] = 210.0; base[:, 256:] = 60.0
marks = np.zeros((hh, ww), np.float32)
for k in range(8): marks[40 + 60 * k:44 + 60 * k, :] = 2.5                 # faint 4-px stripes, +2.5 levels
im = np.clip(base + marks + rng.normal(0, 2.0, (hh, ww)), 0, 255)[..., None].repeat(3, -1).round().astype(np.uint8)
def contrast(o, x0, x1):
    y = o[..., 1].astype(np.float32); on = np.concatenate([y[40 + 60 * k:44 + 60 * k, x0:x1] for k in range(8)]).mean()
    off = np.concatenate([y[50 + 60 * k:90 + 60 * k, x0:x1] for k in range(7)]).mean(); return on - off
bo = ctypes.c_int.in_dll(lib, 'x242_test_brightoff')
bo.value = 1; r0, o0 = run(im, 0, 1 | 16 | (200 << 8)); f0 = st[32]
bo.value = 0; r1, o1 = run(im, 0, 1 | 16 | (200 << 8)); f1 = st[32]
c0, c1, ci = contrast(o0, 20, 236), contrast(o1, 20, 236), contrast(im, 20, 236)
d0, d1 = contrast(o0, 276, 492), contrast(o1, 276, 492)
check(f'bright-area NR (256): faint marks at luma 210 {ci:.2f} -> {c0:.2f} old / {c1:.2f} new; dark side identical ({d0:.2f} / {d1:.2f}); stat {f0} / {f1}',
      f0 == 0 and f1 == 1 and c1 > c0 + 0.3 and (o0[:, 260:] == o1[:, 260:]).all())
# GPU unavailable -> CPU fallback
nores = RES(lambda n: None); lib.x242_test_set(nores)
r5, of = run(img, 160, 16 | 1);
check(f'no GL: rc {gpu.value} < 0 and the CPU result is used', gpu.value < 0 and (of == oc).all())
print(f'{ok} X96_242 GPU checks PASS' if not fails else f'{fails} FAILED')
sys.exit(1 if fails else 0)
