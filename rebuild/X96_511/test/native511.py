#!/usr/bin/env python3
"""The finished ARM code of libx96big511.so (unicorn) and the same source built for this machine, on made-up pictures.   Needs numpy, clang, unicorn.   python3 -B native511.py libx96big511.so
ARM = plain C (35 and 85 mm, odd sizes, a row as long as at 200 MP, gaps between rows, halves in any order); other sizes of the tiles: the same picture, so no seams; both halves at once, 30 times: the same;
calm walls and mere grain stay; weak textures and soft edges get steeper without a halo; a saw tooth does not grow; colours stay; nothing written outside picture and room; what is refused"""
import ctypes, re, struct, subprocess, sys, tempfile, threading
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc; F, G = 'Java_X96Big511_', 4096; rng = np.random.default_rng(511); bad = 0; P, I, L = ctypes.c_void_p, ctypes.c_int, ctypes.c_longlong; g = bytes([0xa5]) * G
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more != '' and ': ' + str(more) or ''), flush=True)


class Arm:
    def __init__(s, so): s.l = lib481.Lib(so); s.at = 0x60000100; s.room = s.l.call(F + 'said', 0, 0, 3)
    def env(s, q, n):          # a table with GetDirectBufferAddress (230) and ...Capacity (231): movz / movk x0, value; ret. New code goes to a new place, the emulator keeps old code
        e = 0x20001000; c = lambda v: struct.pack('<III', 0xD2800000 | (v & 0xffff) << 5, 0xF2A00000 | (v >> 16 & 0xffff) << 5, 0xD65F03C0); u = s.l.u; u.mem_write(e, struct.pack('<Q', e + 64)); s.at += 32; assert s.at < 0x60000fe0; u.mem_write(s.at, c(q) + bytes(4) + c(n)); u.mem_write(e + 64 + 230 * 8, struct.pack('<QQ', s.at, s.at + 16)); return e
    def mem(s, b, n): u = s.l.u; p = 0x30010000; q = (p + b.size + 3 * G) & ~0xfff; u.mem_write(p - G, g + b.tobytes() + g); u.mem_write(q - G, g + bytes(n) + g); return p, q, s.env(q, n)
    def back(s, b, p, q, n): u = s.l.u; assert all(bytes(u.mem_read(x, G)) == g for x in (p - G, p + b.size, q - G, q + n)), 'wrote outside'; return np.frombuffer(bytes(u.mem_read(p, b.size)), np.uint8).copy()
    def fine(s, b, w, h, xs, ys, cs, lens, order=(0, 1), room=None):
        n = s.room if room is None else room; p, q, e = s.mem(b, n); c = lambda k, i: s.l.call(F + 'step', e, 0, k, i); r = s.l.call(F + 'start', e, 0, p, w, h, xs, ys, cs, lens & 0xffffffff, 1 if n else 0); t = m = 0
        if r == 0: [c(0, i) for i in order]; t = c(1, 0); m = sum(c(2, i) for i in order) if t > 0 else 0
        d = [s.l.call(F + 'said', 0, 0, i) for i in range(2)]; c(9, 0); return s.back(b, p, q, n), r, t, m, d


class Host:
    def __init__(s, tiles=None):
        s.t = tempfile.TemporaryDirectory(); d = Path(s.t.name); so = str(d / 'h.so'); [(d / f.name).write_text(f.read_text()) for f in (R / 'X96_511/native').glob('*.[ch]')]
        if tiles: c = (d / 'big511.c').read_text(); c, k = re.subn(r'#define TW 512', '#define TW %d' % tiles[0], c); c, m = re.subn(r'#define TH 96', '#define TH %d' % tiles[1], c); assert k == m == 1; (d / 'big511.c').write_text(c)
        subprocess.run(['clang', '-O2', '-ffast-math', '-shared', '-fPIC', '-o', so, str(d / 'big511.c')], check=True); l = ctypes.CDLL(so); s.a, s.b, s.c = l[F + 'start'], l[F + 'step'], l[F + 'said']; s.a.argtypes = [P, P, L] + [I] * 6 + [P]; s.b.argtypes = [P, P, I, I]; s.c.argtypes = [P, P, I]
        s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.m.ctypes.data + G), ctypes.CFUNCTYPE(L, P, P)(lambda e, o: s.m.size - 2 * G); s.tab = (P * 233)(); s.tab[230], s.tab[231] = (ctypes.cast(f, P).value for f in s.f); s.e = P(ctypes.addressof(s.tab)); s.env = P(ctypes.addressof(s.e)); s.room = s.c(None, None, 3)
    def mem(s, b, n): k = np.full(G, 0xa5, np.uint8); s.m = np.zeros(n + 2 * G, np.uint8); s.m[:G] = s.m[-G:] = 0xa5; return np.concatenate([k, b.ravel(), k])
    def back(s, c): assert all((x == 0xa5).all() for x in (c[:G], c[-G:], s.m[:G], s.m[-G:])), 'wrote outside'; s.m = np.zeros(2 * G, np.uint8); return c[G:-G]
    def fine(s, b, w, h, xs, ys, cs, lens, order=(0, 1), room=None):
        n = s.room if room is None else room; v = s.mem(b, n); c = lambda k, i: s.b(s.env, None, k, i); r = s.a(s.env, None, v.ctypes.data + G, w, h, xs, ys, cs, lens, 1 if n else None); t = m = 0
        def both(k):
            if order: return sum(c(k, i) for i in order)
            z = [0, 0]; q = threading.Thread(target=lambda: z.__setitem__(1, c(k, 1))); q.start(); z[0] = c(k, 0); q.join(); return sum(z)
        if r == 0: both(0); t = c(1, 0); m = both(2) if t > 0 else 0
        d = [s.c(None, None, i) for i in range(2)]; c(9, 0); return s.back(v), r, t, m, d


def run(e, a, lens, gap=0, order=(0, 1)):
    h, w = a.shape[:2]; ys = 3 * w + gap; b = np.full((h, ys), 77, np.uint8); b[:, :3 * w] = a.reshape(h, -1); o, *r = e.fine(b, w, h, 3, ys, 1, lens, order); o = o.reshape(h, ys); assert r[0] == 0, r; assert (o[:, 3 * w:] == 77).all(), 'wrote between the rows'; return o[:, :3 * w].reshape(a.shape).copy(), r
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
    for w, h, lens, gap, order in (1024, 1024, 1, 0, (0, 1)), (1024, 1031, 0, 13, (1, 0)), (1311, 1030, 1, 5, (0, 1)), (1100, 1201, 0, 0, (1, 0)), (16320, 1024, 0, 0, (0, 1)):
        s = scene(w, h); a, b = run(arm, s, lens, gap, order), run(host, s, lens, gap, order); d = np.abs(a[0].astype(int) - b[0])
        ok('ARM = C: %d x %d, %d mm, gap %d' % (w, h, (35, 85)[lens], gap), d.max() <= 1 and (d > 0).mean() < .01 and abs(a[1][1] - b[1][1]) <= 2 and abs(a[1][2] - b[1][2]) <= .001 * b[1][2] + 16, 'strength %d / %d, %.3f %% of the values one apart, %.1f %% changed' % (a[1][1], b[1][1], 100 * (d > 0).mean(), 100 * (b[0] != s).any(2).mean()))

    # one picture, large enough for several tiles
    s = scene(3000, 2200); r, k = run(host, s, 0)
    for t in (320, 64), (992, 131), (2048, 40): q, m = run(Host(t), s, 0); d = np.abs(q.astype(int) - r); ok('tiles of %d x %d instead of 512 x 96: the same picture' % t, d.max() <= 1 and (d > 0).mean() < 1e-4 and abs(m[2] / k[2] - 1) < .2, '%d of %d values one apart' % ((d > 0).sum(), d.size))
    bad_ = 0
    for i in range(30): bad_ += not (run(host, s, 0, order=None)[0] == r).all()
    ok('both halves at once, 30 times: always the same as one after the other', not bad_)
    w, h = 3000, 2200; calm = np.s_[30:-30, int(w * .85) + 30:-30]; e = lum(r[calm].astype(float)).std() / lum(s[calm].astype(float)).std(); ok('a calm wall with its grain: the grain hardly grows', e < 1.06, 'x %.3f' % e)
    for gr in .8, 1.5, 3:
        for lens in 0, 1: z = np.clip(np.rint(128 + soft(rng.normal(0, gr, (1536, 2048, 1)), .7) * 2), 0, 255).astype(np.uint8).repeat(3, 2); o, k = run(host, z, lens); ok('%d mm, nothing but grain (%.1f): it hardly grows' % ((35, 85)[lens], z[..., 1].std()), o[..., 1].std() < 1.06 * z[..., 1].std(), '%.3f -> %.3f' % (z[..., 1].std(), o[..., 1].std()))
    for lens in 0, 1:
        a = np.full((1400, 2000, 3), 60, np.float32); a[:, 1000:] = [170, 160, 140]; a[700:, :1000] = [30, 31, 33]; a = np.rint(soft(a, 1.25) + rng.normal(0, .3, (1400, 2000, 1))).astype(np.uint8); o, k = run(host, a, lens); e, f = (lum(x[200:600, 980:1020].mean(0)) for x in (a, o)); lo, hi = lum(np.array([60, 60, 60])), lum(np.array([170, 160, 140])); wid = lambda v: np.interp(lo + .9 * (hi - lo), v, np.arange(40)) - np.interp(lo + .1 * (hi - lo), v, np.arange(40))
        ok('%d mm: a soft edge gets steeper, no halo' % (35, 85)[lens], wid(f) < .85 * wid(e) and f.max() < hi + .02 * (hi - lo) and f.min() > lo - .02 * (hi - lo), 'over %.2f -> %.2f pixels, %.1f..%.1f -> %.1f..%.1f' % (wid(e), wid(f), e.min(), e.max(), f.min(), f.max()))
        # a weak texture (bricks, metal), irregular, 3 levels, on a grey wall with a strong edge beside it; and the same photo with a lot of grain
        for grain, least, most in (.35, 1.3, 2), (1.7, .97, 1.15):
            t = soft(rng.normal(0, 1, (1400, 2000, 1)), 1.2)[..., 0]; t *= 3 / t.std(); x = np.arange(2000)[None]; a = np.repeat((120 + t * (x > 1200))[..., None], 3, 2); a[:, :600] = 40; a = np.rint(np.clip(soft(a, .7) + soft(rng.normal(0, 2 * grain, (1400, 2000, 1)), .5), 0, 255)).astype(np.uint8); o, k = run(host, a, lens)
            r_ = np.hypot(*np.meshgrid(np.fft.fftfreq(512), np.fft.fftfreq(512))); z = [np.sqrt((np.abs(np.fft.fft2(v[300:812, 1300:1812, 1].astype(float) - v[300:812, 1300:1812, 1].mean())) ** 2)[(r_ > .125) & (r_ < .25)].sum()) / 512 ** 2 for v in (a, o)]
            ok('%d mm: a weak texture %s' % ((35, 85)[lens], 'gets stronger' if grain < 1 else 'full of grain hardly changes'), least * z[0] < z[1] < most * z[0], '%.2f -> %.2f levels at 4 to 8 pixels a wave, grain %.2f, strength %d' % (z[0], z[1], k[3][0] / 100, k[1]))
    q = r; d = np.abs(q.astype(float) - s).max(2) > 6; a, b = s[d].astype(float), q[d].astype(float); u = (a.min(1) > 40) & (b.max(1) < 250) & (b.min(1) > 40); c = np.abs((b[u, 0] + 14) / (b[u, 2] + 14) - (a[u, 0] + 14) / (a[u, 2] + 14)); ok('where it works the colours stay', c.mean() < .006, 'red / blue off by %.4f on average' % c.mean())
    # a saw tooth (every second row or column sticks out) must not grow: walls with vertical and horizontal edges, every second line of the edge moved by a third of a pixel, blurred by the lens as measured
    for lens in 0, 1:
        for axis in 0, 1:
            q = np.arange(2000)[None, :] + np.where(np.arange(1400) % 2, .17, -.17)[:, None]; v = np.zeros((1400, 2000), np.float32)
            for x0 in range(60, 1960, 60): v += (1 if x0 // 60 % 2 else -1) * 55 / (1 + np.exp(np.clip((x0 - q) / .8, -60, 60))).astype(np.float32)
            v = 90 + v - v.mean(); v = np.clip(v, 20, 220); v = v if axis == 0 else np.ascontiguousarray(np.pad(v, ((0, 600), (0, 0)), 'wrap')[:2000, :1400].T); a = np.rint(v + rng.normal(0, .25, v.shape)).astype(np.uint8)[..., None].repeat(3, 2)
            o, k = run(host, a, lens); f = lambda y: np.abs(sum(c * y[4 + i:y.shape[0] - 4 + i] for i, c in zip(range(-4, 5), (1, -8, 28, -56, 70, -56, 28, -8, 1)))) / 256; s0, s1 = (f(z[..., 1].astype(np.float32) if axis == 0 else z[..., 1].astype(np.float32).T) for z in (a, o)); m = s0 > np.quantile(s0, .97); g0, g1 = (np.abs(np.diff(z[..., 1].astype(np.float32), axis=1 - axis)) for z in (a, o))
            ok('%d mm, a saw tooth on %s edges does not grow, the edges get steeper' % ((35, 85)[lens], ('vertical', 'horizontal')[axis]), s1[m].mean() < 1.06 * s0[m].mean() and np.quantile(g1, .995) > 1.1 * np.quantile(g0, .995), 'saw tooth x%.2f, edges x%.2f, strength %d' % (s1[m].mean() / s0[m].mean(), np.quantile(g1, .995) / np.quantile(g0, .995), k[1]))
    x = scene(1600, 1200, .35, .2); o, k = run(host, x, 0); ok('a photo that is sharp already: nothing is done', k[1] == 0 and (o == x).all(), 'sharpness %d' % k[3][1])
    e = np.full(4096, 9, np.uint8); f = lambda *a, room=None, x=host: x.fine(e, *a, room=room)[1]
    for x in host, arm:
        ok('%s refuses: planes, four bytes, rows too short, too small, too wide, another lens (2, -1), too little room, none' % ('C' if x is host else 'ARM'), [f(4000, 3000, 1, 4000, 12000000, 1, x=x), f(4000, 3000, 4, 16000, 1, 1, x=x), f(4000, 3000, 3, 11999, 1, 1, x=x), f(1000, 3000, 3, 3000, 1, 1, x=x), f(17000, 6000, 3, 51000, 1, 1, x=x), f(4000, 3000, 3, 12000, 1, 2, x=x), f(4000, 3000, 3, 12000, 1, -1, x=x), f(4000, 3000, 3, 12000, 1, 1, room=host.room - 1, x=x), f(4000, 3000, 3, 12000, 1, 1, room=0, x=x)] == [1] * 7 + [2, 2])
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
