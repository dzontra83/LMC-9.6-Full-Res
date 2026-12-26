"""The saved photo and the viewfinder with the new table, and LMC's own reader (its real code, r2.a.g, run by smalivm.py) for comparison.
python3 -I colour493.py SMALI_OF_CLASSES4_BEFORE FOLDER_FROM_run493.sh        (needs gcc, EGL + GLES headers, numpy; uses ../../../X96_492/java/test)"""
import os, re, subprocess, sys, tempfile, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; S4, T = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); O = HERE.parent.parent.parent; sys.path.insert(0, str(O / 'X96_467')); import smalivm
os.chdir(tempfile.mkdtemp()); os.mkdir('s'); Path('s/a.smali').write_text((S4 / 'r2/a.smali').read_text()); bad = 0
class VM(smalivm.VM):
    def android(s, c, name, params, ret, v, sig):
        if (c, name) == ('java/lang/Math', 'floor'): return smalivm.d2b(float(np.floor(smalivm.b2d(v[0]))))
        return super().android(c, name, params, ret, v, sig)
    def math(s, op, a, r):
        if op.startswith('rem-float'): x, y = (a[0], a[1]) if op.endswith('/2addr') else (a[1], a[2]); r[a[0]] = smalivm.f2b(float(np.fmod(smalivm.b2f(r[x]), smalivm.b2f(r[y])))); return
        return super().math(op, a, r)
vm = VM(Path('s'))
def old(cube, r, g, b):                          # LMC's reader for one of its 64 x 64 x 64 places
    v = [[float(x) for x in l.split()] for l in cube.read_text().split('\n') if re.match(r'[-.\d]', l)]; n = round(len(v) ** (1 / 3)); a = smalivm.Arr('[F', len(v)); q = []
    for x in v: f = smalivm.Arr('F', 3); f.a = [smalivm.f2b(i) for i in x]; q.append(f)
    a.a = q; o = vm.call('Lr2/a;->g(FFFI[[F)[F', *[smalivm.f2b(i / 63) for i in (r, g, b)], n, a); return [int(smalivm.b2f(i) * 255 + .5) for i in o.a]
subprocess.run(['gcc', '-O2', '-w', str(O / 'X96_492/java/test/colour492.c'), '-o', 't', '-lEGL', '-lGLESv2'], check=True); src = (O / 'X96_492/java/src/X96Lut492.java').read_text()
f = re.search(r'FS = "(.*?)"\n\s*\+ "(.*?)";\n', src, re.S); fs = (f[1] + f[2]).replace('\\n', '\n'); Path('vs.txt').write_text(re.search(r'VS = "(.*?)";\n', src)[1].replace('\\n', '\n')); Path('fs_orig.txt').write_text(fs); Path('fs_2d.txt').write_text(fs.replace('#extension GL_OES_EGL_image_external_essl3 : require\n', '').replace('samplerExternalOES', 'sampler2D'))
g = [l for l in (S4 / 'jp/co/cyberagent/android/gpuimage/filter/GPUImageLookupFilter.smali').read_text().split('\n') if 'inputImageTexture2;' in l and 'const-string' in l][0]; Path('gpuimage.txt').write_text(re.search(r'const-string v0, "(.*)"', g)[1].replace('\\n', '\n'))
rng = np.random.default_rng(5); W = H = 512; img = np.full((W * H, 4), 255, np.uint8); img[:, :3] = rng.integers(0, 256, (W * H, 3)); img[:256, :3] = np.arange(256)[:, None]; img.tofile('img')
for s in ('same33', 'same65', 'film17', 'film33', 'film64'):
    px = np.fromfile(T / (s + '.rgba'), np.uint8).reshape(512, 512, 4); u = np.zeros((64, 64, 64, 4), np.uint8)
    for b in range(64): u[b] = px[(b >> 3) * 64:(b >> 3) * 64 + 64, (b & 7) * 64:(b & 7) * 64 + 64]
    px.tofile('l2'); u.tofile('l3'); subprocess.run(['./t', str(W), str(H), 'img', 'l2', 'l3', '1', 'o'], check=True, capture_output=True); A, B = (np.fromfile('o' + c, np.uint8).reshape(-1, 4)[:, :3].astype(int) for c in 'AB'); d = abs(A - B).max(); c = T / (s + '.cube')
    print(s, '| photo: white %s, mid grey %s, black %s' % (B[255], B[128], B[0]), '| viewfinder white %s, photo and viewfinder differ by %d at most' % (A[255], d), "| LMC's reader: white %s, mid grey %s" % (old(c, 63, 63, 63), old(c, 32, 32, 32))); bad |= d > 1
    if s.startswith('same'): e = abs(B - img[:, :3].astype(int)).max(); print('    the LUT changes nothing, and so does the photo: off by %d at most over %d colours' % (e, W * H)); bad |= e > 2 or tuple(B[255]) != (255, 255, 255)
print('ALL OK' if not bad else 'WRONG')
