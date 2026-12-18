"""Host test of the X96_358 stand-in colour fix with the repo's own native code (cfa187.c, N.u from tbin.c).

A scene is sampled as a 4080x3072 RGGB frame, goes through N.u and is then read the way GCam reads it: standard Bayer in
ER / SR, quad Bayer in GR1 / GR3. Prints the mean R, G, B of scene and result, before (355) and after (358).
Usage: uv run --with numpy --with pillow python test/standin_colour.py picture.jpg
"""
import ctypes, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2] / 'X96_281'; T = Path(tempfile.mkdtemp())
u = re.search(r'int Java_TemporalBinning_00024N_u\(.*?\n\}\n', (R / 'tbin/tbin.c').read_text(), re.S)[0]
u = u.replace('JNIEnv* env, jobject cls, jobject src', 'const void* src').replace('jobject dst', 'void* dst')
u = re.sub(r'GetAddr addr.*\n', '', u).replace('(void)cls;', '')
u = u.replace('src ? (const unsigned char*)addr(env, src) : 0', 'src').replace('dst ? (u16*)addr(env, dst) : 0', 'dst')
u = re.sub(r'    if \(cap\(env, \w+\).*\n', '', u)
assert 'env' not in u
(T / 'u.c').write_text('typedef unsigned short u16; typedef long long i64;\n' + u.replace('Java_TemporalBinning_00024N_u', 'standin'))
m = re.search(r'typedef unsigned short u16;.*?\n    return 1;\n\}\n', (R / 'native/cfa187.c').read_text(), re.S)[0]
(T / 'q.c').write_text(m)
subprocess.run(['cc', '-O2', '-w', '-shared', '-fPIC', '-o', T / 'l.so', T / 'u.c', T / 'q.c'], check=True)
L = ctypes.CDLL(str(T / 'l.so')); P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
q = lambda a, inv: L.cfa187(P(a), a.shape[1] // 4 * 4 if a.shape[1] != 4096 else 4080, a.shape[0], a.strides[0], inv)

rgb = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((4080, 3072)), dtype=np.uint16) * 3 + 64
src = np.zeros((3072, 4096), np.uint16)
for y, x, c in ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 2)): src[y::2, x:4080:2] = rgb[y::2, x::2, c]
def standin(s):
    d = np.zeros((6144, 8192), np.uint16); assert L.standin(P(s), s.strides[0], 4080, 3072, P(d)) == 0; return d
def read(d, quad):                                      # colours per phase over the picture area, like a demosaic would
    d = d[0:6144, 16:8176]; s = (lambda a, i: a // 2 % 2) if quad else (lambda a, i: a % 2)
    yy, xx = np.arange(d.shape[0]), np.arange(d.shape[1]); c = {}
    for name, py, px in (('R', 0, 0), ('Gr', 0, 1), ('Gb', 1, 0), ('B', 1, 1)):
        c[name] = d[np.ix_(yy[s(yy, 0) == py], xx[s(xx, 0) == px])]
    return c
def means(c): return [round(float(v.mean()) - 64, 1) for v in (c['R'], np.concatenate([c['Gr'].ravel(), c['Gb'].ravel()]), c['B'])]
truth = [round(float(rgb[..., i].mean()) - 64, 1) for i in range(3)]
print('scene            ', truth)
er0 = standin(src); er1 = er0.copy(); assert q(er1, 1) == 1
metered = src.copy(); assert q(metered, 0) == 1
back = metered.copy(); assert q(back, 1) == 1 and (back == src).all()
gr0, gr1 = standin(metered), standin(back)
rows = (('ER/SR 355', read(er0, 0)), ('ER/SR 358', read(er1, 0)), ('GR metered 355', read(gr0, 1)), ('GR metered 358', read(gr1, 1)))
for n, c in rows: print('%-17s' % n, means(c))
for n, c in rows[1::2]: assert max(abs(a - b) for a, b in zip(means(c), truth)) < 1.5, n
c = read(er1, 0); assert (c['R'][::2, ::2] == src[0:3072:2, 0:4080:2]).all()        # exact pixels, not only the averages
out = np.stack([c['R'], (c['Gr'] + c['Gb']) // 2, c['B']], -1)
bad = read(er0, 0); bad = np.stack([bad['R'], (bad['Gr'] + bad['Gb']) // 2, bad['B']], -1)
if len(sys.argv) > 2:
    f = lambda a: Image.fromarray(np.clip((a.astype(np.int32) - 64) // 3, 0, 255).astype(np.uint8)).resize((1020, 768))
    w = Image.new('RGB', (2060, 768), 'white'); w.paste(f(bad), (0, 0)); w.paste(f(out), (1040, 0)); w.save(sys.argv[2])
print('PASS')
