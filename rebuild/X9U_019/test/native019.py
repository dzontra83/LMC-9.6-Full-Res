#!/usr/bin/env python3
"""Runs the finished ARM code of libx96lines019.so (unicorn) and the same source built for this machine on made-up pictures. Needs numpy, gcc, unicorn.   python3 -B native019.py libx96lines019.so
1 ARM = plain C, sizes, RGB and RGBA, gaps between rows, halves in any order, nothing written outside   2 lines of known strength go, brightness and grain stay   3 no lines: hardly a pixel changes   4 a real fence of 2 pixels stays"""
import ctypes, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc; A, N, GUARD = 0x30000000, 'Java_X96Lines019_', 4096; rng = np.random.default_rng(19); bad = 0
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + str(more)), flush=True)
class Arm:
    def __init__(s, so): s.l = Lib(so)
    def run(s, b, w, h, xs, ys, cs, order=(0, 1)):
        g = bytes([0xa5]) * GUARD; l, p = s.l, A + 0x10000; l.u.mem_write(p - GUARD, g + b.tobytes() + g); r = l.call(N + 'start', 0, 0, p, w, h, xs, ys, cs); n = m = 0
        if r == 0: [l.call(N + 'step', 0, 0, 0, i) for i in order]; n = l.call(N + 'step', 0, 0, 1, 0); m = sum(l.call(N + 'step', 0, 0, 2, i) for i in order)
        assert bytes(l.u.mem_read(p - GUARD, GUARD)) == g and bytes(l.u.mem_read(p + b.size, GUARD)) == g, 'wrote outside'; return np.frombuffer(bytes(l.u.mem_read(p, b.size)), np.uint8).copy(), r, n, m
class Host:
    def __init__(s, *flags):
        s.t = tempfile.TemporaryDirectory(); so = s.t.name + '/h.so'; subprocess.run(['clang', '-O2', '-ffast-math', '-shared', '-fPIC', *flags, '-o', so, str(Path(__file__).resolve().parents[1] / 'native/lines019.c')], check=True); l = ctypes.CDLL(so)
        s.a, s.b = l.Java_X96Lines019_start, l.Java_X96Lines019_step; s.a.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_longlong] + [ctypes.c_int] * 5; s.b.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_int] * 2
    def run(s, b, w, h, xs, ys, cs, order=(0, 1)):
        g = np.full(GUARD, 0xa5, np.uint8); c = np.concatenate([g, b.ravel(), g]); r = s.a(None, None, c.ctypes.data + GUARD, w, h, xs, ys, cs); n = m = 0
        if r == 0: [s.b(None, None, 0, i) for i in order]; n = s.b(None, None, 1, 0); m = sum(s.b(None, None, 2, i) for i in order)
        assert (c[:GUARD] == 0xa5).all() and (c[-GUARD:] == 0xa5).all(), 'wrote outside'; return c[GUARD:-GUARD], r, n, m
def go(e, a, xs=3, gap=0, order=(0, 1)):
    h, w = a.shape[:2]; ys = w * xs + gap; b = np.full((h, ys), 77, np.uint8); v = b[:, :w * xs].reshape(h, w, xs); v[..., :3] = a; c, r, n, m = e.run(b, w, h, xs, ys, 1, order); c = c.reshape(h, ys); u = c[:, :w * xs].reshape(h, w, xs)
    assert (c[:, w * xs:] == 77).all() and (xs == 3 or (u[..., 3] == 77).all()); return u[..., :3], r, n, m
def lines(w, h, rows, cols, chk=0): y, x = np.mgrid[:h, :w].astype(np.float32); sy, sx = 1 - 2 * (y % 2), 1 - 2 * (x % 2); u, v = x / w * 2 - 1, y / h * 2 - 1; return 1 + rows * -v * sy + cols * -u * sx + chk * u * v * sx * sy
def scene(w, h, noise=1.5): y, x = np.mgrid[:h, :w].astype(np.float32); g = np.stack([90 + 60 * y / h, 110 + 60 * y / h, 170 + 40 * y / h], 2); g[h * 2 // 3:] *= .5; g[:, w // 3:w // 3 + 9] = 20; return g + rng.normal(0, noise, (h, w, 1))
def rest(a, clean): h, w = a.shape[:2]; d = a.astype(np.float32) - clean; y, x = np.mgrid[:h, :w]; r = d / np.maximum(clean, 8); return max(abs(float((r[j:j + 256, i:i + 256] * s[j:j + 256, i:i + 256, None]).mean())) for s in (1 - 2 * (y % 2), 1 - 2 * (x % 2)) for j in range(0, h - 255, 256) for i in range(0, w - 255, 256)) * 100
u8 = lambda a: np.clip(np.rint(a), 0, 255).astype(np.uint8)
if __name__ == '__main__':
    arm, host = Arm(sys.argv[1]), Host()
    for w, h, xs, gap, order in (1024, 768, 3, 0, (0, 1)), (1024, 768, 4, 0, (1, 0)), (1023, 769, 3, 13, (1, 0)), (1038, 771, 3, 5, (0, 1)), (512, 512, 3, 0, (0, 1)):
        s = u8(scene(w, h) * lines(w, h, .012, .015, .004)[..., None]); a, b = go(arm, s, xs, gap, order), go(host, s, xs, gap, order); d = np.abs(a[0].astype(int) - b[0]); ok('ARM = C, %d x %d, step %d, gap %d' % (w, h, xs, gap), a[1:] == b[1:] and a[1] == 0 and d.max() <= 1 and (d > 0).mean() < 1e-4, '%d of %d differ, top %d' % ((d > 0).sum(), d.size, a[2]))
    s = rng.integers(0, 256, (640, 768, 3), dtype=np.uint8); a, b = go(arm, s), go(host, s); ok('pure noise: ARM = C', np.abs(a[0].astype(int) - b[0]).max() <= 1)
    ok('refused: too small, too big, four planes, no picture', all(arm.run(np.zeros(16, np.uint8), *q)[1] == 1 for q in ((400, 4000, 3, 1200, 1), (9000, 6000, 3, 27000, 1), (4000, 3000, 1, 4000, 12000000), (4000, 3000, 3, 100, 1))))
    w, h = 4096, 3072; c = scene(w, h); s = u8(c * lines(w, h, .010, .012, .003)[..., None]); r, _, top, _ = go(host, s); ok('known lines go', rest(r, c) < .12 < .8 < rest(s, c), 'strongest in 256 px fields %.2f %% -> %.2f %%, measured up to %.2f %%' % (rest(s, c), rest(r, c), top / 100)); e = (r - c)[100:900, 100:900]; ok('brightness and grain stay', abs((r.astype(float) - u8(c)).mean()) < .03 and np.std(r - c) < 1, 'mean %+.3f' % (r.astype(float) - u8(c)).mean())
    s = u8(c); r = go(host, s)[0]; ok('no lines: stays', (r != s).mean() < .02, '%.2f %% of the values, by 1' % (100 * (r != s).mean()))
    f = c.copy(); f[1000:1200, 1000:1200] *= 1 + .1 * (1 - 2 * (np.arange(200) % 2))[None, :, None]; s = u8(f); r = go(host, s)[0]; q = lambda a: float((a[1000:1200, 1000:1200].astype(float) * (1 - 2 * (np.arange(200) % 2))[None, :, None]).mean()); ok('a real fence of 2 pixels stays', q(r) > .97 * q(s), '%.2f -> %.2f' % (q(s), q(r)))
    Host('-fsanitize=undefined', '-fno-sanitize-recover=all', '-lubsan') if 0 else None; print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
