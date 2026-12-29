#!/usr/bin/env python3
"""Runs the finished ARM code of libx96sky501.so (unicorn) and the same source built for this machine on made-up pictures whose right answer is known. Needs numpy, PIL, gcc.

Usage: python3 -B native501.py libx96sky501.so

1 the ARM code gives the picture of the plain C, 50 and 12 MP, RGB, RGBA, planes, gaps between rows, odd sizes, halves in any order; nothing written round the picture; what is refused
2 a night sky with a known colour, clouds of colour noise and grain: the colour comes back, also through both JPEGs (GCam's 4:4:4, the LUT's 4:2:0)      3 a place with little merged: strong clouds go too
4 things that must stay: brightness, detail, everything bright, dark things of another colour next to each other, a roof against the sky, small coloured lights"""
import ctypes, io, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, PIL.Image as I
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib


def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc
A, N, GUARD = 0x30000000, 'Java_X96Sky501_', 4096; rng = np.random.default_rng(501); bad = 0


def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)


class Arm:
    def __init__(s, so): s.l = Lib(so)
    def run(s, b, w, h, xs, ys, cs, order=(0, 1)):
        g = bytes([0xa5]) * GUARD; l, p = s.l, A + 0x10000; l.u.mem_write(p - GUARD, g + b.tobytes() + g); r = l.call(N + 'start', 0, 0, p, w, h, xs, ys, cs); n = m = 0
        if r == 0:
            for i in order: l.call(N + 'step', 0, 0, 0, i)
            n = l.call(N + 'step', 0, 0, 1, 0); m = sum(l.call(N + 'step', 0, 0, 2, i) for i in order)
        assert bytes(l.u.mem_read(p - GUARD, GUARD)) == g and bytes(l.u.mem_read(p + b.size, GUARD)) == g, 'wrote outside the picture'; return np.frombuffer(bytes(l.u.mem_read(p, b.size)), np.uint8).copy(), r, n, m


class Host:
    def __init__(s):
        s.t = tempfile.TemporaryDirectory(); so = s.t.name + '/h.so'; subprocess.run(['gcc', '-O2', '-ffast-math', '-shared', '-fPIC', '-o', so, str(Path(__file__).resolve().parents[1] / 'native/sky501.c')], check=True); l = ctypes.CDLL(so)
        s.a, s.b = l.Java_X96Sky501_start, l.Java_X96Sky501_step; s.a.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_longlong] + [ctypes.c_int] * 5; s.b.argtypes = [ctypes.c_void_p] * 2 + [ctypes.c_int] * 2
    def run(s, b, w, h, xs, ys, cs, order=(0, 1)):
        g = np.full(GUARD, 0xa5, np.uint8); c = np.concatenate([g, b.ravel(), g]); r = s.a(None, None, c.ctypes.data + GUARD, w, h, xs, ys, cs); n = m = 0
        if r == 0: [s.b(None, None, 0, i) for i in order]; n = s.b(None, None, 1, 0); m = sum(s.b(None, None, 2, i) for i in order)
        assert (c[:GUARD] == 0xa5).all() and (c[-GUARD:] == 0xa5).all(), 'wrote outside the picture'; return c[GUARD:-GUARD], r, n, m


def go(e, a, form='rgb', gap=0, order=(0, 1)):
    h, w = a.shape[:2]
    if form == 'planes': b, r, n, m = e.run(np.concatenate([a[..., i].ravel() for i in range(3)]), w, h, 1, w, w * h, order); return np.stack(list(b.reshape(3, h, w)), 2), r, n, m
    k = 4 if form == 'rgba' else 3; q = np.full((h, w, k), 77, np.uint8); q[..., :3] = a; b = np.full((h, w * k + gap), 0x5a, np.uint8); b[:, :w * k] = q.reshape(h, -1); o, r, n, m = e.run(b, w, h, k, w * k + gap, 1, order)
    o = o.reshape(h, -1); assert (o[:, w * k:] == 0x5a).all(), 'wrote between the rows'; o = o[:, :w * k].reshape(h, w, k); assert k == 3 or (o[..., 3] == 77).all(), 'alpha'; return o[..., :3], r, n, m


# ---- pictures
def blur(a, s):
    r = int(3 * s + .5); k = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum(); f = lambda x: np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, mode='edge'), k, 'valid'), 0, x); return f(f(a).T).T
def wide(h, w, s, amp):
    """clouds of size s px, sd amp"""
    q = blur(rng.normal(0, 1, (h // 16 + 3, w // 16 + 3)), s / 16); q *= amp / q.std(); y = (np.arange(h) + .5) / 16; x = (np.arange(w) + .5) / 16; j, i = y.astype(int), x.astype(int); fy, fx = (y - j)[:, None], x - i; return ((q[j][:, i] * (1 - fx) + q[j][:, i + 1] * fx) * (1 - fy) + (q[j + 1][:, i] * (1 - fx) + q[j + 1][:, i + 1] * fx) * fy).astype(np.float32)
def fine(h, w, sd): q = rng.normal(0, 1, (h, w + 1)).astype(np.float32); return (q[:, 1:] + q[:, :-1]) * .7071 * sd
def rgb(y, u, v): r, b = y + 1.402 * v, y + 1.772 * u; return np.stack([r, (y - .299 * r - .114 * b) / .587, b], -1)
def u8(a): return np.clip(np.round(a), 0, 255).astype(np.uint8)
def ycc(a, s=32): h, w = a.shape[0] // s * s, a.shape[1] // s * s; m = a[:h, :w].reshape(h // s, s, w // s, s, 3).astype(np.float32).mean((1, 3)); y = m @ np.float32([.299, .587, .114]); return y, (m[..., 2] - y) * .5643, (m[..., 0] - y) * .7133
def sky(h, w, clouds=.5, size=120, grain=2.6):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); l = 34 + 22 * y / h; u = -2 + 3.2 * x / w; v = 1.5 - 2.4 * y / h; return l, u, v, u8(rgb(l + fine(h, w, grain), u + wide(h, w, size, clouds), v + wide(h, w, size, clouds)))
QT = {0: [1, 1, 1, 1, 1, 1, 3, 3, 1, 1, 1, 1, 1, 3, 3, 3, 1, 1, 1, 1, 1, 3, 3, 3, 1, 1, 1, 1, 3, 4, 4, 3, 1, 1, 2, 3, 3, 5, 5, 4, 1, 2, 3, 3, 4, 5, 6, 5, 3, 3, 4, 4, 5, 6, 6, 5, 4, 5, 5, 5, 6, 5, 5, 5], 1: [1, 1, 2, 3, 4, 4, 4, 4, 1, 1, 1, 3, 4, 4, 4, 4, 2, 1, 3, 4, 4, 4, 4, 4, 3, 3] + [4] * 38}
def jpegs(a):
    """GCam's, then LUT-like (a little darker, more contrast) and the LUT's -> both decoded"""
    def one(x, **k): f = io.BytesIO(); I.fromarray(x).save(f, 'JPEG', **k); return np.asarray(I.open(io.BytesIO(f.getvalue())).convert('RGB'))
    b = one(a, qtables=QT, subsampling=0); return b, one(u8(lut(b)), quality=100, subsampling=2)
def lut(a): x = np.clip(a, 0, 255).astype(np.float32) / 255; y = x ** 1.1 * 1.05; l = (y @ np.float32([.299, .587, .114]))[..., None]; return np.clip((l + (y - l) * 1.15) * 255, 0, 255)


if __name__ == '__main__':
    arm, host = Arm(sys.argv[1]), Host()
    # ---- 1
    def mixed(h, w):
        l, u, v, a = sky(h, w, .6); a[h // 2:, :w // 3] = u8(rgb(18 + fine(h - h // 2, w // 3, 2), -5., 6.)); a[h // 3:h // 2, w // 2:] = rng.integers(0, 256, (h // 2 - h // 3, w - w // 2, 3)); a[h - h // 8:] = u8(rgb(170 + fine(h // 8, w, 3), 4., -6.)); return a
    for h, w, form, gap, order in ((6144, 8160, 'rgb', 0, (0, 1)), (3064, 4080, 'rgb', 0, (1, 0)), (3072, 4096, 'rgba', 0, (0, 1)), (1537, 4111, 'rgb', 5, (1, 0)), (523, 1021, 'rgb', 0, (0, 1)), (523, 1021, 'rgba', 12, (1, 0)), (522, 1021, 'planes', 0, (0, 1)), (4099, 5003, 'rgb', 3, (0, 1))):
        a = mixed(h, w); x, r, n, m = go(arm, a, form, gap, order); y, r2, n2, m2 = go(host, a, form, gap); d = np.abs(x.astype(int) - y); ok('ARM = plain C, %dx%d %s%s' % (w, h, form, ', gaps' if gap else ''), r == r2 == 0 and n == n2 and m == m2 and d.max() <= 1 and (d > 0).mean() < 2e-4 and (x != a).mean() > .05, '%d places, %d pixels, %.4f %% of the values one level apart' % (n, m, 100 * (d > 0).mean()))
    a = mixed(1024, 1536); ok('the same again gives the same', (go(arm, a)[0] == go(arm, a)[0]).all())
    z = np.zeros(300 * 300 * 3, np.uint8)
    for what, q in (('too small', (200, 300, 3, 600, 1)), ('too large', (8200, 300, 3, 24600, 1)), ('rows too short', (300, 300, 3, 899, 1)), ('two colours', (300, 300, 2, 900, 1)), ('strange planes', (300, 300, 3, 900, 90000)), ('no colour step', (300, 300, 3, 900, 0))): b, r, n, m = arm.run(z, *q); ok('refused: ' + what, r == -1 and not b.any())
    # ---- 2, 3
    for what, clouds, size, grain, lim in (('a sky as in his photos', .35, 110, 2.6, .2), ('few frames merged, strong clouds as in the street photos', .85, 90, 5.5, .4), ('hardly any clouds or grain', .1, 100, .8, .14)):
        h, w = 3072, 4080 * 2; l, u, v, a = sky(h, w, clouds, size, grain); b = go(arm if clouds == .35 else host, a)[0]; t = rgb(l, u, v); T = ycc(t); q = [ycc(x) for x in (a, b)]; e = [np.sqrt((((x[1] - T[1]) ** 2 + (x[2] - T[2]) ** 2) / 2).mean()) for x in q]
        ok('%s: colour off by' % what, e[1] < lim and e[1] < .6 * e[0] or e[0] < .12 and e[1] < e[0] * 1.02, '%.3f, was %.3f' % (e[1], e[0])); ok('   brightness the same', abs(q[1][0] - q[0][0]).max() < .12 and abs((q[1][0] - q[0][0]).mean()) < .01, 'at most %.3f of a level in 32 x 32 pixels' % abs(q[1][0] - q[0][0]).max())
        T2 = ycc(lut(t)); j = [[ycc(x) for x in jpegs(p)] for p in (a, b)]; f = [[np.sqrt((((x[1] - g[1]) ** 2 + (x[2] - g[2]) ** 2) / 2).mean()) for x, g in zip(k, (T, T2))] for k in j]; ok('   through the JPEGs', f[1][0] < .75 * f[0][0] and f[1][1] < .75 * f[0][1], 'first %.3f (was %.3f), after the LUT %.3f (was %.3f)' % (f[1][0], f[0][0], f[1][1], f[0][1]))
    # ---- 4
    h, w = 3072, 4080 * 2; l, u, v, a = sky(h, w, 0, 100, 2.6)
    b = a.copy(); b[:, w // 2:] = u8(rgb(l + fine(h, w, 2.6), u - 7, v + 5)[:, w // 2:]); c = go(host, b)[0]; p, q = ycc(b, 16), ycc(c, 16); d = np.hypot(q[1] - p[1], q[2] - p[2]); m = w // 32; ok('two dark walls, 8 steps of colour apart: neither takes from the other', d[:, m - 40:m + 40].max() < .6 and d[:, m - 40:m + 40].mean() < .15, 'at most %.2f of a level, mean %.3f' % (d[:, m - 40:m + 40].max(), d[:, m - 40:m + 40].mean()))
    b = a.copy(); b[h // 2:] = u8(rgb(14 + fine(h, w, 1.5), -3., 5.)[h // 2:]); c = go(host, b)[0]; p, q = ycc(b, 16), ycc(c, 16); d = np.hypot(q[1] - p[1], q[2] - p[2]); m = h // 32; ok('dark roof against the sky', d[m - 20:m + 20].max() < .7, 'at most %.2f' % d[m - 20:m + 20].max())
    b = a.copy(); b[1000:1016, 3000:3016] = (250, 60, 40); b[1500:1532, 5000:5040] = (60, 90, 250); c = go(host, b)[0]; e = np.abs(c.astype(int) - b); ok('small coloured lights stay, their colour does not run', e[1000:1016, 3000:3016].max() <= 3 and e[1500:1532, 5000:5040].max() <= 3 and np.hypot(*(ycc(c, 16)[i][60:66, 184:192] - ycc(a, 16)[i][60:66, 184:192] for i in (1, 2)))[[0, 0, -1, -1], [0, -1, 0, -1]].max() < .4, 'at most %d levels in them' % max(e[1000:1016, 3000:3016].max(), e[1500:1532, 5000:5040].max()))
    b = u8(rgb(101 + 60 * rng.random((h, w), dtype=np.float32), u, v)); c = go(host, b)[0]; ok('a bright picture: not one value changes', (c == b).all())
    t = 45 + 40 * ((np.mgrid[0:h, 0:w].sum(0) // 40) % 2); b = u8(rgb(t + fine(h, w, 2), u, v)); c = go(host, b)[0]; ok('full of detail: left alone', np.hypot(*(ycc(c, 16)[i] - ycc(b, 16)[i] for i in (1, 2))).max() < .5, '%.2f' % np.hypot(*(ycc(c, 16)[i] - ycc(b, 16)[i] for i in (1, 2))).max())
    c = go(host, a)[0]; e = (c.astype(int) - a) @ np.float32([.299, .587, .114]); ok('detail and grain of the brightness: the change of one pixel', e.std() < .75 and abs(e.mean()) < .01, 'sd %.2f of a level, grain %.1f' % (e.std(), 2.6))
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
