#!/usr/bin/env python3
"""Runs the finished ARM code of libx96fin497.so (unicorn) on made-up pictures whose right answer is known. Needs numpy.

Usage: python3 -B native497.py libx96fin497.so

14 mm        1 the lens correction alone against an exact calculation (cubic, vivo's calibration)   2 a scene with edges, drawn by the lens as daylight and lamps make it, red and blue shifted by a known amount in all but the
             finest detail: the shift is found, the colour edges go, green is not touched by it   3 nothing to measure: nothing moves   4 the two halves in any order   5 gaps between rows, memory round the picture, what is refused
warm light   6 a wall lit by a warm lamp, burnt in the middle: gets the tone of its surroundings   7 yellow, red, grey and blue things stay   8 any picture: green only goes down, red only up, blue stays, nothing under 212 changes
             9 RGBA and planes give the same, odd sizes, gaps, memory round the picture, what is refused"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib


def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u                             # knows the dot product instructions
lib481.Uc = _uc
A, UW, WARM, GUARD = 0x30000000, 'Java_X96Uw497_', 'Java_X96Glow497_warm', 4096; rng = np.random.default_rng(497); bad = 0


def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)


# ---- memory: the picture with a guard before and behind it
def put(l, b): g = bytes([0xa5]) * GUARD; l.u.mem_write(A - 0 + 0x10000 - GUARD, g + bytes(b) + g); return 0x10000 + A
def got(l, n):
    p = A + 0x10000; g = bytes([0xa5]) * GUARD; assert bytes(l.u.mem_read(p - GUARD, GUARD)) == g and bytes(l.u.mem_read(p + n, GUARD)) == g, 'wrote outside the picture'
    return np.frombuffer(bytes(l.u.mem_read(p, n)), np.uint8)
def uw(l, a, steps=(0, 1, 2, 3, 4), order=(0, 1), gap=0):
    """-> picture, 1 if colours were moved, what it says"""
    h, w = a.shape[:2]; ys = 3 * w + gap; b = np.full((h, ys), 0x5a, np.uint8); b[:, :3 * w] = a.reshape(h, 3 * w); p = put(l, b.tobytes()); assert l.call(UW + 'start', 0, 0, p, w, h, 3, ys, 1) == 0; moved = 0
    for k in steps:
        if k == 2 and not moved: continue
        r = [l.call(UW + 'step', 0, 0, k, i) for i in (order if k % 2 == 0 else (0,))]
        if k == 1: moved = r[0]
        if k == 4: assert sum(r) == h, r
    o = got(l, b.size).reshape(h, ys); assert (o[:, 3 * w:] == 0x5a).all(), 'wrote between the rows'; return o[:, :3 * w].reshape(a.shape), moved, [l.call(UW + 'said', 0, 0, i) for i in range(5)]
def warm(l, a, gap=0, form='rgb'):
    h, w = a.shape[:2]
    if form == 'planes': b = np.concatenate([a[..., i] for i in range(3)]); xs, ys, cs = 1, w, w * h
    else: n = 4 if form == 'rgba' else 3; b = np.full((h, w * n + gap), 0x5a, np.uint8); q = np.full((h, w, n), 77, np.uint8); q[..., :3] = a; b[:, :w * n] = q.reshape(h, -1); xs, ys, cs = n, w * n + gap, 1
    p = put(l, b.tobytes()); r = l.call(WARM, 0, 0, p, w, h, xs, ys, cs); o = got(l, b.size)
    if form == 'planes': return np.stack(list(o.reshape(3, h, w)), 2), r
    o = o.reshape(h, ys); assert (o[:, w * xs:] == 0x5a).all(), 'wrote between the rows'; o = o[:, :w * xs].reshape(h, w, xs); assert xs == 3 or (o[..., 3] == 77).all(), 'alpha'; return o[..., :3], r


# ---- the lens
K1, K2, P1, P2, K5, K6 = -0.051307, 0.015171, 0.000123, 0.000357, -0.023536, 0.014256
def geo(w, h): s = w / 4096; return 1698.182744 * s, 1696.500137 * s, 2042.360233 * s, 1548.313918 * s - (w * 3 / 4 - h) * .5
def camera(x, y, g):
    """corrected pixel -> where it lies in the camera's picture"""
    fx, fy, cx, cy = g; x = (x - cx) / fx; y = (y - cy) / fy; r = x * x + y * y; m = (1 + r * (K1 + K2 * r)) / (1 + r * r * (K5 + K6 * r)); return cx + (x * m + 2 * P1 * x * y + P2 * (r + 2 * x * x)) * fx, cy + (y * m + P1 * (r + 2 * y * y) + 2 * P2 * x * y) * fy
def cubic(f, a=-.5): d = 1 + f, f, 1 - f, 2 - f; return [((a * d[0] - 5 * a) * d[0] + 8 * a) * d[0] - 4 * a, ((a + 2) * d[1] - (a + 3)) * d[1] ** 2 + 1, ((a + 2) * d[2] - (a + 3)) * d[2] ** 2 + 1, ((a * d[3] - 5 * a) * d[3] + 8 * a) * d[3] - 4 * a]
def fetch(p, x, y):
    """one plane at any place, cubic, edges go on"""
    h, w = p.shape; x0, y0 = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32); wx, wy = cubic((x - x0).astype(np.float32)), cubic((y - y0).astype(np.float32)); o = np.zeros(x.shape, np.float32)
    for j in range(4):
        q = np.clip(y0 + j - 1, 0, h - 1); r = np.zeros_like(o)
        for i in range(4): r += wx[i] * p[q, np.clip(x0 + i - 1, 0, w - 1)]
        o += wy[j] * r
    return o
def grid(w, h): return np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
def soft(p, s):
    k = np.exp(-.5 * (np.arange(-int(4 * s) - 1, int(4 * s) + 2) / s) ** 2); k = (k / k.sum()).astype(np.float32); n = len(k) // 2
    for ax in (0, 1): q = np.pad(p, [(n, n) if i == ax else (0, 0) for i in (0, 1)], 'edge'); m = p.shape[ax]; p = sum(c * (q[i:i + m] if ax == 0 else q[:, i:i + m]) for i, c in enumerate(k))
    return p
def scene(w, h, s):
    """edges in all directions, large and small, plain areas between them; s: pixels per pixel of a 12 MP photo"""
    def field(z): f = np.fft.rfft2(rng.normal(0, 1, (h, w))); a, b = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]; q = np.fft.irfft2(f * np.exp(-2 * np.pi ** 2 * z * z * (a * a + b * b)), (h, w)); return (q / q.std()).astype(np.float32)
    t = 70 + 90 * (np.abs(field(9 * s)) > .35) + 25 * (field(22 * s) > .5); return soft(t.astype(np.float32), .55 * s) + 1.5 * field(1.1)
AT = np.array([0, .12, .25, .38, .5, .62, .74, .86, .98, 1.1]); RED = np.array([0, .54, .72, .77, .95, 1.36, 2.12, 2.79, 2.88, 2.49]); BLUE = np.array([0, -.26, .14, .98, 1.57, 1.67, 1.51, 1.42, 1.91, 2.70])   # daylight, px of a 50 MP photo
def drawn(green, a, b, colour=(1, 1), noise=0):
    """what GCam makes of the lens' picture: red and blue a * table + b * distance further out, only what is coarser than 3 px (50 MP) shows it"""
    h, w = green.shape; k = w / 8192; fx, fy, cx, cy = geo(w, h); X, Y = grid(w, h); x, y = X - np.float32(cx), Y - np.float32(cy); r = np.hypot(x, y) + 1e-6; low = soft(green, 3 * k); o = []
    for c, t in ((0, RED), (1, BLUE)): d = ((a * np.interp(r / (w / 2), AT, t) + b * r / (w / 2)) * k / r).astype(np.float32); raw = fetch(green, X - x * d, Y - y * d); o.append(colour[c] * (green - low + soft(raw, 3 * k)))
    q = np.stack([o[0], green, o[1]], 2); return np.clip(q + (rng.normal(0, noise, q.shape) if noise else 0) + .5, 0, 255).astype(np.uint8)
def rims(a, w):
    """what in red / blue is not simply a multiple of green"""
    m = slice(16, -16); f = [soft(a[..., c].astype(np.float32), w // 4096)[m, m] for c in range(3)]; g = f[1] - f[1].mean(); o = []
    for q in (f[0], f[2]): q = q - q.mean(); q = q - (q * g).sum() / (g * g).sum() * g; o.append(float(np.sqrt((q * q).mean())))
    return o


def lens(l):
    H = 1024
    for w in (4096, 8192):
        n = '%d MP' % (12 if w == 4096 else 50); a = np.clip(np.stack([scene(w, H, w / 4096) for _ in range(3)], 2) + rng.normal(0, 9, (H, w, 3)), 0, 255).astype(np.uint8); g = geo(w, H); X, Y = grid(w, H); x, y = camera(X.astype(np.float64), Y.astype(np.float64), g)
        inside = (y >= 1) & (y <= H - 3); assert x.min() > 2 and x.max() < w - 7 and inside.mean() > .99; o, _, _ = uw(l, a, steps=(3, 4)); q = np.stack([fetch(a[..., c].astype(np.float32), x, y) for c in range(3)], 2); d = np.abs(np.clip(np.floor(q + .5), 0, 255) - o)[inside]; ok('1 %s: lens correction as calculated' % n, d.max() <= 2 and (d > 1).mean() < 1e-4, 'at most %d levels off, %.1f %% of the values exact' % (d.max(), 100 * (d == 0).mean()))
        o2, _, _ = uw(l, a, steps=(3, 4), order=(1, 0), gap=64); ok('4 %s: the other half first, gaps between the rows: the same' % n, (o == o2).all()); f = np.full_like(a, 0) + np.arange(3, dtype=np.uint8) * 90 + 37; o, _, _ = uw(l, f, steps=(3, 4)); ok('1 %s: a plain area stays exactly what it is' % n, (o == f).all())
        s = scene(w, H, w / 4096); clean = np.clip(np.stack([s, s, s], 2) + .5, 0, 255).astype(np.uint8); ref, mv, said = uw(l, clean); ok('3 %s: no shift in the picture: found under 0.1 px' % n, max(map(abs, said[1:])) < 10, str([x / 100 for x in said[1:]]))
        for what, p, q, col, noise in (('daylight', 1, 0, (1, 1), 1), ('lamps', .4, .15, (1.25, .6), 2), ('blue sky, more noise', 1.1, -.2, (.8, 1.2), 4)):
            a = drawn(s, p, q, col, noise); o, mv, said = uw(l, a); plain, _, _ = uw(l, a, steps=(3, 4)); v = [int(round(108 * (p * np.interp(r, AT, t) + q * r))) for r in (.75, 1) for t in (RED, BLUE)]; i, j = rims(plain, w), rims(o, w); e = [abs(x - y) for x, y in zip(said[1:], v)]
            base = rims(uw(l, np.clip(np.stack([s * col[0], s, s * col[1]], 2) + rng.normal(0, noise, (H, w, 3)) + .5, 0, 255).astype(np.uint8), steps=(3, 4))[0], w); left = [max(0, y ** 2 - z ** 2) ** .5 / max(1e-3, x ** 2 - z ** 2) ** .5 for x, y, z in zip(i, j, base)]
            ok('2 %s, %s: colour edges gone' % (n, what), mv == 1 and max(e) <= 35 and max(left) < .4 and (o[..., 1] == plain[..., 1]).all(), 'shift made / found (1/100 px, red and blue at 0.75 and 1): %s / %s; rims left of what was there: red %.0f %%, blue %.0f %%' % (v, said[1:], 100 * left[0], 100 * left[1]))
        o2, _, _ = uw(l, a, order=(1, 0), gap=192); ok('4 %s: everything with the other half first, gaps between the rows: the same' % n, (o == o2).all())
        for what, a in (('grey', np.full((H, w, 3), 120, np.uint8)), ('noise', np.clip(rng.normal(60, 12, (H, w, 3)), 0, 255).astype(np.uint8)), ('burnt out', np.clip(clean.astype(int) + 140, 0, 255).astype(np.uint8)), ('black', np.zeros((H, w, 3), np.uint8))):
            o, mv, said = uw(l, a); p, _, _ = uw(l, a, steps=(3, 4)); d = np.abs(o.astype(int) - p); ok('3 %s, %s: nothing to measure, nothing moves' % (n, what), d.max() == 0, '%d places' % said[0])
    p = put(l, bytes(64)); R = [(0, 4096, 1024, 3, 12288, 1), (p, 4080, 3072, 3, 12240, 1), (p, 4096, 3073, 3, 12288, 1), (p, 4096, 1022, 3, 12288, 1), (p, 4096, 512, 3, 12288, 1), (p, 4096, 3072, 4, 16384, 1), (p, 4096, 3072, 3, 12287, 1), (p, 8192, 6148, 3, 24576, 1), (p, 4096, 3072, 1, 12288, 4096), (p, 6144, 4096, 3, 18432, 1), (p, 8192, 6144, 3, 40000, 1)]
    ok('5 refused: no picture, unknown sizes and layouts', all(l.call(UW + 'start', 0, 0, *r) < 0 for r in R), '%d kinds' % len(R)); ok('5 taken: 50 and 12 MP, also 16:9', all(l.call(UW + 'start', 0, 0, p, w, h, 3, 3 * w, 1) == 0 for w, h in ((8192, 6144), (4096, 3072), (8192, 4608), (4096, 2304))))


# ---- warm light
def tone(a): a = a.astype(float); m = np.maximum(a[..., 0], a[..., 1]); return (a[..., 1] - a[..., 2]) / np.maximum(m - a[..., 2], 1)
def wall(w, h, colour, top, noise=.7, n=1):
    """a wall in the light of one lamp: brightest in the middle, up to `top` times white; each colour is cut at 255 on its own"""
    y, x = np.mgrid[0:h, 0:w]; r = np.hypot(x - w / 2, y - h / 2) / min(w, h); k = top * np.exp(-(r / .23) ** 2) + .12; a = k[..., None] * np.array(colour) * 255; v = np.minimum(a, 255 * (1 - np.exp(-a / 255 * 6)) ** .5); return np.clip(v + rng.normal(0, noise, a.shape), 0, 255).astype(np.uint8)


def light(l):
    for what, c, w, h in (('wall lamp', (1, .92, .74), 1024, 768), ('salt lamp', (1, .76, .42), 800, 1000), ('bulb', (1, .86, .62), 4352, 512)):
        a = wall(w, h, c, 1.13); o, n = warm(l, a); t = (c[1] - c[2]) / (c[0] - c[2]); b = (a[..., 0] >= 240) & (a[..., 0].astype(int) - a[..., 2] > 14); i, j = tone(a)[b], tone(o)[b]; top = i >= np.quantile(i, .8); lost = np.median(i[top]), np.median(j[top])
        ok('6 %s: the burnt middle gets the tone of the light' % what, n > 0 and abs(lost[1] - t) < .06 and lost[0] - t > .12, 'light %.2f, middle before %.2f, after %.2f, %d pixels' % (t, lost[0], lost[1], n))
        if w < 2000:
            for f in ('rgba', 'planes'): q, m = warm(l, a, form=f); ok('9 %s as %s: the same' % (what, f), (q == o).all() and m == n)
            q, m = warm(l, a, gap=37); ok('9 %s with gaps between the rows: the same' % what, (q == o).all() and m == n)
    w, h = 512, 512; y, x = np.mgrid[0:h, 0:w]; ball = np.clip(1.35 - np.hypot(x - 256, y - 256) / 190, 0, 1.3)[..., None]
    for what, c, back in (('a red ball', (1, .2, .15), 90), ('a white cup', (1, .99, .97), 60), ('a blue lamp', (.55, .75, 1), 20), ('a green leaf', (.75, 1, .35), 60)):
        a = np.clip(ball * np.array(c) * 235 + (ball == 0) * back + rng.normal(0, 1, (h, w, 3)), 0, 255).astype(np.uint8); o, n = warm(l, a); d = np.abs(o.astype(int) - a).max(2); ok('7 %s stays' % what, (d > 6).mean() < 2e-4, '%d pixels change, most %d levels' % (n, d.max()))
    a = np.clip(ball * np.array((1, .9, .25)) * 235 + (ball == 0) * 90 + rng.normal(0, 1, (h, w, 3)), 0, 255).astype(np.uint8); o, n = warm(l, a); b = a[..., 0] >= 254; i, j = np.median(tone(a)[b]), np.median(tone(o)[b]); ok('7 a lemon stays as yellow as it is where it is not burnt (%.2f)' % (.65 / .75), abs(j - .65 / .75) < .03, 'burnt part before %.2f, after %.2f' % (i, j))
    good = []; most = 0
    for i in range(12):
        w, h = int(rng.integers(256, 700)), int(rng.integers(256, 700)); z = int(rng.integers(3, 60)); f = rng.integers(0, 256, (h // z + 2, w // z + 2, 3)); warmish = np.sort(f, 2)[..., ::-1]; f = np.where(rng.random(f.shape[:2])[..., None] < .7, warmish, f)
        a = np.clip(np.repeat(np.repeat(f, z, 0), z, 1)[:h, :w] + rng.normal(0, 2, (h, w, 3)), 0, 255).astype(np.uint8); o, n = warm(l, a); d = o.astype(int) - a; good.append((d[..., 1] <= 0).all() and (d[..., 0] >= 0).all() and (d[..., 2] == 0).all() and not d[a[..., :2].max(2) <= 212].any() and n == (d != 0).any(2).sum()); most = max(most, n / (w * h))
    ok('8 random pictures, odd sizes: green only down, red only up, blue never, nothing under 212', all(good), '%d pictures, up to %.1f %% changed' % (len(good), 100 * most)); a = np.full((256, 256, 3), 200, np.uint8); ok('8 nothing near white: not one pixel', warm(l, a)[1] == 0 and (warm(l, a)[0] == a).all())
    p = put(l, bytes(64)); R = [(0, 512, 512, 3, 1536, 1), (p, 200, 512, 3, 600, 1), (p, 512, 200, 3, 1536, 1), (p, 9000, 512, 3, 27000, 1), (p, 512, 512, 2, 1024, 1), (p, 512, 512, 3, 1535, 1), (p, 512, 512, 3, 1536, 512), (p, 512, 512, 3, 1536, 0)]; ok('9 refused: no picture, unknown sizes and layouts', all(l.call(WARM, 0, 0, *r) == -1 for r in R), '%d kinds' % len(R))


if __name__ == '__main__': l = Lib(sys.argv[1]); light(l); lens(l); print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
