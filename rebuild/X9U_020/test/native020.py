#!/usr/bin/env python3
"""Runs the finished ARM code of libx96grid020.so (unicorn) and the same source built for this machine on made-up pictures. Needs numpy, gcc, unicorn.   python3 -B native020.py libx96grid020.so
1 ARM = plain C (a level apart in a few places at most), sizes, RGB and RGBA, gaps between rows, halves in any order, nothing written outside   2 a grid that changes from place to place goes, also where halves and fields meet
3 a picture with grain and detail but no grid: not touched   4 sharper: contrast at 6 to 12 pixels, no seams at edges, flat places stay flat"""
import ctypes, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc; A, N, GUARD = 0x30000000, 'Java_X96Grid020_', 4096; rng = np.random.default_rng(19); bad = 0
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + str(more)), flush=True)
class Arm:
    def __init__(s, so): s.l = Lib(so)
    def run(s, b, w, h, xs, ys, cs, order=(0, 1), power=0):
        g = bytes([0xa5]) * GUARD; l, p = s.l, A + 0x10000; l.u.mem_write(p - GUARD, g + b.tobytes() + g); r = l.call(N + 'start', 0, 0, p, w, h, xs, ys, cs); n = m = 0
        if r == 0 and not power: [l.call(N + 'step', 0, 0, 0, i) for i in order]; n = l.call(N + 'step', 0, 0, 1, 0); m = sum(l.call(N + 'step', 0, 0, 2, i) for i in order)
        elif r == 0: l.call(N + 'sharpen', 0, 0, power, -1 & 0xffffffff); m = sum(l.call(N + 'sharpen', 0, 0, power, i) for i in order)
        assert bytes(l.u.mem_read(p - GUARD, GUARD)) == g and bytes(l.u.mem_read(p + b.size, GUARD)) == g, 'wrote outside'; return np.frombuffer(bytes(l.u.mem_read(p, b.size)), np.uint8).copy(), r, n, m
class Host:
    def __init__(s, *flags):
        s.t = tempfile.TemporaryDirectory(); so = s.t.name + '/h.so'; subprocess.run(['clang', '-O2', '-ffast-math', '-shared', '-fPIC', *flags, '-o', so, str(Path(__file__).resolve().parents[1] / 'native/grid020.c')], check=True); l = ctypes.CDLL(so)
        s.a, s.b, s.c = l.Java_X96Grid020_start, l.Java_X96Grid020_step, l.Java_X96Grid020_sharpen; s.c.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_int] * 2; s.a.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_longlong] + [ctypes.c_int] * 5; s.b.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_int] * 2
    def run(s, b, w, h, xs, ys, cs, order=(0, 1), power=0):
        g = np.full(GUARD, 0xa5, np.uint8); c = np.concatenate([g, b.ravel(), g]); r = s.a(None, None, c.ctypes.data + GUARD, w, h, xs, ys, cs); n = m = 0
        if r == 0 and not power: [s.b(None, None, 0, i) for i in order]; n = s.b(None, None, 1, 0); m = sum(s.b(None, None, 2, i) for i in order)
        elif r == 0: s.c(None, None, power, -1); m = sum(s.c(None, None, power, i) for i in order)
        assert (c[:GUARD] == 0xa5).all() and (c[-GUARD:] == 0xa5).all(), 'wrote outside'; return c[GUARD:-GUARD], r, n, m
def go(e, a, xs=3, gap=0, order=(0, 1), power=0):
    h, w = a.shape[:2]; ys = w * xs + gap; b = np.full((h, ys), 77, np.uint8); v = b[:, :w * xs].reshape(h, w, xs); v[..., :3] = a; c, r, n, m = e.run(b, w, h, xs, ys, 1, order, power); c = c.reshape(h, ys); u = c[:, :w * xs].reshape(h, w, xs)
    assert (c[:, w * xs:] == 77).all() and (xs == 3 or (u[..., 3] == 77).all()); return u[..., :3], r, n, m
u8 = lambda a: np.clip(np.rint(a), 0, 255).astype(np.uint8)
def scene(w, h, noise=1.5, detail=1):
    y, x = np.mgrid[:h, :w].astype(np.float32); g = 90 + 50 * y / h; g[:, w // 3:w // 3 + 60] = 40; g[h // 2 - 30:h // 2 + 30, w // 4:] += 40; g[(x // 90 + y // 70) % 3 == 0] += 25
    if detail: k = np.exp(-.5 * (np.arange(-4, 5) / .7) ** 2); k /= k.sum(); r = rng.normal(0, 14, (h, w)); r = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, r); r = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 1, r); g = g + r * (x > w * .6)
    return np.stack([g * .9, g, g * 1.1], 2) + rng.normal(0, noise, (h, w, 1))
def grid(w, h): y, x = np.mgrid[:h, :w].astype(np.float32); return (3 * np.sin(x / 37) * np.cos(y / 53) * (1 - 2 * (x % 2)) + 3 * np.cos(x / 41 + y / 60) * (1 - 2 * (y % 2)) + 2.5 * np.sin(y / 70) * np.array([1, 0, -1, 0])[((x - y) % 4).astype(int)])[..., None]
rms = lambda a, m=8: float(np.sqrt((np.asarray(a, np.float32)[m:-m, m:-m] ** 2).mean()))
def rhythm(a): g = a[..., 1].astype(np.float32); H, W = g.shape; s = (1 - 2 * (np.arange(W) % 2))[None]; d = (g - .5 * (np.roll(g, 1, 1) + np.roll(g, -1, 1))) * .5 * s; k = np.ones(9) / 9; d = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 1, d); return np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, d)
if __name__ == '__main__':
    arm, host = Arm(sys.argv[1]), Host()
    for w, h, xs, gap, order in (1024, 768, 3, 0, (0, 1)), (1024, 768, 4, 0, (1, 0)), (1023, 777, 3, 13, (1, 0)), (1038, 1290, 3, 5, (0, 1)), (512, 512, 3, 0, (0, 1)):
        for power in 0, 120:
            s = u8(scene(w, h) + grid(w, h)); a, b = go(arm, s, xs, gap, order, power), go(host, s, xs, gap, order, power); d = np.abs(a[0].astype(int) - b[0]); ok('ARM = C, %s, %d x %d, step %d, gap %d' % ('sharper' if power else 'grid', w, h, xs, gap), a[1:] == b[1:] and a[1] == 0 and d.max() <= 1 and (d > 0).mean() < 1e-3 and a[3] > 0, '%d of %d differ, found %d' % ((d > 0).sum(), d.size, a[2]))
    ok('refused: too small, too big, planes, no picture', all(arm.run(np.zeros(16, np.uint8), *q)[1] == 1 for q in ((400, 4000, 3, 1200, 1), (9000, 6000, 3, 27000, 1), (4000, 3000, 1, 4000, 12000000), (4000, 3000, 3, 100, 1))))
    w, h = 3072, 2560; c = scene(w, h); s = u8(c + grid(w, h)); r, _, top, _ = go(host, s); q = go(host, s, order=(1, 0))[0]; m = h // 2 // 256 * 256; e = r - c
    ok('a grid that changes goes', rms(rhythm(r)) < .25 * rms(rhythm(s)) and top > 900, 'columns %.2f -> %.2f levels (without a grid %.2f), %d of 1000 fields; off the true picture %.2f -> %.2f' % (rms(rhythm(s)), rms(rhythm(r)), rms(rhythm(u8(c))), top, rms(s - c), rms(e)))
    ok('halves in any order: the same', (q == r).all()); ok('no seam where halves and fields meet', rms(e[m - 8:m + 8], 1) < 1.15 * rms(e) and rms(e[:, 1272:1288], 1) < 1.15 * rms(e), '%.2f, %.2f against %.2f' % (rms(e[m - 8:m + 8], 1), rms(e[:, 1272:1288], 1), rms(e)))
    s = u8(c); r, _, top, _ = go(host, s); ok('grain and detail without a grid: not touched', top < 30 and (r != s).mean() < .05, '%d of 1000 fields, %.1f %% of the values' % (top, 100 * (r != s).mean()))
    y, x = np.mgrid[:1024, :1024].astype(np.float32); f = np.repeat((110 + 12 * np.sin(2 * np.pi * x / 9))[..., None], 3, 2); f[:, 512:] = 70; f[:, 640:] = 180; r, _, _, _ = go(host, u8(f), power=120); a = r[100:900, 100:400, 1].astype(float); ok('sharper: 9 pixels wide', 1.25 < a.std() / f[100:900, 100:400, 1].std() < 1.6, 'x %.2f' % (a.std() / f[100:900, 100:400, 1].std()))
    ok('   edge from 70 to 180: stays near', r[100:900, 560:720].min() >= 50 and r[100:900, 560:720].max() <= 200, '%d to %d' % (r[100:900, 560:720].min(), r[100:900, 560:720].max())); ok('   flat stays flat', (np.abs(r[100:900, 800:1000].astype(int) - 180) <= 1).all())
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
