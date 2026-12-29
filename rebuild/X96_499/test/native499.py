#!/usr/bin/env python3
"""The fast 14 mm stripe fix (ARM code of libx96str498.so, in unicorn) against 289: every pixel of whole 50 MP frames must be the same.
The frame lies alone in its memory, nothing before and nothing behind it, as on the phone: one byte read or written outside stops the test. (498 had memory around it here, so its reading past the end was not noticed.)

Usage: python3 -B native499.py libx96str498.so libx96cfa187.so [photo.jpg ...]      (libx96cfa187.so out of the APK = 289 as it runs on the phone; photos 8192 x 6144)
Needs numpy, unicorn, clang (289 as plain C from archive/, for most frames), OpenCV for photos."""
import ctypes, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc
W, H, A = 8192, 6144, 0x70000000; rng = np.random.default_rng(498); bad = 0


def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)
def arm(l, name, f, rs=2 * W, w=W, h=H):
    n = f.nbytes; assert n % 4096 == 0
    if not getattr(l, 'alone', 0): l.u.mem_map(A, n); l.alone = n
    l.u.mem_write(A, f.tobytes()); r = l.call(name, 0, 0, A, w, h, rs & (1 << 64) - 1); return r, np.frombuffer(bytes(l.u.mem_read(A, n)), np.uint16).reshape(H, W)
def plain(f): o = f.copy(); return C.combined289(o.ctypes.data_as(ctypes.c_void_p), W, H, 2 * W, -1), o


# ---- frames
def raw(light, stripes=(0, 0), noise=1.):
    """light above black, 0 .. 959, per pixel -> what the sensor writes; stripes: how far the two columns / rows of a cell are apart, slowly changing over the frame"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); s = 1 + (np.where(x.astype(int) & 1, 1, -1) * stripes[0] * np.cos(x / 1700 + y / 2300) + np.where(y.astype(int) & 1, 1, -1) * stripes[1] * np.sin(x / 2100 - y / 1500)); v = light * s
    return np.clip(np.rint(64 + v + noise * np.sqrt(np.maximum(v, 0) * .25 + 2) * rng.standard_normal((H, W), np.float32)), 0, 1023).astype(np.uint16)
def smooth(k): q = rng.random((H // k + 3, W // k + 3)).astype(np.float32); return np.kron(q, np.ones((k, k), np.float32))[:H, :W]
def photo(p):
    import cv2
    a = cv2.imread(p, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION); assert a.shape == (H, W, 3), a.shape; l = (a.astype(np.float32) / 255) ** 2.2; b, g, r = l[..., 0] * .55, l[..., 1], l[..., 2] * .5; o = g; o[0::4, 0::4] = r[0::4, 0::4]
    for i in (0, 1):
        for j in (0, 1): o[i::4, j::4] = r[i::4, j::4]; o[2 + i::4, 2 + j::4] = b[2 + i::4, 2 + j::4]
    return o


def frames(photos):
    for i, p in enumerate(photos):
        l = photo(p)
        for ev, st in ((900, (.012, .009)), (120, (.02, .01))) if i == 0 else ((400, (.01, -.012)),): yield 'photo %d as RAW, brightness %d, stripes %.1f / %.1f %%' % (i + 1, ev, st[0] * 100, st[1] * 100), raw(l * ev, st)
    yield 'plain areas of 512 pixels, strong stripes', raw(20 + 600 * smooth(512), (.05, .04)); yield 'plain areas of 64 pixels', raw(5 + 300 * smooth(64), (.02, .02))
    yield 'nearly black', raw(3 + 6 * smooth(700), (.2, .2)); yield 'only columns', raw(100 + 100 * smooth(900), (.02, 0), .3); yield 'no noise, no stripes', raw(np.full((H, W), 200, np.float32), (0, 0), 0)
    yield 'near white', raw(860 + 110 * smooth(300), (.03, .03)); yield 'all black', np.full((H, W), 64, np.uint16); yield 'all white', np.full((H, W), 1023, np.uint16)
    yield 'any number', rng.integers(0, 65536, (H, W), np.uint16); yield '0 .. 1100', rng.integers(0, 1100, (H, W), np.uint16); yield '60 .. 80', rng.integers(60, 80, (H, W), np.uint16)
    a = raw(150 + 200 * smooth(400), (.03, .03)); m = rng.random((H, W)) < .1; a[m] = rng.integers(0, 65536, int(m.sum()), np.uint16); yield 'a scene with 10 % wrong pixels', a
    a = raw(150 + 200 * smooth(400), (.06, .06)); a[1100:, 1500:] = 64; yield 'little to measure (one corner)', a
    a = raw(250 + 200 * smooth(200), (.17, .16), .5); yield 'stripes at the limit of what is corrected', a


if __name__ == '__main__':
    new, old = Lib(sys.argv[1]), Lib(sys.argv[2]); t = tempfile.mkdtemp(); subprocess.run(['clang', '-O2', '-shared', '-fPIC', '-w', str(R.parent / 'archive/rebuild/X96_282-290/X96_289/local289.c'), '-o', t + '/289.so'], check=True); C = ctypes.CDLL(t + '/289.so'); seen = set()
    for i, (what, f) in enumerate(frames(sys.argv[3:])):
        r, want = plain(f); r2, got = arm(new, 'Java_X96Str498_z', f); same = np.array_equal(want, got); d = (got != f).mean(); seen.add(r); ok(what, r == r2 and same, 'result %d / %d, %.0f %% of the pixels changed%s' % (r, r2, d * 100, '' if same else ', DIFFERENT at %d' % (want != got).sum()))
        if i in (0, 3): r3, o3 = arm(old, 'Java_X96Cfa187_z', f, -2 * W); ok('   the same frame by the phone\'s own old code', r3 == r and np.array_equal(o3, want), str(r3))
    f = raw(np.full((H, W), 200, np.float32), (.02, .02)); ok('other sizes are refused', all(arm(new, 'Java_X96Str498_z', f, *a)[0] == -1 for a in ((2 * W + 64,), (-2 * W,), (2 * W, W, H - 16), (2 * W, H, W))) and new.call('Java_X96Str498_z', 0, 0, 0, W, H, 2 * W) == -1)
    ok('all kinds of answers came up', {0, 15, 255} <= seen, str(sorted(seen))); print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bad)
