#!/usr/bin/env python3
"""Runs the finished ARM code (unicorn): libtbin.so of 495 and of 496, and libx96soft496.so.

Usage: python3 -B native496.py OLD/libtbin.so NEW/libtbin.so libx96soft496.so

1 libtbin.so without the new bit: byte for byte the old picture and numbers, for every p, with and without defringe and tint.   2 with it: the same without the stretch.
3 the soft end, for every p from 152 to 239: where no colour is over p, byte for byte the old picture; above it: nothing brighter than before, nothing darker than GCam made it, brighter never comes out darker (greys, and colours of one kind),
  nothing but 255 becomes 255, colours keep their proportions, the numbers of the log.   4 sizes, gaps at the end of a row, colours in planes, RGBA, what is refused."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
from lib481 import Lib, T
A, TOP, LEAVE = 0x10000000, 'Java_X96Soft496_top', 0x200
rng = np.random.default_rng(496); bad = 0


def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)


def y(l, a, s):
    """TemporalBinning$N.y(picture, strength) -> picture, return value, N.h, N.t"""
    h, w = a.shape[:2]; l.u.mem_write(A, a.tobytes()); r = l.call(T + 'y', 0, 0, A, w, h, 3, 3 * w, 1, 3, s); return np.frombuffer(bytes(l.u.mem_read(A, a.size)), np.uint8).reshape(a.shape), r, l.call(T + 'h', 0, 0), l.call(T + 't', 0, 0)


def top(l, b, w, h, xs, ys, cs, p): l.u.mem_write(A, bytes(b)); r = l.call(TOP, 0, 0, A, w, h, xs, ys, cs, p); return np.frombuffer(bytes(l.u.mem_read(A, len(b))), np.uint8), r
def rgb(l, a, p): h, w = a.shape[:2]; o, r = top(l, a.tobytes(), w, h, 3, 3 * w, 1, p); return o.reshape(a.shape), r
def luma(a): a = a.astype(int); return (77 * a[..., 0] + 150 * a[..., 1] + 29 * a[..., 2] + 128) >> 8


def picture(p, n=96):
    """every kind of colour; what the code samples (every 4th pixel and row) is p in more than 99.9 %, a few brighter"""
    a = rng.integers(0, 256, (n, n, 3), np.uint8); k = rng.integers(0, 3, (n, n)); g = rng.integers(0, 256, (n, n)); a[k == 0] = g[k == 0, None]              # a third greys
    m = k == 1; f = rng.uniform(.25, 1, (n, n, 3)); a[m] = np.clip(rng.integers(100, 256, (n, n))[m, None] * f[m], 0, 255).astype(np.uint8)                    # a third of one kind of colour each
    s = np.full((n // 4, n // 4), p, np.uint8); s[:2] = p // 2; a[::4, ::4] = s[..., None]; return a


def main():
    old, new, soft = (Lib(p) for p in sys.argv[1:4])
    # 1, 2
    same, left, told = [], [], []
    for p in list(range(0, 256, 5)) + [150, 151, 152, 153, 239, 240, 241]:
        a = picture(p)
        for s in (0, 2) + ((256, 258, 3) if p % 25 == 0 else ()):
            o, n, b = y(old, a, s), y(new, a, s), y(new, a, s | LEAVE); same.append((o[0] == n[0]).all() and o[1:] == n[1:])
            q = o[2] // 1000; told.append(b[2] == 1000 * q and b[1] == o[1] and b[3] == o[3]); c = y(old, b[0], 0) if s < 256 else None
            left.append((s & 255 or (b[0] == a).all() or s >= 256) and (c is None or (c[0] == o[0]).all() and c[2] == o[2]))     # what was left out, done afterwards by the old library, gives the old picture
    ok('libtbin without the bit: picture, count, p99.9, tint as in 495', all(same), '%d pictures' % len(same)); ok('with the bit: only the stretch is missing', all(left)); ok('with the bit: it tells p99.9, count and tint', all(told))

    # 3
    G = np.arange(256, dtype=np.uint8); low, up, fall, white, prop, log, edge, worst = [], [], [], [], [], [], [], 0
    for p in range(152, 240):
        a = picture(p); o, r0, h0, _ = y(old, a, 0); assert h0 // 1000 == p; n, r = rgb(soft, a, p); m = a.max(2); d = (o == n).all(2)
        low.append(bool(d[m <= p].all())); up.append(bool((n <= o.astype(int) + 1).all() and (n >= a).all())); log.append(r == h0 % 1000)
        i = np.repeat(G[None], 32, 0); i = np.repeat(i[..., None], 3, 2); g, _ = rgb(soft, i, p); f = g[0, :, 0].astype(int); fall.append(bool((np.diff(f) >= 0).all() and (g == g[:1]).all()))
        white.append(f[255] == 255 and int((f >= 255).sum()))
        for c in ((255, 199, 115), (255, 140, 30), (180, 230, 255), (255, 80, 60), (250, 255, 170)):        # lamps and other strong colours, from dark to full
            v = np.clip(np.arange(256)[:, None] * np.array(c) / 255 + .5, 0, 255).astype(np.uint8); z, _ = rgb(soft, np.repeat(v[None], 32, 0), p); z = z[0].astype(int); fall.append(bool((np.diff(z, axis=0) >= -1).all() and (np.diff(z.max(1)) >= 0).all()))
            k = z.max(1) > 60; q = np.abs(z[k] / z[k].max(1, keepdims=True) - v[k] / v[k].max(1, keepdims=True).astype(float)).max(); worst = max(worst, q)
    ok('up to p: the old picture, byte for byte', all(low), '88 values of p'); ok('above it: never brighter than before (but for 1 level of rounding), never darker than GCam made it', all(up)); ok('brighter never comes out darker (greys, five colours)', all(fall))
    ok('only the very top becomes white', all(0 < w <= 2 for w in white), 'levels that become 255: %d to %d of the 256 (495: all from about 228 on)' % (min(white), max(white))); ok('colours keep their proportions', worst < .012, 'off by %.4f at most (rounding)' % worst); ok('new p99.9 in the log as before', all(log))
    for p in (165, 205, 226, 238):
        i = np.repeat(np.repeat(G[None], 32, 0)[..., None], 3, 2); f = rgb(soft, i, p)[0][0, :, 0]; L = np.array([[(240, 187, 108)] * 32] * 32, np.uint8); print('      p %d: 200 215 228 240 246 252 255 -> %s; lamp 240 187 108 -> %s' % (p, f[[200, 215, 228, 240, 246, 252, 255]].tolist(), rgb(soft, L, p)[0][0, 0].tolist()))

    # 4
    good = []
    for w, h in ((32, 32), (33, 40), (47, 32), (48, 33), (63, 64), (100, 37), (257, 32)):
        a = rng.integers(90, 256, (h, w, 3), np.uint8); want, r = rgb(soft, a, 205); pad = 3 * w + 29; b = np.full((h, pad), 77, np.uint8); b[:, :3 * w] = a.reshape(h, -1); o, _ = top(soft, b.tobytes(), w, h, 3, pad, 1, 205); o = o.reshape(h, pad); good.append((o[:, :3 * w].reshape(a.shape) == want).all() and (o[:, 3 * w:] == 77).all())
        o, _ = top(soft, a.transpose(2, 0, 1).tobytes(), w, h, 1, w, w * h, 205); good.append((o.reshape(3, h, w).transpose(1, 2, 0) == want).all())                                              # planes: the plain code
        b = np.dstack([a, np.full((h, w), 9, np.uint8)]); o, _ = top(soft, b.tobytes(), w, h, 4, 4 * w, 1, 205); o = o.reshape(b.shape); good.append((o[..., :3] == want).all() and (o[..., 3] == 9).all())
    ok('sizes, gaps, planes, RGBA: the same picture from both ways through the code', all(good), '%d cases' % len(good))
    a = rng.integers(0, 256, (40, 40, 3), np.uint8); no = []
    for k in ((40, 40, 3, 120, 1, 151), (40, 40, 3, 120, 1, 240), (31, 40, 3, 120, 1, 205), (40, 31, 3, 120, 1, 205), (40, 40, 2, 120, 1, 205), (40, 40, 3, 119, 1, 205), (40, 40, 3, 120, 0, 205), (40000, 40, 3, 120000, 1, 205), (40, 40, 3, 120, 2, 205)): o, r = top(soft, a.tobytes(), *k); no.append(r == -1 and (o == a.ravel()).all())
    no.append(soft.call(TOP, 0, 0, 0, 40, 40, 3, 120, 1, 205) == -1); ok('refused, picture untouched', all(no), '%d cases' % len(no)); sys.exit(bad)


if __name__ == '__main__': main()
