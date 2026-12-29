"""The finished ARM code of X96_517's native part, run here through ../../X96_516/test/arm2c.py, on GCam's own library in memory. python3 native517.py libgcastartup.so [libx96cfa187.so of 517]     needs clang, llvm-objdump, numpy, opencv"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(HERE.parent.parent / 'X96_516/test'))
import native516 as N
from native516 import *
FINAL, FREE, BASE, PLAN = 0x5a8784c, 0x5a88134, 0x5a871f4, 0x5a870d8
f2i = lambda f: struct.unpack('<i', struct.pack('<f', f))[0]


class Lib517(Lib):
    """and GCam's "finalise the exposure": what it leaves in its result is given"""
    def out(s, p, pc):
        if pc - s.L == FINAL: s.ideal = float(s.taken[11]); C.memmove(p[0].x[5], s.result.ctypes.data, 100); [p[0].x.__setitem__(i, 0xdead) for i in range(18)]; [p[0].v[i].__setitem__(0, 0x7fc000007fc00000) for i in list(range(8)) + list(range(16, 32))]; return 1
        return super().out(p, pc)
    def base(s, low, before, after, plan=False):
        """before: the numbers GCam measured, after: what it makes of them -> what is left"""
        s.taken = np.zeros(28, np.float32); [s.taken.__setitem__(k, v) for k, v in before.items()]; s.result = s.taken.copy(); [s.result.__setitem__(k, v) for k, v in after.items()]; r = np.array([low, low * 24, 0, 0], np.float32); at = FREE + (0 if plan else 16); way = s.word(at + 8) | s.word(at + 12) << 32
        s.call(way, 1, 2, 3, addr(r), 4, addr(s.taken)); return s.taken
    def ask(s, want, lo, hi, most, deep):                                                              # as X96Dark483.ask and X96Room517.limit
        for i, v in ((1, 0), (2, want), (28, most), (30, 0), (29, deep), (0, lo), (1, hi)): s.d(0x486, i, f2i(v))
    def f(s, i): return struct.unpack('<f', struct.pack('<i', s.d(0x485, i)))[0]


def pack(a):
    """as GR3's frames are packed: the upper 8 bits of four pixels, then their lower two"""
    h, w = a.shape; q = a.reshape(h, w // 4, 4); o = np.zeros((h, w // 4, 5), np.uint8); o[..., :4] = q >> 2; o[..., 4] = (q & 3) @ np.array([1, 4, 16, 64]); return o.reshape(h, w // 4 * 5)
class Packed(Frame):
    def __init__(s, a): b = pack(a); b = np.pad(b, ((0, 0), (0, b.shape[1] & 1))); super().__init__(np.ascontiguousarray(b).view(np.uint16)); s.wide, s.high, s.step = a.shape[1], a.shape[0], b.shape[1]; s.shape = a.shape
def packed(F, junk=0x5a5a5a5a5a5a5a01):
    def view(i, v): f = F[i]; v[:] = [0, 0, 7, 0, junk, 7, 0, 0, junk, 0, 9, 9, f.data, 0, f.wide // 4 * 5, junk, 0, f.high, f.step, 9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    return view


if __name__ == '__main__':
    lib = Lib517; new, old = lib('X96_517'), lib('X96_516')
    if len(sys.argv) > 2: b = Path(sys.argv[2]).read_bytes(); ok('the library of the APK holds exactly this code', b[0x29900:0x29900 + len(new.bin)] == new.bin)
    for l in (new, old):
        a = l.d(0x484, l.L), l.d(0x490, l.L), l.d(0x490, l.L), l.d(0x484, l.L); ok("goes into GCam's library: %s" % (a,), a == (1, 1, 2, 2))
        for i, v in ((0, 1), (24, 3 if l is new else 1)): l.d(0x492, i, v)
    ok('both leave the same words in it, but for the addresses of our own code', [i for i in np.flatnonzero(new.g != old.g) if not 0x5a88134 <= i < 0x5a88134 + 84] == [])
    # ---- the room over a lamp. white, room: final short and long, 12 .. of GCam's result
    def room(l, tet, white, long_, most, deep, want=1, ideal=None): low = tet / 1.1; l.ask(want, tet * .75, tet * 1.02, most, deep); r = l.base(low, {0: 58, 1: 47, 11: ideal or long_, 12: long_, 22: 1.16 * long_, 23: 1.16 * long_}, {1: white}); return r
    r = room(new, 17.2, 15.64, 268.66, 6, 1.7); ok('85 mm, 29 Dec 19:53:32: room %.1f -> %.1f ms, %.1f : 1 -> %.1f : 1, told as %.2f and %.1f' % (268.66, r[12], 17.18, r[12] / r[1], new.f(30), new.f(31)), abs(r[12] - 268.66 / 1.7) < .01 and r[1] == np.float32(15.64) and abs(r[23] / r[12] - 1.16) < 1e-4 and abs(new.f(30) - 1.7) < 1e-4 and abs(new.f(31) - r[12] / r[1]) < 1e-4 and r[11] == np.float32(268.66), r)
    r = room(new, 10, 9.09, 89.79, 6, 1.7); ok('35 mm, 19:55:06: room %.1f -> %.1f ms, %.1f : 1 -> %.1f : 1' % (89.79, r[12], 9.88, r[12] / r[1]), abs(r[12] / r[1] - 6) < 1e-3 and abs(new.f(30) - 89.79 / 54.54) < 1e-3, r)
    r = room(new, 17.2, 15.64, 90, 6, 1.7); ok('a room that is under 6 : 1 anyway stays', r[12] == 90 and new.f(30) == 0)
    r = room(new, 17.2, 15.64, 268.66, 0, 0); ok('no limit handed over (off, tap, faces): stays', r[12] == np.float32(268.66) and new.f(30) == 0)
    r = room(new, 17.2, 15.64, 100, 6, 1.7, want=278, ideal=100); ok('the room not under what 484 asks for, before the limit', new.ideal == 278)
    new.ask(278, 12.9, 17.5, 6, 1.7); r = new.base(47, {1: 47, 11: 300, 12: 268}, {1: 47}); ok('a reference frame of another light: untouched', r[12] == 268 and new.f(30) == 0); r = new.base(15.6, {1: 15.6, 11: 300, 12: 268}, {}, plan=True); ok('the plan and the viewfinder: untouched', r[12] == 268)
    rnd = np.random.default_rng(517); same = 0
    for k in range(600):
        t, wh, lo, mo = (float(np.float32(10 ** rnd.uniform(*q))) for q in ((0, 2.5), (0, 2.5), (0, 3.5), (.3, 1.3))); m = float(rnd.choice((0, 12, mo))); w = float(rnd.choice((0, lo * rnd.uniform(.5, 2)))); a, b = room(new, t, wh, lo, m, 0, w), room(old, t, wh, lo, m, 0, w); same += (a == b).all() and new.ideal == old.ideal
    ok('without the new limit (505 by day too): 600 results as in 516, bit for bit', same == 600, same); worst = 0; bad = 0
    for k in range(600):
        t, wh, lo = (float(10 ** rnd.uniform(*q)) for q in ((0, 2.5), (0, 2.5), (0, 3.5))); d = float(rnd.uniform(1.3, 1.7)); r = room(new, t, wh, lo, 6, d); f = lo / r[12]; worst = max(worst, f / d); bad += not (abs(r[12] - max(min(lo, 6 * wh), min(lo, lo / d) if lo > 6 * wh else lo)) < 1e-3 * lo)
    ok('600 with it: 6 : 1, and never darker than allowed (%.4f of it at most)' % worst, bad == 0 and worst < 1.0001, bad); new.ask(0, 0, 0, 0, 0)
    # ---- blurred frames
    rng = np.random.default_rng(3); H, W = 2048, 2816; y, xx = np.mgrid[0:H + 200, 0:W + 200].astype(np.float32); base = np.full(y.shape, 60, np.float32)
    for _ in range(700): a, b, s, q = rng.integers(0, H), rng.integers(0, W), rng.integers(6, 90), rng.integers(6, 90); base[a:a + s, b:b + q] = rng.uniform(15, 220)
    base = sim.cv2.GaussianBlur(base, (0, 0), .8); wall = 60 + 20 * np.sin(y / 700) * np.sin(xx / 900)
    def shoot(scene, blur, seed=0, make=lambda q: q): r = np.random.default_rng(seed); return [make(sim.raw((sim.cv2.filter2D(scene, -1, sim.kernel(b, r.uniform(0, 3.1))) if b else scene)[(p := r.integers(0, 190, 2))[0]:, p[1]:][:H, :W].astype(np.float32), r)) for b in blur]
    DIM = lambda n: [(1.38e-5 + 1e-7 * (i % 7), 3.36e-5) for i in range(n)]; B = [0, 1, 0, 9, 1, 0, 14, 2, 0, 1, 7, 0, 0, 2, 1, 0, 11]; Q = shoot(base, B); F = [Frame(q) for q in Q]; P = [Packed(q) for q in Q]; keys = ('looked', 'frames', 'blurred', 'kept', 'ref', 'noise', 'gone')
    st = lambda l: (lambda q: [q[k] for k in keys[:-1]] + q['gone'][:min(8, q['frames'] - q['kept'])])(l.state())
    g = photo(new, F, 2, DIM(17)); plain, stack = new.steps, new.depth; a = st(new); ok('GR1: four blurred of 17 go, as in 516, number for number', g == photo(old, F, 2, DIM(17)) == [3, 6, 10, 16] and a == st(old), g, a, st(old))
    g = photo(new, P, 2, DIM(17), view=packed(P)); more, deep = new.steps, new.depth; b = st(new); ok('the same frames packed (GR3): the same ones go, number for number; steps for 17 x 50 MP: %.0f million, GR1 %.0f; stack %d bytes' % (more / 1e6 * 8160 * 6144 / W / H, plain / 1e6 * 8160 * 6144 / W / H, max(deep, stack)), g == [3, 6, 10, 16] and a == b, g, b)
    g = photo(old, P, 2, DIM(17), view=packed(P)); ok('   516 did not look at them', g == [] and old.state()['looked'] == -2)
    g = photo(new, P, 6, DIM(17), view=packed(P)); ok('   a blurred reference frame stays, the others are held against the middle one', g == photo(new, F, 6, DIM(17)) == [3, 10, 16], g)
    g = photo(new, P, 2, DIM(17), view=packed(P), part=(101, 2703, 61, 2001)); ok('   a part of the frame', g == photo(new, F, 2, DIM(17), part=(101, 2703, 61, 2001)) == [3, 6, 10, 16], g); g = photo(new, P, 2, DIM(17), view=packed(P), part=(-50, 99999, -9, 99999)); ok('   a part larger than the frame: nothing read outside', g == [3, 6, 10, 16], g)
    k = [1] * 17; k[15] = 3; g = photo(new, P, 2, DIM(17), view=packed(P), kind=k, light=[1] * 15 + [.4, 1]); ok("   GCam's own dark frame (Bento, kind 3) is not touched", g == [3, 6, 10, 16], g)
    g = photo(new, P, 2, DIM(17), view=packed(P), white=16383); ok('   not 10 bits: left alone', g == [] and new.state()['looked'] == -2)
    def mixed(i, v): packed(P)(i, v) if i == 5 else None
    g = photo(new, F, 2, DIM(17), view=mixed); ok('   packed and not packed in one photo: left alone', g == [] and new.state()['looked'] == -2)
    g = photo(new, F, 2, DIM(17), cfa=1); ok('12 MP (not quad, under 8000 wide): left alone', g == [] and new.state()['looked'] == -1); g = photo(new, F, 2, DIM(17), cfa=0); ok('an unknown pattern: left alone', g == [] and new.state()['looked'] == -1)
    for on, w in ((1, ([3, 6, 10, 16], [])), (2, ([], [3, 6, 10, 16])), (0, ([], []))): new.d(0x492, 24, on); g = photo(new, F, 2, DIM(17)), photo(new, P, 2, DIM(17), view=packed(P)); ok('switches: GR1 %s, SR and GR3 %s' % ('on' if on & 1 else 'off', 'on' if on & 2 else 'off'), g == w, g)
    new.d(0x492, 24, 3); [q.free() for q in P]
    G = [Packed(q) for q in shoot(wall, [0, 9, 0, 9, 0, 12, 0, 9], 7)]; g = photo(new, G, 0, DIM(8), view=packed(G)); ok('packed, a wall: nothing to compare, all stay', g == [] and new.state()['looked'] == 2); [q.free() for q in G]
    # ---- SR: single colours in a row, 8160 wide
    H, W = 1600, 8160; big = np.tile(base[:1900, :2816], (1, 4))[:, :W + 200]; import sim517
    S = [0, 9, 0, 0, 12, 0, 1, 0, 9, 0]; G = [Frame(sim517.bayer(q)) for q in shoot(big, S, 5)]; k = [(8.4e-3, 6.2e-3)] * 5 + [(6.2e-3, 6.2e-3)] * 5
    g = photo(new, G, 0, k, cfa=2); u = new.state(); ok('SR, 10 frames, three blurred: exactly these go (looked %d)' % u['looked'], g == [1, 4, 8] and u['looked'] == 1, g, u); g = photo(old, G, 0, k, cfa=2); ok('   516 went by the told noise: %s' % g, g != [1, 4, 8] and old.state()['looked'] == -1); [q.free() for q in G]
    # ---- where GCam's number can be trusted: as before, in every mode
    r = np.random.default_rng(11); diff = cut = 0
    for t in range(1500):
        n = int(r.integers(5, 40)); nz = 10 ** r.uniform(-6, -4); k = [(nz * (1 + 10 ** r.uniform(.6, 1.6) * r.uniform(.1, 1)), nz * r.uniform(.97, 1.03)) for _ in range(n)]; b = int(r.integers(0, n)); k[b] = (nz * r.uniform(4.2, 40), nz); li = [1 / 8 if r.random() < .1 else 1 for _ in range(n)]; hs = [r.random() < .9 for _ in range(n)]; li[b] = 1
        c = int(r.choice((1, 2, 6))); FF = [F[0]] * n; a = photo(new, FF, b, k, light=li, has=hs, cfa=c); u = st(new); d = photo(old, FF, b, k, light=li, has=hs, cfa=c); cut += bool(a); diff += a != d or u != st(old)
    ok('1500 made-up bursts in good light: %d lose frames, the same ones as in 516' % cut, diff == 0 and cut > 200, diff)
    print('ALL OK' if not BAD else 'FAIL: %s' % BAD); os._exit(bool(BAD))
