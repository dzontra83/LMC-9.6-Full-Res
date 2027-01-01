"""The detail step told to do less (native/fin528.c), built for this machine and called as the phone calls it (../../X96_507/test/lib507.py), against fin523.c on photos.   python3 fine528.py PHOTO.jpg ..     needs gcc, numpy, PIL"""
import subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_507/test'))
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from lib507 import Lib
Image.MAX_IMAGE_PIXELS = None; BAD = []
def ok(what, good, *more): print('ok   ' if good else 'FAIL ', what, *(() if good else more)); good or BAD.append(what)

if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t:
        L = []
        for n, s in (('a', R / 'X96_523/native/fin523.c'), ('b', HERE.parent / 'native/fin528.c')): subprocess.run(['gcc', '-O2', '-ffast-math', '-w', '-shared', '-fPIC', '-o', '%s/%s.so' % (t, n), str(s)], check=True); L.append(Lib('%s/%s.so' % (t, n)))
        old, new = L; less = lambda n: 1 | n << 8
        for f in sys.argv[1:]:
            a = np.ascontiguousarray(np.asarray(ImageOps.exif_transpose(Image.open(f)).convert('RGB').filter(ImageFilter.GaussianBlur(.75)))); h, w = a.shape[:2];                    # a little softer: a finished photo has had the step
            a = np.ascontiguousarray(a[h // 4:h // 4 + 3072, w // 4:w // 4 + 3072]); name = Path(f).name[4:19]
            def run(l, lens, sky=0): p = a.copy(); r = l.fine(p, lens, sky); return p, r[:4]
            g = [run(old, *k) for k in ((1,), (0,), (1, 100), (0, 60), (-1, 100))]; q = [run(new, *k) for k in ((1,), (0,), (1, 100), (0, 60), (-1, 100))]; ok('%s: 85 mm (strength %.0f %%), 14 mm, with clouds, clouds alone: byte for byte as in 523' % (name, g[0][1][1] / 10), all((x[0] == y[0]).all() and x[1] == y[1] for x, y in zip(g, q)), [x[1] for x in g], [x[1] for x in q])
            p, r = run(new, less(100)); ok('   all of it less: not one pixel changes, strength %d' % r[1], (p == a).all() and r[0] == 0 and r[1] == 0 and r[2] == 0, r); p, r = run(new, less(100), 100); ok('   and by day the clouds as without a detail step', (p == g[4][0]).all(), r)
            e = [np.abs(run(new, less(n) if n else 1)[0].astype(int) - a).mean() for n in (0, 25, 50, 75, 90, 100)]; ok('   0, 25, 50, 75, 90, 100 %% less: changes %s levels' % ' '.join('%.2f' % x for x in e), all(x >= y for x, y in zip(e, e[1:])) and (e[0] < .05 or .35 < e[2] / e[0] < .65), e)
        p = a.copy(); ok('101 %, an unknown lens: refused, the picture stays', all(new.fine(p, l)[0] == 1 for l in (less(101), 2, 2 | 100 << 8)) and (p == a).all())
    print('ALL OK' if not BAD else 'FAIL: %s' % BAD); sys.exit(bool(BAD))
