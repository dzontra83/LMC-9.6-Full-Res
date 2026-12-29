"""The finished ARM code of libx96dark029.so (unicorn) and the same source built for this machine, on made-up night pictures. Needs numpy, clang, unicorn.   python3 -B native029.py libx96dark029.so
ARM = plain C, sizes, RGB and RGBA, gaps between rows, halves in any order, nothing written outside picture and room; spots of grain go, edges, lights, bright places and dark places without grain stay"""
import ctypes, struct, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc; N, G = 'Java_X96Dark029_', 4096; rng = np.random.default_rng(29); bad = 0
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + str(more)), flush=True)
size = lambda h: 1024 * (h // 8) * 32
class Arm:
    def __init__(s, so): s.l = lib481.Lib(so); s.at = 0x60000100
    def run(s, b, w, h, xs, ys, cs, order=(0, 1), room=None):
        u, l, p = s.l.u, s.l, 0x30010000; g = bytes([0xa5]) * G; q = (p + b.size + 3 * G) & ~0xfff; n = size(h) if room is None else room; u.mem_write(p - G, g + b.tobytes() + g); u.mem_write(q - G, g + bytes(n) + g)
        # env: a table with GetDirectBufferAddress (230) and ...Capacity (231): movz / movk x0, value; ret
        e = 0x20001000; c = lambda v: struct.pack('<III', 0xD2800000 | (v & 0xffff) << 5, 0xF2A00000 | (v >> 16 & 0xffff) << 5, 0xD65F03C0); u.mem_write(e, struct.pack('<Q', e + 64)); s.at += 32; u.mem_write(s.at, c(q) + bytes(4) + c(n)); u.mem_write(e + 64 + 230 * 8, struct.pack('<QQ', s.at, s.at + 16))                # a new place each time: the emulator keeps code it has seen
        r = l.call(N + 'start', e, 0, p, w, h, xs, ys, cs, 1); k = [sum(l.call(N + 'step', e, 0, i, o) for o in order) for i in range(8)] if r == 0 else []; l.call(N + 'step', e, 0, 9, 0)
        assert all(bytes(u.mem_read(x, G)) == g for x in (p - G, p + b.size, q - G, q + n)), 'wrote outside'; return np.frombuffer(bytes(u.mem_read(p, b.size)), np.uint8).copy(), r, k
class Host:
    def __init__(s):
        s.t = tempfile.TemporaryDirectory(); so = s.t.name + '/h.so'; subprocess.run(['clang', '-O2', '-ffast-math', '-shared', '-fPIC', '-o', so, str(Path(__file__).resolve().parents[1] / 'native/dark029.c')], check=True); l = ctypes.CDLL(so); P, I = ctypes.c_void_p, ctypes.c_int
        s.a, s.b = l[N + 'start'], l[N + 'step']; s.a.argtypes = [P, P, ctypes.c_longlong, I, I, I, I, I, P]; s.b.argtypes = [P, P, I, I]; s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.m.ctypes.data + G), ctypes.CFUNCTYPE(ctypes.c_longlong, P, P)(lambda e, o: s.m.size - 2 * G)
        s.tab = (P * 233)(); s.tab[230], s.tab[231] = (ctypes.cast(f, P).value for f in s.f); s.e = P(ctypes.addressof(s.tab)); s.env = P(ctypes.addressof(s.e))
    def run(s, b, w, h, xs, ys, cs, order=(0, 1), room=None):
        g = np.full(G, 0xa5, np.uint8); c = np.concatenate([g, b.ravel(), g]); s.m = np.zeros((size(h) if room is None else room) + 2 * G, np.uint8); s.m[:G] = s.m[-G:] = 0xa5
        r = s.a(s.env, None, c.ctypes.data + G, w, h, xs, ys, cs, P1); k = [sum(s.b(s.env, None, i, o) for o in order) for i in range(8)] if r == 0 else []; s.b(s.env, None, 9, 0); assert all((x == 0xa5).all() for x in (c[:G], c[-G:], s.m[:G], s.m[-G:])), 'wrote outside'; return c[G:-G], r, k
P1 = ctypes.c_void_p(1)
def go(e, a, xs=3, gap=0, order=(0, 1)):
    h, w = a.shape[:2]; ys = w * xs + gap; b = np.full((h, ys), 77, np.uint8); b[:, :w * xs].reshape(h, w, xs)[..., :3] = a; c, r, k = e.run(b, w, h, xs, ys, 1, order); c = c.reshape(h, ys); u = c[:, :w * xs].reshape(h, w, xs); assert r == 0 and (c[:, w * xs:] == 77).all() and (xs == 3 or (u[..., 3] == 77).all()); return u[..., :3], k
def night(w, h, grain=6., level=None):
    """black on the left, a wall at 6, one at 14, a bright one at 90; lights; the grain is a little wider than a pixel, cut off below black"""
    y, x = np.mgrid[:h, :w]; g = np.choose(np.minimum(4 * x // w, 3), [.2, 6, 14, 90]).astype(np.float32) if level is None else np.full((h, w), level, np.float32); r = rng.normal(0, 1, (h, w)); r = r + .6 * np.roll(r, 1, 0) + .6 * np.roll(r, 1, 1); s = rng.normal(0, 1, (h // 16 + 1, w // 16 + 1)).repeat(16, 0).repeat(16, 1)[:h, :w]
    a = np.clip(np.rint((g + grain * .7 * r + .15 * grain * s)[..., None] * np.array([.8, 1, 1.1])), 0, 255).astype(np.uint8)
    if level is None: L = [(40 + 97 * i % (h - 80), 30 + 61 * i % (w // 2 - 60)) for i in range(40)]; [a.__setitem__((slice(p, p + 5), slice(q, q + 5)), 160) for p, q in L]; return a, L
    return a


if __name__ == '__main__':
    arm, host = Arm(sys.argv[1]), Host()
    for w, h, xs, gap, order in (1024, 768, 3, 0, (0, 1)), (1024, 768, 4, 0, (1, 0)), (1023, 777, 3, 13, (1, 0)), (1038, 1290, 3, 5, (0, 1)), (131, 135, 3, 0, (0, 1)):
        s, _ = night(w, h); a, b = go(arm, s, xs, gap, order), go(host, s, xs, gap, order); d = np.abs(a[0].astype(int) - b[0]); ok('ARM = C, %d x %d, step %d, gap %d' % (w, h, xs, gap), d.max() <= 1 and (d > 0).mean() < .002 and all(abs(p - q) <= 1 + .001 * q for p, q in zip(a[1], b[1])), '%.3f %% of the values one level apart, %s pixels' % (100 * (d > 0).mean(), a[1][7]))
    ok('refused: too small, too wide, planes, rows too short, room too small', [host.run(np.zeros(16, np.uint8), *q)[1] for q in ((100, 4000, 3, 300, 1), (9000, 6000, 3, 27000, 1), (4000, 3000, 1, 4000, 12000000), (4000, 3000, 3, 100, 1))] == [1] * 4 and host.run(np.zeros(16, np.uint8), 4000, 3000, 3, 12000, 1, room=1000)[1] == 2)
    w, h = 2048, 1536; s, L = night(w, h); r, k = go(host, s); q = go(host, s, order=(1, 0))[0]; f = lambda a, c: a[100:-100, c * w // 4 + 60:(c + 1) * w // 4 - 60].astype(float); ok('halves in any order: the same', (q == r).all())
    m = np.ones((h, w), bool); [m.__setitem__((slice(p - 12, p + 18), slice(q - 12, q + 18)), False) for p, q in L]; g = lambda a, c: f(a, c)[m[100:-100, c * w // 4 + 60:(c + 1) * w // 4 - 60]]
    ok('black: spots of grain gone, brightness stays', g(r, 0).std() < .25 * g(s, 0).std() and abs(g(r, 0).mean() - g(s, 0).mean()) < .25, 'grain %.2f -> %.2f, mean %.2f -> %.2f' % (g(s, 0).std(), g(r, 0).std(), g(s, 0).mean(), g(r, 0).mean()))
    ok('wall at 6: the same', g(r, 1).std() < .45 * g(s, 1).std() and abs(g(r, 1).mean() - g(s, 1).mean()) < .3, 'grain %.2f -> %.2f, mean %.2f -> %.2f' % (g(s, 1).std(), g(r, 1).std(), g(s, 1).mean(), g(r, 1).mean()))
    ok('bright wall: not one pixel changes, wall at 14: next to none', np.array_equal(f(r, 3), f(s, 3)) and (f(r, 2) != f(s, 2)).mean() < .01, '%.2f %%' % (100 * (f(r, 2) != f(s, 2)).mean())); ok('the 40 lights stay', all((r[p:p + 5, q:q + 5] == 160).all() for p, q in L), min(float(r[p:p + 5, q:q + 5].mean()) for p, q in L))
    e = r[100:-100, w // 4 - 60:w // 4 + 60, 1].mean(0); ok('the edge between black and the wall stays where it is', e[:44].max() < e[-44:].min() and (np.diff(np.convolve(e, np.ones(9) / 9, 'valid')) > -.25).all(), '%.1f to %.1f' % (e[:44].mean(), e[-44:].mean()))
    for lv in .5, 3, 7: z = night(1024, 768, .8, lv); t, _ = go(host, z); ok('dark at %.1f with little grain (a good photo): %s' % (lv, 'nearly' if lv < 1 else 'not touched'), np.abs(t.astype(int) - z).max() <= (6 if lv < 1 else 1) and (t != z).mean() < (.7 if lv < 1 else .02), '%.1f %% of the values change' % (100 * (t != z).mean()))
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
