"""X96_516: whole bursts by hand on made-up quad raw frames, through native/look516.h as it is. Which frames go, and what the merged picture gains.
python3 sim516.py PHOTO.jpg [-half] [light]      a finished 50 MP photo serves as scene (-half: halved, so that it is sharp to the pixel); light: mean of the frames in steps over black. Needs clang or gcc, numpy, opencv"""
import ctypes as C, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); T = tempfile.mkdtemp()
open(T + '/h.c', 'w').write('#include "%s/../native/look516.h"\nint look(const u16 *p, long s, int w, int h, float *t, float *c) { return look516(p, s, 0, w, 0, h, 64, 1023, t, c); }\nint share(float (*t)[2], float (*c)[2], int n, int b, float *s, float *e) { return share516(t, c, n, b, s, e); }\n' % HERE)
subprocess.run(['clang', '-O2', '-fno-strict-aliasing', '-shared', '-fPIC', T + '/h.c', '-o', T + '/h.so'], check=True); lib = C.CDLL(T + '/h.so'); P_ = lambda a: a.ctypes.data_as(C.c_void_p)
def look(raw):
    t, c = np.zeros(2, np.float32), np.zeros(2, np.float32); r = lib.look(P_(raw), C.c_long(raw.shape[1]), raw.shape[1], raw.shape[0], P_(t), P_(c)); return (t, c) if r else None
def share(tc, base):
    t, c = (np.ascontiguousarray([x[k] for x in tc], np.float32) for k in (0, 1)); s, e = np.zeros(len(t), np.float32), np.zeros(1, np.float32); r = lib.share(P_(t), P_(c), len(t), base, P_(s), P_(e)); return r, s, float(e[0])
def go(s, base, limit=.6):
    """the rule of left490 in ae516.c"""
    n = len(s); room = n - (5 if n < 10 else (n + 1) // 2); return [i for i in np.argsort(s) if i != base and s[i] < limit][:room]
def gcam(r):
    """GCam's own number: greens of the picture binned 2 x 2, in steps squared"""
    b = (r[::2, ::2].astype(np.int32) + r[1::2, ::2] + r[::2, 1::2] + r[1::2, 1::2] + 2) // 4; A, B = b[0::2, 1::2], b[1::2, 0::2]; return ((A[:, :-1] - B[:, :-1]) ** 2 + (A[:, :-1] - B[:, 1:]) ** 2).mean() / 4
def linear(img, mean): x = (img.astype(np.float32) / 255) ** 2.2; return x * (mean / x.mean())
def kernel(L, ang, curve=0):
    n = int(np.ceil(L)) * 2 + 5; k = np.zeros((n, n), np.float32); t = np.linspace(-.5, .5, 400); c = n // 2; q = curve * L * (t * t - 1 / 12); x = c + L * t * np.cos(ang) - q * np.sin(ang); y = c + L * t * np.sin(ang) + q * np.cos(ang)
    for a, b in zip(x, y): i, j = int(a), int(b); u, v = a - i, b - j; k[j, i] += (1 - u) * (1 - v); k[j, i + 1] += u * (1 - v); k[j + 1, i] += (1 - u) * v; k[j + 1, i + 1] += u * v
    return k / k.sum()
GAIN = np.array([[.62, 1], [1, .42]], np.float32)                                                     # R G / G B in warm room light
def noisy(light, r): return light + r.standard_normal(light.shape, dtype=np.float32) * np.sqrt(1.3 * np.maximum(light, 0) + 20)        # as measured on the owner's 85 mm GR1 photo of 29 Dec: 54 steps squared in GCam's number
def raw(light, r): h, w = light.shape; return np.clip(np.rint(noisy(light * np.tile(np.repeat(np.repeat(GAIN, 2, 0), 2, 1), (h // 4, w // 4)), r) + 64), 0, 1023).astype(np.uint16)
def quality(ims, truth):
    """share of the detail that is left, power of what is wrong, in three bands (waves of 33 .. 12, 12 .. 7, 7 .. 4 pixels)"""
    m = np.mean(ims, 0); Q, M = np.fft.rfft2(truth - truth.mean()), np.fft.rfft2(m - m.mean()); f = np.hypot(np.fft.rfftfreq(truth.shape[1])[None], np.fft.fftfreq(truth.shape[0])[:, None]); o = []
    for a, b in ((.03, .08), (.08, .15), (.15, .25)): k = (f >= a) & (f < b); H = (M[k] * Q[k].conj()).real.sum() / (abs(Q[k]) ** 2).sum(); o += [H, (abs(M[k] - H * Q[k]) ** 2).mean()]
    return np.array(o)
def burst(sc, Ls, an, cu, sh, seed, part, P=96):
    h, w = ((min(a, b) - 2 * P) // 8 * 8 for a, b in zip(sc.shape, (6144, 8160))); y0, x0 = part
    def one(i):
        r = np.random.default_rng(seed + i); s = cv2.filter2D(sc, -1, kernel(Ls[i], an[i], cu[i]), borderType=cv2.BORDER_REFLECT) if Ls[i] > .3 else sc; q = np.ascontiguousarray(raw(s[P + sh[i][0]:P + sh[i][0] + h, P + sh[i][1]:P + sh[i][1] + w], r))
        return look(q), gcam(q), noisy(s[y0:y0 + 1024, x0:x0 + 1024], r)
    with ThreadPoolExecutor(2) as ex: return list(ex.map(one, range(len(Ls))))
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '-half']; g = cv2.cvtColor(cv2.imread(a[0]), cv2.COLOR_BGR2GRAY); g = np.ascontiguousarray(np.rot90(g)) if g.shape[0] > g.shape[1] else g
    if '-half' in sys.argv: g = np.ascontiguousarray(cv2.resize(cv2.GaussianBlur(g, (0, 0), 1), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    sc = linear(g, float(a[1]) if len(a) > 1 else 100); b = cv2.GaussianBlur(cv2.Laplacian(sc, cv2.CV_32F) ** 2, (0, 0), 200)[600:-1700, 600:-1700]; y0, x0 = (int(v) + 600 for v in np.unravel_index(np.argmax(b), b.shape)); tr = sc[y0:y0 + 1024, x0:x0 + 1024]
    for hand, med in ('calm', .8), ('normal', 2.5), ('shaky', 5):
        res = []
        for t in range(2):
            r = np.random.default_rng(100 * t + 7); L = np.minimum(med * np.exp(.75 * r.standard_normal(17)), 30); an = r.uniform(0, np.pi, 17); cu = r.uniform(-.6, .6, 17); sh = np.cumsum(r.integers(-9, 10, (17, 2)), 0).clip(-90, 90); base = int(np.argsort(L[:6])[1])
            R = burst(sc, L, an, cu, sh, 1000 * t, (y0, x0)); can, s, seen = share([x[0] for x in R], base); out = go(s, base) if can else []; G = [x[1] for x in R]
            if t == 0: print(hand, '| blur in px', ' '.join('%.1f%s' % (l, '*' if i in out else '') for i, l in enumerate(L)), '| share', ' '.join('%.2f' % x for x in s), '| detail %.1f x the noise | GCam sees %.1f to %.1f' % (seen, min(G), max(G)))
            q0, q1 = quality([x[2] for x in R], tr), quality([x[2] for i, x in enumerate(R) if i not in out], tr); res.append([len(out)] + list(q0[::2]) + list(q1[::2]) + list((q1[::2] / q0[::2]) ** 2 / (q1[1::2] / q0[1::2])))
        v = np.mean(res, 0); print('   %.1f of 17 go; detail left %.2f %.2f %.2f -> %.2f %.2f %.2f; detail to error %.2f %.2f %.2f x' % tuple(v))
