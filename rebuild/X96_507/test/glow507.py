#!/usr/bin/env python3
"""The glow map of a UHDR photo against the picture: lamps all over a made-up 14 mm picture, the map GCam would make of it. The picture goes through the ARM code of X96_497 (the correction the phone uses), the map through
X96_507: every lamp of the map has to lie on its lamp in the picture. (That the ARM code of 507 does the same as this one, and everything else about the map: native507.py.)   Needs numpy, opencv, unicorn.
Usage: clang -O3 -ffast-math -shared -fPIC -o HOST.so ../native/fin507.c; python3 -B glow507.py libx96fin497.so HOST.so"""
import sys
from pathlib import Path
import numpy as np, cv2
T = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(T / 'X96_481/test'), str(T / 'X96_507/test')]
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib as Arm
from lib507 import Lib as Host
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc
A = 0x30010000; bad = 0; rng = np.random.default_rng(507)
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)
def arm_uw(so, a):
    l = Arm(so); h, w = a.shape[:2]; l.u.mem_write(A, a.tobytes()); N = 'Java_X96Uw497_'; assert l.call(N + 'start', 0, 0, A, w, h, 3, 3 * w, 1) == 0; moved = 0
    for k in range(5):
        if k == 2 and not moved: continue
        r = [l.call(N + 'step', 0, 0, k, i) for i in ((0, 1) if k % 2 == 0 else (0,))]; moved = r[0] if k == 1 else moved
    assert sum(r) == h; return np.frombuffer(bytes(l.u.mem_read(A, a.size)), np.uint8).reshape(a.shape)


if __name__ == '__main__':
    uw, host = sys.argv[1:3]; H = Host(host)
    for W, h, mw, mh in (4096, 3072, 1024, 768), (4096, 3072, 2048, 1536), (4096, 2304, 1024, 576), (4096, 3064, 1024, 766):
        a = np.full((h, W, 3), 12, np.uint8); P = []
        for y in range(90, h - 60, 260):
            for x in range(90, W - 60, 260): P.append((x + rng.uniform(-30, 30), y + rng.uniform(-30, 30)))
        g = np.zeros((h, W), np.float32)
        for x, y in P: x0, y0 = int(x), int(y); yy, xx = np.mgrid[y0 - 40:y0 + 41, x0 - 40:x0 + 41]; g[y0 - 40:y0 + 41, x0 - 40:x0 + 41] = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 200)
        a[...] = (12 + 240 * g[..., None]).round().astype(np.uint8); m = np.clip(cv2.resize(255 * g, (mw, mh), interpolation=cv2.INTER_AREA) + .5, 0, 255).astype(np.uint8); o = arm_uw(uw, a); q = m.copy(); r = H.glow(q, W, h); assert r > 0, r
        up = cv2.resize(q.astype(np.float32), (W, h), interpolation=cv2.INTER_LINEAR); old = cv2.resize(m.astype(np.float32), (W, h), interpolation=cv2.INTER_LINEAR)
        n, lab, st, cen = cv2.connectedComponentsWithStats((o[..., 1] > 70).astype(np.uint8)); E, B = [], []
        for i in range(1, n):
            x0, y0, w0, h0, _ = st[i]
            if x0 < 45 or y0 < 45 or x0 + w0 > W - 45 or y0 + h0 > h - 45: continue
            s = np.s_[y0 - 25:y0 + h0 + 25, x0 - 25:x0 + w0 + 25]; yy, xx = np.mgrid[s]
            def centre(p): p = np.maximum(p.astype(np.float32) - 25, 0); t = p.sum(); return ((p * xx).sum() / t, (p * yy).sum() / t) if t > 0 else (np.nan, np.nan)
            c, d = centre(o[s][..., 1]), centre(up[s]); E.append(np.hypot(c[0] - d[0], c[1] - d[1])); B.append(old[s].max() < 60)
        ok('lamps, picture %dx%d, map %dx%d' % (W, h, mw, mh), max(E) < 1.2 and len(E) > 60, '%d lamps, off by at most %.2f px, half of them under %.2f; without 507 %d of them had no glow' % (len(E), max(E), np.median(E), sum(B)))
    print('all right' if not bad else '%d WRONG' % bad); sys.exit(bad > 0)
