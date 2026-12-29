#!/usr/bin/env python3
"""The finished ARM code of libx96fin507.so (unicorn) and the same source built for this machine, on made-up pictures.   Needs numpy, clang, unicorn.   python3 -B native507.py libx96fin507.so
detail   ARM = plain C (14 and 85 mm, with and without clouds, odd sizes, gaps between rows, halves in any order); other sizes of the tiles: the same picture, so no seams; both halves at once, 30 times: the same;
         calm walls and mere grain stay; soft edges get steeper without a halo; a saw tooth does not grow; colours stay; nothing written outside picture and room; what is refused
clouds   ARM = plain C; over all 16.7 million colours: no borders, brightness stays, skin, blue, leaves, paint, strong colours and everything darker stay, yellow close to white goes; the same with and without the detail step
glow     ARM = plain C, one and three colours, gaps; what is refused"""
import ctypes, re, struct, subprocess, sys, tempfile, threading
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc; F, W, G = 'Java_X96Fine507_', 'Java_X96Map507_warp', 4096; rng = np.random.default_rng(507); bad = 0; P, I, L = ctypes.c_void_p, ctypes.c_int, ctypes.c_longlong; g = bytes([0xa5]) * G
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more != '' and ': ' + str(more) or ''), flush=True)


class Arm:
    def __init__(s, so): s.l = lib481.Lib(so); s.at = 0x60000100; s.room = s.l.call(F + 'said', 0, 0, 3)
    def env(s, q, n):          # a table with GetDirectBufferAddress (230) and ...Capacity (231): movz / movk x0, value; ret. New code goes to a new place, the emulator keeps old code
        e = 0x20001000; c = lambda v: struct.pack('<III', 0xD2800000 | (v & 0xffff) << 5, 0xF2A00000 | (v >> 16 & 0xffff) << 5, 0xD65F03C0); u = s.l.u; u.mem_write(e, struct.pack('<Q', e + 64)); s.at += 32; assert s.at < 0x60000fe0; u.mem_write(s.at, c(q) + bytes(4) + c(n)); u.mem_write(e + 64 + 230 * 8, struct.pack('<QQ', s.at, s.at + 16)); return e
    def mem(s, b, n): u = s.l.u; p = 0x30010000; q = (p + b.size + 3 * G) & ~0xfff; u.mem_write(p - G, g + b.tobytes() + g); u.mem_write(q - G, g + bytes(n) + g); return p, q, s.env(q, n)
    def back(s, b, p, q, n): u = s.l.u; assert all(bytes(u.mem_read(x, G)) == g for x in (p - G, p + b.size, q - G, q + n)), 'wrote outside'; return np.frombuffer(bytes(u.mem_read(p, b.size)), np.uint8).copy()
    def fine(s, b, w, h, xs, ys, cs, lens, sky, order=(0, 1), room=None):
        n = (s.room if lens >= 0 else 0) if room is None else room; p, q, e = s.mem(b, n); c = lambda k, i: s.l.call(F + 'step', e, 0, k, i); r = s.l.call(F + 'start', e, 0, p, w, h, xs, ys, cs, lens & 0xffffffff, sky, 1 if n else 0); t = m = 0
        if r == 0:
            if lens >= 0: [c(0, i) for i in order]; t = c(1, 0); m = sum(c(2, i) for i in order) if t > 0 else 0
            if sky and t <= 0: [c(3, i) for i in order]
        d = [s.l.call(F + 'said', 0, 0, i) for i in range(3)]; c(9, 0); return s.back(b, p, q, n), r, t, m, d
    def glow(s, b, w, h, xs, ys, cs, c, W_, H_, room=None): n = w * h * c if room is None else room; p, q, e = s.mem(b, n); r = s.l.call(W, e, 0, p, w, h, xs, ys, cs, c, W_, H_, 1 if n else 0); return s.back(b, p, q, n), r


class Host:
    def __init__(s, tiles=None):
        s.t = tempfile.TemporaryDirectory(); d = Path(s.t.name); so = str(d / 'h.so'); [(d / f.name).write_text(f.read_text()) for f in (R / 'X96_507/native').glob('*.[ch]')]
        if tiles: c = (d / 'fin507.c').read_text(); c, k = re.subn(r'#define TW 512', '#define TW %d' % tiles[0], c); c, m = re.subn(r'#define TH 96', '#define TH %d' % tiles[1], c); assert k == m == 1; (d / 'fin507.c').write_text(c)
        subprocess.run(['clang', '-O2', '-ffast-math', '-shared', '-fPIC', '-o', so, str(d / 'fin507.c')], check=True); l = ctypes.CDLL(so); s.a, s.b, s.c, s.d = l[F + 'start'], l[F + 'step'], l[F + 'said'], l[W]; s.a.argtypes = [P, P, L] + [I] * 7 + [P]; s.b.argtypes = [P, P, I, I]; s.c.argtypes = [P, P, I]; s.d.argtypes = [P, P, L] + [I] * 8 + [P]
        s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.m.ctypes.data + G), ctypes.CFUNCTYPE(L, P, P)(lambda e, o: s.m.size - 2 * G); s.tab = (P * 233)(); s.tab[230], s.tab[231] = (ctypes.cast(f, P).value for f in s.f); s.e = P(ctypes.addressof(s.tab)); s.env = P(ctypes.addressof(s.e)); s.room = s.c(None, None, 3)
    def mem(s, b, n): k = np.full(G, 0xa5, np.uint8); s.m = np.zeros(n + 2 * G, np.uint8); s.m[:G] = s.m[-G:] = 0xa5; return np.concatenate([k, b.ravel(), k])
    def back(s, c): assert all((x == 0xa5).all() for x in (c[:G], c[-G:], s.m[:G], s.m[-G:])), 'wrote outside'; s.m = np.zeros(2 * G, np.uint8); return c[G:-G]
    def fine(s, b, w, h, xs, ys, cs, lens, sky, order=(0, 1), room=None):
        n = (s.room if lens >= 0 else 0) if room is None else room; v = s.mem(b, n); c = lambda k, i: s.b(s.env, None, k, i); r = s.a(s.env, None, v.ctypes.data + G, w, h, xs, ys, cs, lens, sky, 1 if n else None); t = m = 0
        def both(k):
            if order: return sum(c(k, i) for i in order)
            z = [0, 0]; q = threading.Thread(target=lambda: z.__setitem__(1, c(k, 1))); q.start(); z[0] = c(k, 0); q.join(); return sum(z)
        if r == 0:
            if lens >= 0: both(0); t = c(1, 0); m = both(2) if t > 0 else 0
            if sky and t <= 0: both(3)
        d = [s.c(None, None, i) for i in range(3)]; c(9, 0); return s.back(v), r, t, m, d
    def glow(s, b, w, h, xs, ys, cs, c, W_, H_, room=None): n = w * h * c if room is None else room; v = s.mem(b, n); r = s.d(s.env, None, v.ctypes.data + G, w, h, xs, ys, cs, c, W_, H_, 1 if n else None); return s.back(v), r


def run(e, a, lens, sky=0, gap=0, order=(0, 1)):
    h, w = a.shape[:2]; ys = 3 * w + gap; b = np.full((h, ys), 77, np.uint8); b[:, :3 * w] = a.reshape(h, -1); o, *r = e.fine(b, w, h, 3, ys, 1, lens, sky, order); o = o.reshape(h, ys); assert r[0] == 0, r; assert (o[:, 3 * w:] == 77).all(), 'wrote between the rows'; return o[:, :3 * w].reshape(a.shape).copy(), r
def soft(a, s):
    k = np.exp(-np.arange(-8, 9) ** 2 / (2 * s * s)); k /= k.sum(); p = np.pad(a.astype(np.float32), ((8, 8), (8, 8), (0, 0)), 'edge'); p = sum(v * p[i:p.shape[0] - 16 + i] for i, v in enumerate(k)); return sum(v * p[:, i:p.shape[1] - 16 + i] for i, v in enumerate(k))
def scene(w, h, blur=1.25, grain=.5):
    """walls of different brightness and colour with sharp edges, a sky with yellow clouds at the top, fine patterns, a calm part on the right; then the lens (blur) and grain"""
    n = 24; c = rng.uniform(30, 225, (h // (4 * n) + 1, w // (4 * n) + 1, 1)) * rng.uniform(.7, 1.1, (h // (4 * n) + 1, w // (4 * n) + 1, 3)); a = np.kron(c, np.ones((4 * n, 4 * n, 1)))[:h, :w].astype(np.float32); y, x = np.mgrid[:h, :w].astype(np.float32)
    a *= np.where((x > w * .3) & (x < w * .6) & (y > h * .5), 1 + .25 * np.sign(np.sin(x * .8 + y * .3)), 1)[..., None]; v = np.clip(150 + 110 * np.sin(x / 90) * np.cos(y / 70), 0, 252)[..., None]; q = 1 - np.array([0, .12, .3]) * np.clip((v - 120) / 130, 0, 1); a = np.where(y[..., None] < h * .25, v * q, a); a[:, int(w * .85):] = [120, 118, 110]
    return np.clip(np.rint(soft(a, blur) + rng.normal(0, grain, (h, w, 1))), 0, 255).astype(np.uint8)
lum = lambda a: a @ np.array([.2126, .7152, .0722])


if __name__ == '__main__':
    arm, host = Arm(sys.argv[1]), Host()
    for w, h, lens, sky, gap, order in (1024, 1024, 1, 0, 0, (0, 1)), (1024, 1031, 0, 100, 13, (1, 0)), (1311, 1030, 1, 70, 5, (0, 1)), (1100, 1201, 0, 0, 0, (1, 0)):
        s = scene(w, h); a, b = run(arm, s, lens, sky, gap, order), run(host, s, lens, sky, gap, order); d = np.abs(a[0].astype(int) - b[0]); ok('detail, ARM = C: %d x %d, %d mm, clouds %d %%, gap %d' % (w, h, (14, 85)[lens], sky, gap), d.max() <= 1 and (d > 0).mean() < .01 and abs(a[1][1] - b[1][1]) <= 2 and abs(a[1][2] - b[1][2]) <= .001 * b[1][2] + 16, 'strength %d / %d, %.3f %% of the values one apart, %.1f %% changed' % (a[1][1], b[1][1], 100 * (d > 0).mean(), 100 * (b[0] != s).any(2).mean()))
    for w, h, sky, gap in (640, 480, 100, 0), (4080 // 4, 767, 55, 9): s = scene(w, h); a, b = run(arm, s, -1, sky, gap), run(host, s, -1, sky, gap, (1, 0)); d = np.abs(a[0].astype(int) - b[0]); ok('clouds alone, ARM = C: %d x %d, %d %%' % (w, h, sky), d.max() <= 1 and (d > 0).mean() < .001 and a[1][3][2] == b[1][3][2] > 1000, '%d pixels' % a[1][3][2])

    # one picture, large enough for several tiles
    s = scene(3000, 2200); r, k = run(host, s, 1, 100)
    for t in (320, 64), (992, 131), (2048, 40): q, m = run(Host(t), s, 1, 100); d = np.abs(q.astype(int) - r); ok('tiles of %d x %d instead of 512 x 96: the same picture' % t, d.max() <= 1 and (d > 0).mean() < 1e-4 and abs(m[2] / k[2] - 1) < .2, '%d of %d values one apart' % ((d > 0).sum(), d.size))
    bad_ = 0
    for i in range(30): bad_ += not (run(host, s, 1, 100, order=None)[0] == r).all()
    ok('both halves at once, 30 times: always the same as one after the other', not bad_)
    q = run(host, s, 1)[0]; z = run(host, q, -1, 100)[0]; d = np.abs(z.astype(int) - r); ok('clouds together with the detail step = one after the other', d.max() <= 4 and (d > 1).mean() < 1e-3, 'at most %d apart, %.4f %% more than one (rounded twice)' % (d.max(), 100 * (d > 1).mean()))
    w, h = 3000, 2200; calm = np.s_[30:-30, int(w * .85) + 30:-30]; ok('a calm wall: not one pixel changes', (r[calm] == s[calm]).all())
    for gr in .8, 1.5, 3: z = np.clip(np.rint(128 + soft(rng.normal(0, gr, (1536, 2048, 1)), .7) * 2), 0, 255).astype(np.uint8).repeat(3, 2); o, k = run(host, z, 1); ok('nothing but grain (%.1f): it does not grow' % z[..., 1].std(), o[..., 1].std() < 1.03 * z[..., 1].std(), '%.3f -> %.3f' % (z[..., 1].std(), o[..., 1].std()))
    for lens in 0, 1:
        a = np.full((1400, 2000, 3), 60, np.float32); a[:, 1000:] = [170, 160, 140]; a[700:, :1000] = [30, 31, 33]; a = np.rint(soft(a, 1.25) + rng.normal(0, .3, (1400, 2000, 1))).astype(np.uint8); o, k = run(host, a, lens); e, f = (lum(x[200:500, 980:1020]).mean(0) for x in (a, o)); wid = lambda v: (v.max() - v.min()) / np.diff(v).max(); lo, hi = e[:8].mean(), e[-8:].mean()
        ok('%d mm: a soft edge gets steeper, no halo' % (14, 85)[lens], wid(f) < .85 * wid(e) and f.max() < hi + .02 * (hi - lo) and f.min() > lo - .02 * (hi - lo), 'over %.2f -> %.2f pixels, %.1f..%.1f -> %.1f..%.1f' % (wid(e), wid(f), e.min(), e.max(), f.min(), f.max()))
    d = np.abs(q.astype(float) - s).max(2) > 6; a, b = s[d].astype(float), q[d].astype(float); u = (a.min(1) > 40) & (b.max(1) < 250) & (b.min(1) > 40); c = np.abs((b[u, 0] + 14) / (b[u, 2] + 14) - (a[u, 0] + 14) / (a[u, 2] + 14)); ok('where it works the colours stay', c.mean() < .006, 'red / blue off by %.4f on average' % c.mean())
    # a saw tooth (every second row or column sticks out) must not grow: walls with vertical and horizontal edges, every second line of the edge moved by a third of a pixel, blurred by the lens as measured
    for lens in 0, 1:
        for axis in 0, 1:
            q = np.arange(2000)[None, :] + np.where(np.arange(1400) % 2, .17, -.17)[:, None]; v = np.zeros((1400, 2000), np.float32)
            for x0 in range(60, 1960, 60): v += (1 if x0 // 60 % 2 else -1) * 55 / (1 + np.exp(np.clip((x0 - q) / .8, -60, 60))).astype(np.float32)
            v = 90 + v - v.mean(); v = np.clip(v, 20, 220); v = v if axis == 0 else np.ascontiguousarray(np.pad(v, ((0, 600), (0, 0)), 'wrap')[:2000, :1400].T); a = np.rint(v + rng.normal(0, .25, v.shape)).astype(np.uint8)[..., None].repeat(3, 2)
            o, k = run(host, a, lens); f = lambda y: np.abs(sum(c * y[4 + i:y.shape[0] - 4 + i] for i, c in zip(range(-4, 5), (1, -8, 28, -56, 70, -56, 28, -8, 1)))) / 256; s0, s1 = (f(z[..., 1].astype(np.float32) if axis == 0 else z[..., 1].astype(np.float32).T) for z in (a, o)); m = s0 > np.quantile(s0, .97); g0, g1 = (np.abs(np.diff(z[..., 1].astype(np.float32), axis=1 - axis)) for z in (a, o))
            ok('%d mm, a saw tooth on %s edges does not grow, the edges get steeper' % ((14, 85)[lens], ('vertical', 'horizontal')[axis]), s1[m].mean() < 1.06 * s0[m].mean() and np.quantile(g1, .995) > 1.1 * np.quantile(g0, .995), 'saw tooth x%.2f, edges x%.2f, strength %d' % (s1[m].mean() / s0[m].mean(), np.quantile(g1, .995) / np.quantile(g0, .995), k[1]))
    x = scene(1600, 1200, .35, .2); o, k = run(host, x, 1); ok('a photo that is sharp already: nothing is done', k[1] == 0 and (o == x).all(), 'sharpness %d' % k[3][1])

    # clouds: every colour there is, as one picture
    v = np.arange(1 << 24, dtype=np.uint32); A = np.stack([v >> 16, v >> 8 & 255, v & 255], 1).astype(np.uint8).reshape(4096, 4096, 3); o, k = run(host, A, -1, 100); q = o.reshape(256, 256, 256, 3).astype(np.int16)
    st = [int(np.abs(np.diff(q, axis=i)).max()) for i in range(3)]; ok('no borders: colours one level apart stay close, all 16.7 million', max(st) <= 6, 'at most %d, %d, %d levels (one more red, green, blue)' % tuple(st))
    W3 = np.array([.2126, .7152, .0722], np.float32); f = A.astype(np.float32); b = o.astype(np.float32); Y = f @ W3; D = np.abs(b - f).max(2); r_, g_, b_ = f[..., 0], f[..., 1], f[..., 2]; e = g_ - .52 * r_ - .48 * b_; hi, lo = f.max(2), f.min(2); most = np.maximum(4 + .12 * (Y - 150), 4)
    ok('brightness stays, for every colour', np.abs(b @ W3 - Y).max() < 1.2, 'off by at most %.2f' % np.abs(b @ W3 - Y).max())
    for n, m in ('darker than 150', Y < 149.9), ('skin and everything redder (hue under 27)', (r_ >= g_) & (g_ >= b_) & (g_ - b_ < .45 * (r_ - b_))), ('blue without green on top', (b_ >= r_) & (e <= 0)), ('strong colours', hi - lo > .5 * hi + 1), ('leaves, copper roofs, yellow paint', (e > 2.25 * most) | (g_ - r_ > 24.5)): ok('stay: ' + n, D[m].max() <= 1, '%d colours' % m.sum())
    m = (Y > 235) & (e > 8) & (e < most) & (r_ - b_ > 25) & (hi - lo < .28 * hi) & (g_ <= r_); c = lambda a: (a[..., 0] - a[..., 2])[m].mean(); h = lambda a: np.median(60 * ((a[..., 1] - a[..., 2]) / np.maximum(a[..., 0] - a[..., 2], 1))[m]); x = b[..., 1] - .52 * b[..., 0] - .48 * b[..., 2]; ok('yellow close to white: less of it, warmer, not greenish', c(b) < .65 * c(f) and h(b) < 40 < h(f) and x[m].mean() < .2 * e[m].mean(), 'hue %.0f -> %.0f, colour %.0f -> %.0f, green on top %.1f -> %.1f' % (h(f), h(b), c(f), c(b), e[m].mean(), x[m].mean()))
    o5 = run(host, A, -1, 50)[0]; d5 = (o5[..., 2][m].astype(float) - b_[m]).mean() / (b[..., 2][m] - b_[m]).mean(); ok('half the strength: about half of it', .4 < d5 < .62, '%.2f' % d5); s = A[::7, ::11].copy(); a, c = run(arm, s, -1, 100)[0], run(host, s, -1, 100)[0]; d = np.abs(a.astype(int) - c); ok('ARM = C over all colours', d.max() <= 1 and (d > 0).mean() < 1e-3, '%d of %d values one apart' % ((d > 0).sum(), d.size)); del A, f, b, Y, D, q, o, o5, e, hi, lo, most, x, m

    # the glow map
    for w, h, c, xs, gap, W_, H_ in (512, 384, 1, 1, 0, 8192, 6144), (512, 384, 3, 3, 7, 4096, 3072), (510, 383, 3, 4, 0, 4096, 3064), (1024, 768, 1, 1, 64, 8192, 6144):
        m = soft(rng.uniform(-900, 1100, (h, w, c)), 3).clip(0, 255).astype(np.uint8); ys = w * xs + gap; b = np.full((h, ys), 77, np.uint8); u = b[:, :w * xs].reshape(h, w, xs).copy(); u[..., :c] = m; b[:, :w * xs] = u.reshape(h, -1); (o, r), (q, t) = arm.glow(b, w, h, xs, ys, 1, c, W_, H_), host.glow(b, w, h, xs, ys, 1, c, W_, H_); d = np.abs(o.astype(int) - q); z = o.reshape(h, ys); n = z[:, :w * xs].reshape(h, w, xs)
        ok('glow map, ARM = C: %d x %d x %d, step %d, gap %d, picture %d x %d' % (w, h, c, xs, gap, W_, H_), d.max() <= 1 and (d > 0).mean() < .002 and abs(r - t) < 20 and r > .3 * w * h and (z[:, w * xs:] == 77).all() and (n[..., c:] == 77).all(), '%.0f %% moved' % (100 * r / w / h))
    e = np.full(4096, 9, np.uint8); f = lambda *a, room=None, x=host: x.fine(e, *a, room=room)[1]; q = lambda *a, room=None, x=host: x.glow(e, *a, room=room)[1]; one = dict(w=4000, h=3000)
    for x in host, arm:
        n = 'C' if x is host else 'ARM'
        ok('%s refuses: planes, four bytes, rows too short, too small, too wide, another lens, nothing to do, too little room, none' % n, [f(4000, 3000, 1, 4000, 12000000, 1, 0, x=x), f(4000, 3000, 4, 16000, 1, 1, 0, x=x), f(4000, 3000, 3, 11999, 1, 1, 0, x=x), f(1000, 3000, 3, 3000, 1, 1, 0, x=x), f(9000, 6000, 3, 27000, 1, 1, 0, x=x), f(4000, 3000, 3, 12000, 1, 2, 0, x=x), f(4000, 3000, 3, 12000, 1, -1, 0, x=x), f(4000, 3000, 3, 12000, 1, 1, 0, room=host.room - 1, x=x), f(4000, 3000, 3, 12000, 1, 1, 0, room=0, x=x)] == [1] * 7 + [2, 2])
        ok('%s, glow map, refuses: another picture, another shape, no map, too little room' % n, [q(2048, 1536, 1, 2048, 1, 1, 8160, 6144, x=x), q(2048, 1200, 1, 2048, 1, 1, 8192, 6144, x=x), q(0, 0, 1, 0, 1, 1, 8192, 6144, x=x), q(512, 384, 1, 512, 1, 1, 8192, 6144, room=512 * 384 - 1, x=x), q(512, 384, 1, 512, 1, 2, 8192, 6144, x=x)] == [-1, -1, -1, -2, -1])
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
