"""X96_517: whole bursts by hand on made-up frames as GR1, GR3 and SR hand them to GCam, through native/look517.h as it is. Which frames go, and what the merged picture gains.
python3 sim517.py PHOTO.jpg [light]      a finished 50 MP photo, halved, serves as scene; light: mean of the frames in steps over black. Needs clang, numpy, opencv"""
import ctypes as C, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent.parent / 'X96_516/test'))
import cv2, numpy as np
import sim516 as S
T = tempfile.mkdtemp(); Path(T + '/h.c').write_text('#include "%s/native/look517.h"\nint look(const void *p, int k, long s, int w, int h, float *t, float *c) { return look517(p, k, s, 0, w, 0, h, 64, 1023, t, c); }\nint share(float (*t)[2], float (*c)[2], int n, int b, float *s, float *e) { return share516(t, c, n, b, s, e); }\n' % HERE.parent)
subprocess.run(['clang', '-O2', '-fno-strict-aliasing', '-shared', '-fPIC', T + '/h.c', '-o', T + '/h.so'], check=True); lib = C.CDLL(T + '/h.so')
def look(raw, packed=False):
    t, c = np.zeros(2, np.float32), np.zeros(2, np.float32); h, w = raw.shape
    if packed: q = raw.reshape(h, w // 4, 4); o = np.zeros((h, w // 4, 5), np.uint8); o[..., :4] = q >> 2; o[..., 4] = (q & 3) @ np.array([1, 4, 16, 64]); raw = np.ascontiguousarray(o)
    r = lib.look(S.P_(raw), int(packed), C.c_long(raw.strides[0]), w, h, S.P_(t), S.P_(c)); return (t, c) if r else None
def bayer(q):
    """quad raw -> single colours in a row, as a phone does it before SR gets its frames: every pixel from those of its colour nearby, weighted by distance; the noise gets softer and spreads over neighbours. vivo's own way is not known"""
    x = q.astype(np.float32) - 64; h, w = x.shape; y, z = np.mgrid[0:h, 0:w]; quad = (y >> 1 & 1) * 2 + (z >> 1 & 1); want = (y & 1) * 2 + (z & 1); o = np.zeros_like(x)
    for c in range(4): m = (quad == c).astype(np.float32); a, b = (cv2.GaussianBlur(v, (7, 7), .9) for v in (x * m, m)); k = want == c; o[k] = (a / np.maximum(b, 1e-6))[k]
    return np.clip(np.rint(o + 64), 0, 1023).astype(np.uint16)
if __name__ == '__main__':
    g = cv2.cvtColor(cv2.imread(sys.argv[1]), cv2.COLOR_BGR2GRAY); g = np.ascontiguousarray(np.rot90(g)) if g.shape[0] > g.shape[1] else g; g = np.ascontiguousarray(cv2.resize(cv2.GaussianBlur(g, (0, 0), 1), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)); light = float(sys.argv[2]) if len(sys.argv) > 2 else 40
    sc = S.linear(g, light); b = cv2.GaussianBlur(cv2.Laplacian(sc, cv2.CV_32F) ** 2, (0, 0), 200)[600:-1700, 600:-1700]; y0, x0 = (int(v) + 600 for v in np.unravel_index(np.argmax(b), b.shape)); tr = sc[y0:y0 + 1024, x0:x0 + 1024]; P = 96; h, w = ((min(a, b) - 2 * P) // 8 * 8 for a, b in zip(sc.shape, (6144, 8160)))
    for hand, med in ('calm', .8), ('normal', 2.5), ('shaky', 5):
        for t in range(2):
            r = np.random.default_rng(100 * t + 7); L = np.minimum(med * np.exp(.75 * r.standard_normal(17)), 30); an = r.uniform(0, np.pi, 17); cu = r.uniform(-.6, .6, 17); sh = np.cumsum(r.integers(-9, 10, (17, 2)), 0).clip(-90, 90); base = int(np.argsort(L[:6])[1])
            def one(i):
                q = np.random.default_rng(1000 * t + i); s = cv2.filter2D(sc, -1, S.kernel(L[i], an[i], cu[i]), borderType=cv2.BORDER_REFLECT) if L[i] > .3 else sc; f = np.ascontiguousarray(S.raw(s[P + sh[i][0]:P + sh[i][0] + h, P + sh[i][1]:P + sh[i][1] + w], q)); return look(f), look(f, True), look(bayer(f)), S.noisy(s[y0:y0 + 1024, x0:x0 + 1024], q)
            with ThreadPoolExecutor(2) as ex: R = list(ex.map(one, range(17)))
            print(hand, t, '| blur in px', ' '.join('%.1f' % l for l in L), '| reference', base)
            for k, name in enumerate(('GR1', 'GR3', 'SR ')):
                can, s, seen = S.share([x[k] for x in R], base); out = S.go(s, base) if can else []; q0, q1 = S.quality([x[3] for x in R], tr), S.quality([x[3] for i, x in enumerate(R) if i not in out], tr)
                print('   %s share %s | detail %5.1f x the noise | go: %s | detail left %.2f %.2f %.2f -> %.2f %.2f %.2f; detail to error %.2f %.2f %.2f x' % ((name, ' '.join('%.2f' % x for x in s), seen, sorted(int(i) for i in out)) + tuple(q0[::2]) + tuple(q1[::2]) + tuple((q1[::2] / q0[::2]) ** 2 / (q1[1::2] / q0[1::2]))))
