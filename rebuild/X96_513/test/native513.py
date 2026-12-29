#!/usr/bin/env python3
"""cell513.c, built for this machine and as the finished ARM library (unicorn), on made-up raw frames.   Needs numpy, gcc, unicorn.   python3 -B native513.py libx96cell513.so
Every value of one colour in cells of 4 x 4, one lens over 2 x 2 pixels, whose pixels get up to 20 % more or less light and, out of focus, see the scene shifted; grain of light. Right means: the colours in order (R G / G B), as bright as before, no trace of
the cells in calm places, blurred ones included; edges and fine lines where they were; a full place stays full; the same whatever the threads; the same on ARM; nothing written outside the frame"""
import ctypes, struct, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test')); bad = 0; WB = (2.05, 1.8); rng = np.random.default_rng(513)
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more != '' and ': ' + str(more) or ''), flush=True)
t = tempfile.TemporaryDirectory(); subprocess.run(['gcc', '-O3', '-ffast-math', '-fPIC', '-shared', '-Wall', '-Wno-misleading-indentation', '-o', t.name + '/h.so', str(Path(__file__).parent / 'host513.c'), '-lpthread'], check=True); L = ctypes.CDLL(t.name + '/h.so')
P, I, J, F = ctypes.c_void_p, ctypes.c_int, ctypes.c_long, ctypes.c_float; L.x_need.restype = J; L.x_set.argtypes = [P, J, I, I, P, J, I, F, F]


def sort(f, wb=WB, threads=3, gap=0):
    h, w = f.shape; rs = 2 * w + gap; b = np.full(4096 + rs * h + 4096, 0xa5, np.uint8); v = b[4096:-4096].reshape(h, rs); v[:, :2 * w] = f.astype('<u2').view(np.uint8).reshape(h, 2 * w); n = L.x_need(w, h, threads); room = np.full(n + 8192, 0xa5, np.uint8)
    r = L.x_set(b.ctypes.data + 4096, rs, w, h, room.ctypes.data + 4096, n, threads, *wb); assert r == 0; o = L.x_step(0, 0, 0); L.x_all(threads); assert (b[:4096] == 0xa5).all() and (b[-4096:] == 0xa5).all() and (v[:, 2 * w:] == 0xa5).all() and (room[:4096] == 0xa5).all() and (room[-4096:] == 0xa5).all(), 'wrote outside'
    return v[:, :2 * w].copy().view('<u2').reshape(h, w), o


def colours(h, w, cell): y, x = np.mgrid[:h, :w]; return (y // cell & 1) + (x // cell & 1)
def raw(rgb, blur=0, gain=.0, grain=1., full=1023):
    """rgb: light, h x w x 3, 0..1, one value for each pixel -> what the sensor gives. blur: the pixels behind one lens see the scene so many pixels apart"""
    h, w, _ = rgb.shape; s = rgb * np.array([1 / WB[0], 1, 1 / WB[1]]) * 959; a = np.zeros((h, w)); c = colours(h, w, 4)
    for j in range(2):
        for i in range(2):
            z = np.roll(s, (blur * (1 - 2 * j), blur * (1 - 2 * i)), (0, 1)); l = (z[0::2, 0::2] + z[1::2, 0::2] + z[0::2, 1::2] + z[1::2, 1::2]) / 4; k = c[j::2, i::2]; a[j::2, i::2] = np.take_along_axis(l, k[..., None], 2)[..., 0] * (1 + gain * ((1, -1)[j] * .6 + (1, -1)[i] * .4))
    if grain: a = a + rng.normal(size=a.shape) * np.sqrt(np.maximum(a, 0) * .45 + 3) * grain
    return np.clip(np.rint(a + 64), 0, full).astype(np.uint16)
def want(rgb, sm=True):
    h, w, _ = rgb.shape; s = rgb * np.array([1 / WB[0], 1, 1 / WB[1]]) * 959
    if sm: p = np.pad(s, ((1, 1), (1, 1), (0, 0)), 'edge'); s = sum(p[1 + j:h + 1 + j, 1 + i:w + 1 + i] * (2 - abs(j)) * (2 - abs(i)) for j in (-1, 0, 1) for i in (-1, 0, 1)) / 16      # what a lens over 2 x 2 pixels can tell
    return np.take_along_axis(s, colours(h, w, 1)[..., None], 2)[..., 0]
def scene(h, w):
    y, x = np.mgrid[:h, :w].astype(float); a = np.stack([.35 + .2 * np.sin(x / 211) * np.cos(y / 170), .3 + .2 * np.cos(x / 190 + 1), .25 + .15 * np.sin(y / 230 + 2)], -1)
    q = (x > w * .5) & (y < h * .5); a[q] *= (1 + .5 * np.sign(np.sin((x * np.cos(.4) + y * np.sin(.4)) * 2 * np.pi / 26.3)))[q][:, None] * .8                                     # bars, period 26.3
    d = np.hypot(x - w * .25, y - h * .75); a[d < h * .15] = (.75, .1, .08); a[(d > h * .16) & (d < h * .17)] = .9; a[(np.abs(y - h * .8 - (x - w * .7) * .3) < 3) & (x > w * .55)] = .05; return np.clip(a, 0, 1)
def soft(a, s=1.6): k = np.exp(-np.arange(-6, 7) ** 2 / (2 * s * s)); k /= k.sum(); p = np.pad(a, ((6, 6), (6, 6), (0, 0)), 'edge'); p = sum(v * p[i:p.shape[0] - 12 + i] for i, v in enumerate(k)); return sum(v * p[:, i:p.shape[1] - 12 + i] for i, v in enumerate(k))
def places(d, n=8): return np.array([[d[y::n, x::n].mean() for x in range(n)] for y in range(n)])
def comb(o, e, b=32, calm=None):
    """what is left of the cells: the mean of (frame - truth) for each place of 8 x 8, less the mean of its colour"""
    d = (o.astype(float) - 64 - e)[(np.s_[b:-b, b:-b] if calm is None else calm)]; m = places(d); c = colours(8, 8, 1); return max(np.abs(m[c == k] - m[c == k].mean()).max() for k in range(3)), np.abs(d.mean())


if __name__ == '__main__':
    N = 1536; S = soft(scene(N, N)); E = want(S); f = raw(S); o, k = sort(f); d = (o.astype(float) - 64 - E)[16:-16, 16:-16]; ok('cells of 4 x 4 seen as such; a frame in order, or a black one, not', [k, L.x_step(0, 0, 0)] == [4, 1] and sort(np.full((N, N), 64, np.uint16))[1] == 0, (k,))
    o0, _ = sort(raw(S, grain=0)); d0 = (o0.astype(float) - 64 - E)[16:-16, 16:-16]; ok('a scene with bars, a red disc, a thin ring and a line, no grain: off by %.2f of 959 (rms), rounding alone .41' % np.sqrt((d0 ** 2).mean()), np.sqrt((d0 ** 2).mean()) < 5.5 and np.sqrt((d0[:600, :700] ** 2).mean()) < 1, np.abs(d0).max())
    n = np.sqrt((np.maximum(E, 0) * .45 + 3)[16:-16, 16:-16]); q = np.s_[N // 2 + 100:N - 100, N // 2 - 100:N // 2 + 40]; ok('   with grain: %.2f; in a calm part %.2f of the grain of a pixel' % (np.sqrt((d ** 2).mean()), (d[q] / n[q]).std()), (d[q] / n[q]).std() < .65)
    for name, b, g in (('sharp, pixels behind a lens 20 % apart', 0, .2), ('out of focus by 6 pixels, both', 6, .2), ('out of focus by 20 pixels', 20, 0)):
        T = soft(scene(N, N), max(1.6, b * .9)); o, _ = sort(raw(T, b, g)); z = sum(np.roll(T, (b * (1 - 2 * j), b * (1 - 2 * i)), (0, 1)) for j in range(2) for i in range(2)) / 4; c, m = comb(o, want(z), calm=np.s_[64:640, 64:640]); ok(name + ': trace of the cells %.3f, light off by %.3f of 959' % (c, m), c < .35 and m < .3)
    H, W = 3072, 4096; y, x = np.mgrid[:H, :W]; T = np.repeat(np.repeat(np.tile(soft(scene(N, N)), (2, 3, 1))[:H, :W], 1, 0), 1, 1); f2 = raw(T, 0, .1).astype(float) - 64; u, v = x / W * 2 - 1, y / H * 2 - 1; r = (x >> 1 & 3) + 4 * (y >> 1 & 3); f2 *= 1 + .026 * ((r == 0) * -u + (r == 1) * u + (r == 4) * u * v - (r == 5) * v) / 1
    o, _ = sort(np.clip(np.rint(f2 + 64), 0, 1023).astype(np.uint16)); e = want(T); l = [comb(o, e, calm=np.s_[Y:Y + 512, X:X + 512])[0] for Y in (64, 1600) for X in (64, 1600, 3136)]; ok('red places of a cell up to 5 % apart towards the corners, as on the 85 mm: trace of the cells ' + ' '.join('%.2f' % z for z in l) + ' of about 150 (without the step 3.9)', max(l) < 1.3)
    for v in (.004, .02, .1, .5): T = np.full((N, N, 3), v); o, _ = sort(raw(T, 0, .1)); c, m = comb(o, want(T)); ok('grey of %.3f: trace of the cells %.3f, light off by %.3f' % (v, c, m), c < max(.12, v * 959 * .004) and m < .05 + v / 5)
    T = np.zeros((N, N, 3)) + .2; T[300:900, 300:900] = 3; T = soft(T, 1.2); o, _ = sort(raw(T)); a = o[330:870, 330:870]; w = colours(N, N, 1)[330:870, 330:870]; ok('a lamp: green, red, blue stay full', all((a[w == c] == 1023).all() for c in range(3)), [int(a[w == c].min()) for c in range(3)]); T[300:900, 300:900] = (1.4, 1.4, 1.4); o, _ = sort(raw(T)); a = o[330:870, 330:870]; ok('   only green is full: it stays so, red and blue stay what they were', (a[w == 1] == 1023).all() and abs(a[w == 0].mean() - 64 - 1.4 * 959 / WB[0]) < 3 and abs(a[w == 2].mean() - 64 - 1.4 * 959 / WB[1]) < 3, (a[w == 1].min(), a[w == 0].mean(), a[w == 2].mean()))
    o1 = sort(f, threads=1)[0]; ok('1, 2, 5, 8 threads, 20 times, rows with a gap: the same', all((sort(f, threads=x, gap=y)[0] == o1).all() for x, y in ((2, 0), (5, 64), (8, 0)) + ((4, 0),) * 20)); b = (o1.astype(float) - 64 - E); ok('the edge of the frame is as good as the middle', all(np.sqrt((v ** 2).mean()) < 12 for v in (b[:8], b[-8:], b[:, :8], b[:, -8:])), ['%.1f' % np.sqrt((v ** 2).mean()) for v in (b[:8], b[-8:], b[:, :8], b[:, -8:])])
    if len(sys.argv) > 1:
        import lib481
        from unicorn.arm64_const import *
        class A(lib481.Lib):
            def __init__(s, p): super().__init__(p); s.u.ctl_flush_tb; s.u.mem_map(0x70000000, 0x4000000); s.gone = 0
            def svc(s, u, no, d):
                if u.reg_read(UC_ARM64_REG_X8) == 215: s.gone += 1; u.reg_write(UC_ARM64_REG_X0, 0)
                else: super().svc(u, no, d)
            def run(s, f, wb, gap=0, threads=3, order=None):
                h, w = f.shape; rs = 2 * w + gap; b = np.full((h, rs), 0xa5, np.uint8); b[:, :2 * w] = f.astype('<u2').view(np.uint8).reshape(h, 2 * w); q = 0x70001000; n = rs * (h - 1) + 2 * w; s.u.mem_write(q - 4096, bytes([0xa5]) * (b.size + 8192)); s.u.mem_write(q, b.tobytes()); e = 0x20001000; s.heap = 0x30000000; s.u.mem_write(s.heap, bytes([0x5a]) * 0x2000000)
                c = lambda v: struct.pack('<III', 0xD2800000 | (v & 0xffff) << 5, 0xF2A00000 | (v >> 16 & 0xffff) << 5, 0xD65F03C0); s.u.mem_write(e, struct.pack('<Q', e + 64)); s.u.mem_write(0x60000100, c(q) + bytes(4) + c(n)); s.u.mem_write(e + 64 + 230 * 8, struct.pack('<QQ', 0x60000100, 0x60000110))
                for i, v in enumerate(wb): s.u.reg_write(UC_ARM64_REG_S0 + i, struct.unpack('<I', struct.pack('<f', v))[0])
                r = s.call('Java_X96Cell513_start', e, 0, 1, rs, w, h, threads); assert r == 0, r; step = lambda *a: s.call('Java_X96Cell513_step', e, 0, *a); k = step(0, 0, 0); [step(1, i, 0) for i in range(24)]; step(2, 0, 0); [step(3, i, i % threads) for i in (order or range(96))]; s.call('Java_X96Cell513_end', e, 0); o = bytes(s.u.mem_read(q - 4096, b.size + 8192)); assert o[:4096] == o[-4096:] == bytes([0xa5]) * 4096, 'wrote outside'
                return np.frombuffer(o[4096:-4096], np.uint8).reshape(h, rs)[:, :2 * w].copy().view('<u2').reshape(h, w), k
        a = A(sys.argv[1]); g = f[:1024, 512:]; h = sort(g)[0]; z, k = a.run(g, WB); d = z.astype(int) - h; ok('ARM = C: %.4f %% of the pixels differ, by %d at most (two compilers round differently); memory given back' % (100 * (d != 0).mean(), abs(d).max()), k == 4 and (d != 0).mean() < .002 and abs(d).max() <= 1 and a.gone == 1)
        z2, _ = a.run(g, WB, 96, 2, list(range(96))[::-1]); ok('   parts in any order, gaps: the same', (z2 == z).all()); T = np.zeros((1024, 1024, 3)) + .2; T[300:700, 300:700] = 3; q = raw(soft(T, 1.2)); z, _ = a.run(q, WB); d = z.astype(int) - sort(q)[0]; ok('   a lamp: the same', (d != 0).mean() < .002 and abs(d).max() <= 1, ((d != 0).mean(), abs(d).max()))
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad)
