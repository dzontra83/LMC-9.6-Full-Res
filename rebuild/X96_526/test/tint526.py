"""X96Tint526's tables before GCam's own check (tint526.c), with GCam's library out of the finished APK.   python3 tint526.py XENIUS_X96_526_UNSIGNED.apk      (gcc, numpy)
Tables like vivo's, 17 x 13, strong and weak ones, round and not quite, with the middle at 1 or a little over it. The rule in X96Tint526.how: a table whose smallest value in the middle would come out over 1.05 is left alone."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; F = ME.parents[1] / 'X96_523/test/finish'; W, H = 17, 13


def table(r, strong, mid): y, x = np.mgrid[0:H, 0:W]; X, Y = (x - 8 - r.uniform(-.6, .6)) / 8, (y - 6 - r.uniform(-.5, .5)) / 6; q = .64 * X * X + .36 * Y * Y; t = np.stack([1 + (strong * (1 + r.uniform(-.12, .12))) * q ** 1.1 + r.uniform(0, .006, q.shape) for _ in range(4)]); return np.maximum(t / t.min((1, 2))[:, None, None], 1) * np.array(mid)[:, None, None]
def new(t, rb, rule=True):
    """X96Tint526 in numbers (verify526.py runs the compiled class)"""
    kr, kb = .085, .12 - .065 * min(1, max(0, (rb - .65) / .6)); m = max(kr, kb) / 3; y, x = np.mgrid[0:H, 0:W]; r2 = .64 * (2 * x / (W - 1) - 1) ** 2 + .36 * (2 * y / (H - 1) - 1) ** 2; e = (m - kr / 3, m, m, m - kb / 3)
    if rule and min(t[c, H // 2, W // 2] * (1 + .71 * e[c]) for c in range(4)) > 1.05: return t, False
    return t * 2 ** np.stack([kr * r2 + e[0], np.full(r2.shape, m), np.full(r2.shape, m), kb * r2 + e[3]]), True


if __name__ == '__main__':
    r = np.random.default_rng(526); T, N, put, bare = [], [], [], []
    for k in range(600): mid = (1, 1, 1, 1) if k % 3 == 0 else tuple(1 + r.uniform(0, .02, 4)) if k % 3 == 1 else tuple(1 + r.uniform(0, .06) + r.uniform(0, .008, 4)); t = table(r, r.uniform(.05, 2.5), mid); rb = r.uniform(.5, 1.6); n, p = new(t, rb); T.append(t); N.append(n); put.append(p); bare.append(new(t, rb, False)[0])
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / 'g.so').write_bytes(ZipFile(sys.argv[1]).read('lib/arm64-v8a/libgcastartup.so')); subprocess.run(['gcc', '-O2', '-march=native', '-fexcess-precision=16', '-ffp-contract=off', '-fno-strict-aliasing', '-w', '-I', F, '-o', d / 'x', ME / 'tint526.c', F / 'a64.c', F / 'elf.c', F / 'bt.c', '-lm'], check=True)
        text = ''.join('%d %d %s\n' % (W, H, ' '.join('%.7g' % v for v in t.ravel())) for t in T + N + bare); q = subprocess.run([d / 'x'], input=text, env=dict(os.environ, GCAM=str(d / 'g.so')), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.split(); q = np.array([int(v) for v in q])
    a, b, o, put = q[:600] == 1, q[600:1200] == 1, q[1200:] == 1, np.array(put); assert len(q) == 1800; lost = (a & ~b).sum()
    print('%s 600 tables: GCam takes %d as they come, %d after the change; lost %d. Left alone, because the middle would come out too high: %d (without that rule %d would be lost)' % ('ok    ' if not lost and a.sum() > 300 and put.sum() > 300 and (a & ~o).any() else 'WRONG ', a.sum(), b.sum(), lost, (a & ~put).sum(), (a & ~o).sum())); sys.exit(int(lost))
