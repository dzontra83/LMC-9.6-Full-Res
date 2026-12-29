"""The finished ARM code of X96_516's native part, run here through arm2c.py (no emulator needed), on GCam's own library in memory. python3 native516.py libgcastartup.so [libx96cfa187.so of 516]     needs clang, llvm-objdump, numpy, opencv"""
import ctypes as C, mmap, os, struct, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); T = tempfile.mkdtemp()
from arm2c import translate
import sim516 as sim
BAD = []
def ok(what, good, *more): print('ok   ' if good else 'FAIL ', what, *(more if not good or os.environ.get('V') else ())); good or BAD.append(what)
def symbols(elf): return {l.split()[-1]: (int(l.split()[1], 16), l.split()[2]) for l in subprocess.run(['llvm-readelf', '-sW', elf], capture_output=True, text=True).stdout.split('\n') if len(l.split()) == 8 and l.split()[0][:-1].isdigit()}
GCAM = Path(sys.argv[1]).read_bytes()[:0x5fbaa00]; libc = C.CDLL(None, use_errno=True); libc.mprotect.argtypes = [C.c_void_p, C.c_size_t, C.c_int]
class CPU(C.Structure): _fields_ = [('x', C.c_uint64 * 32), ('v', C.c_uint64 * 2 * 32), ('n', C.c_int), ('z', C.c_int), ('c', C.c_int), ('o', C.c_int), ('steps', C.c_uint64)]
AT, LOOK, SHARP, DROP, EMPTY, ENH, NORM, WAY, RAW, TYPE, FOUND, HAS = 0x269900, 0x3305230, 0x33bb2dc, 0x54da2c8, 0x5da803c, 0x32d65d4, 0x32fe0a8, 0x5a88134 + 68, 0x8d8, 0x660, 0x830, 0x844
addr = lambda a: a.ctypes.data


class Lib:
    """our code from one source, a page of data of its own, GCam's library of its own"""
    def __init__(s, folder):
        elf = tempfile.mkdtemp(dir=T) + '/' + folder; subprocess.run(['sh', str(HERE.parent.parent / folder / 'native/build.sh'), elf], check=True); s.bin = Path(elf + '.bin').read_bytes(); s.sym = symbols(elf + '.elf')
        c, s.seen = translate(elf + '.elf'); Path(elf + '.c').write_text(c); subprocess.run(['clang', '-O1', '-w', '-shared', '-fPIC', elf + '.c', '-o', elf + '.so', '-lm'], check=True); s.so = C.CDLL(elf + '.so'); s.so.failed.restype = C.c_uint64
        s.img = np.zeros(0x270000, np.uint8); s.img[AT:AT + len(s.bin)] = np.frombuffer(s.bin, np.uint8); s.g = np.frombuffer(bytearray(GCAM), np.uint8).copy(); s.L = addr(s.g); s.cb = C.CFUNCTYPE(C.c_int, C.POINTER(CPU), C.c_uint64)(s.out); s.so.setup(C.c_void_p(addr(s.img)), s.cb)
        s.stack = np.zeros(1 << 20, np.uint8); s.numbers = {}; s.dropped = []; s.looks = 0; s.fault = None
    def out(s, p, pc):
        p = p[0]
        try:
            at = pc - s.L
            if at == LOOK: s.looks += 1
            elif at == EMPTY: p.x[0] = int(p.x[0] in s.empty)
            elif at == DROP: s.dropped.append(p.x[0]); C.memset(p.x[0] + RAW, 0, 8)
            elif at == SHARP: C.memmove(p.x[8], struct.pack('<i4f', 1, *s.numbers[p.x[0]], 0, 0), 20)
            else: s.fault = hex(pc); return 0
            for i in range(9, 18): p.x[i] = 0xdead0000 + i                                             # what a call may leave behind
            for i in list(range(0, 8)) + list(range(16, 32)): p.v[i][0] = p.v[i][1] = 0x7fc000007fc00000 if at != SHARP else p.v[i][0]
            if at == EMPTY or at == SHARP: pass
            return 1
        except Exception as e: s.fault = repr(e); return 0
    def call(s, pc, *x, room=1 << 20):
        p = CPU(); s.stack[:] = 0xa5
        for i in range(32): p.x[i] = 0x1111 * i; p.v[i][0] = 0x4000000000000000 + i
        for i, v in enumerate(x): p.x[i] = v & (1 << 64) - 1
        top = p.x[31] = (addr(s.stack) + (1 << 20) - 4096) & -16; p.x[30] = 0xfffffff0; keep = [p.x[i] for i in range(19, 30)] + [p.v[i][0] for i in range(8, 16)]; s.fault = None
        s.so.run(C.byref(p), C.c_uint64(pc), C.c_uint64(0xfffffff0)); assert not s.so.failed() and not s.fault, (hex(s.so.failed()), s.fault)
        assert p.x[31] == top and keep == [p.x[i] for i in range(19, 30)] + [p.v[i][0] for i in range(8, 16)], 'registers'; s.depth = top - addr(s.stack) - int(np.argmax(s.stack != 0xa5)); s.steps = p.steps; assert (s.stack[top - addr(s.stack):] == 0xa5).all(); return C.c_int32(p.x[0] & 0xffffffff).value
    def d(s, what, at=0, v=0): return s.call(s.sym['d484'][0], 0, 0, what, at, v)
    def word(s, a): return struct.unpack_from('<I', s.g, a)[0]
    def state(s): i = [s.d(0x491, k) for k in range(28)]; f = lambda k: struct.unpack('<f', struct.pack('<i', i[k]))[0]; return dict(on=i[0], left=i[1], photos=i[2], frames=i[3], blurred=i[4], kept=i[5], ref=f(6), noise=f(7), gone=[f(8 + k) for k in range(8)], dim=i[24], looked=i[25], us=i[26])


class Frame:
    """a raw picture that ends right before a page nobody may touch, and begins right behind one"""
    def __init__(s, a):
        h, w = a.shape; n = (h * w * 2 + 4095) // 4096 * 4096; s.m = mmap.mmap(-1, n + 8192); b = np.frombuffer(s.m, np.uint8); s.b = b; s.base = addr(b); s.data = s.base + 4096 + n - h * w * 2; b[s.data - s.base:s.data - s.base + h * w * 2] = np.ascontiguousarray(a).view(np.uint8).ravel()
        s.shape = a.shape
        for q in (s.base, s.base + 4096 + n): assert libc.mprotect(q, 4096, 0) == 0
    def free(s):
        for q in (s.base, s.base + len(s.b) - 4096): libc.mprotect(q, 4096, 3)


def photo(l, frames, base, numbers, cfa=6, white=1023, part=None, light=None, has=None, view=None, kind=None, empty=()):
    """runs what GCam calls instead of its last look at the frames -> numbers of the frames that went"""
    n = len(frames); shot = np.zeros(0x8000, np.uint8); fs = np.zeros((n, 0x1000), np.uint8); views = np.zeros((n, 32), np.int64); lst = np.zeros(n, np.uint64); w32 = lambda a, o, *v: struct.pack_into('<%di' % len(v), a, o, *v)
    h, w = frames[0].shape; w32(shot, 0x34f8, *(part or (0, w, 0, h))); w32(shot, 0x2da0 + 0x160, white, cfa); l.numbers, l.dropped, l.empty = {}, [], set()
    for i, f in enumerate(frames):
        v = views[i]; v[1], v[3], v[4], v[6], v[7], v[9] = f.data, f.shape[1], 1, f.shape[0], f.shape[1], 1
        if view: view(i, v)
        lst[i] = addr(fs) + 0x1000 * i; struct.pack_into('<3f', fs[i], 16, 66.67 * (light[i] if light else 1), 16., 1.836); w32(fs[i], TYPE, kind[i] if kind else 1); struct.pack_into('<Q', fs[i], RAW, addr(views) + 256 * i); l.numbers[addr(views) + 256 * i] = numbers[i]
        if i in empty: l.empty.add(addr(views) + 256 * i)
        if has is None or has[i]: struct.pack_into('<i4f', fs[i], FOUND, 1, *numbers[i], 0, 0); fs[i][HAS] = 1
    way = l.word(WAY + 8) | l.word(WAY + 12) << 32; assert way == l.sym['look490'][0]
    l.call(way, addr(shot) + 0xc0, 0x2810, base, addr(lst), n, 0, 0); return sorted((a - addr(fs)) // 0x1000 for a in l.dropped)


if __name__ == '__main__':
    new, old = Lib('X96_516'), Lib('X96_505')
    if len(sys.argv) > 2: b = Path(sys.argv[2]).read_bytes(); ok('the library of the APK holds exactly this code', b[0x29900:0x29900 + len(new.bin)] == new.bin)
    for l in (new, old):
        a = l.d(0x484, l.L), l.d(0x490, l.L), l.d(0x490, l.L), l.d(0x484, l.L); bl = lambda f, t: 0x94000000 | (t - f >> 2 & 0x3ffffff); ok("goes into GCam's library: %s" % (a,), a == (1, 1, 2, 2) and l.word(NORM) == bl(NORM, WAY) and l.word(ENH) == bl(ENH, WAY))
    ok('both leave the same words in it, but for the addresses of our own code', [i for i in np.flatnonzero(new.g != old.g) if not 0x5a88134 <= i < 0x5a88134 + 84] == [])
    x = Lib('X96_516'); x.g[NORM + 4] ^= 1; r = x.d(0x490, x.L); ok('another library: refused (%d), untouched' % r, r < 0 and x.word(WAY) == 0xb240032c); del x
    # ---- bursts
    rng = np.random.default_rng(3); H, W = 2048, 2816; y, xx = np.mgrid[0:H + 200, 0:W + 200].astype(np.float32); base = np.full(y.shape, 60, np.float32)
    for _ in range(700): a, b, s, q = rng.integers(0, H), rng.integers(0, W), rng.integers(6, 90), rng.integers(6, 90); base[a:a + s, b:b + q] = rng.uniform(15, 220)
    base = sim.cv2.GaussianBlur(base, (0, 0), .8); wall = 60 + 20 * np.sin(y / 700) * np.sin(xx / 900)
    def shoot(scene, blur, seed=0): r = np.random.default_rng(seed); o = []; [o.append(Frame(sim.raw((sim.cv2.filter2D(scene, -1, sim.kernel(b, r.uniform(0, 3.1))) if b else scene)[(p := r.integers(0, 190, 2))[0]:, p[1]:][:H, :W].astype(np.float32), r))) for b in blur]; return o
    def wish(frames, base, part=None, sel=None):
        """the same rule with the C code compiled for this machine"""
        sel = range(len(frames)) if sel is None else sel; tc = []
        for i in sel: f = frames[i]; t, c = np.zeros(2, np.float32), np.zeros(2, np.float32); assert sim.lib.look(C.c_void_p(f.data), C.c_long(f.shape[1]), f.shape[1], f.shape[0], sim.P_(t), sim.P_(c)); tc.append((t, c))
        sel = list(sel); can, s, e = sim.share(tc, sel.index(base) if base in sel else -1); return sorted(sel[i] for i in (sim.go(s, sel.index(base) if base in sel else -1) if can else [])), s, e, can
    DIM = lambda n: [(1.38e-5 + 1e-7 * (i % 7), 3.36e-5) for i in range(n)]                                 # GCam's own numbers in the owner's photo of 29 Dec, 18:11:54
    B = [0, 1, 0, 9, 1, 0, 14, 2, 0, 1, 7, 0, 0, 2, 1, 0, 11]; F = shoot(base, B); l = new
    for k in (new, old): k.d(0x492, 0, 1)
    new.d(0x492, 24, 1); g = photo(l, F, 2, DIM(17), has=[1] * 15 + [0] * 2); deep, steps = l.depth, l.steps; st = l.state(); w, s, e, can = wish(F, 2)
    ok('GR1 in little light, 17 frames, four blurred: exactly these go', g == [3, 6, 10, 16] == w, g, w, s); ok('the log gets it: looked %d, %d frames, %d blurred, %d kept, detail %.1f x the noise, %s' % (st['looked'], st['frames'], st['blurred'], st['kept'], st['ref'], ' '.join('%.2f' % v for v in st['gone'][:4])), st['looked'] == 1 and (st['frames'], st['blurred'], st['kept'], st['photos']) == (17, 4, 13, 1) and st['noise'] == 1 and abs(st['ref'] - e) < 1e-3 * e and np.allclose(st['gone'][:4], np.sort(s)[:4], rtol=1e-3) and st['us'] > 0, st, e, np.sort(s)[:5])
    print('      stack %d bytes, %.0f million steps for %d x %d x 17; a 50 MP burst: %.0f million' % (deep, steps / 1e6, W, H, steps / 1e6 * 8160 * 6144 / W / H)); ok('stack', 0 < deep < 40000)
    g = photo(old, F, 2, DIM(17)); ok('505 on the same frames: nothing goes (the fault)', g == [] and old.state()['ref'] < 0)
    g = photo(l, F, 6, DIM(17)); ok('the blurred one is the reference frame: it stays, the others are held against the middle one', g == [3, 10, 16] == wish(F, 6)[0], g)
    g = photo(l, F, 2, DIM(17), cfa=1); st = l.state(); ok('not quad (SR, GR3, DCG): as in 505, nothing looked at', g == [] and st['looked'] == -1 and abs(st['noise'] - 3.36e-5) < 1e-9)
    def nodata(i, v): v[1] = 0
    g = photo(l, F, 2, DIM(17), view=nodata); ok('packed frames: as before', g == [] and l.state()['looked'] == -2)
    def step2(i, v): v[4] = 2
    g = photo(l, F, 2, DIM(17), view=step2); ok('a view with steps: as before', g == [] and l.state()['looked'] == -2)
    g = photo(l, F, 2, DIM(17), white=16383); ok('14 bits: as before', g == [] and l.state()['looked'] == -3)
    new.d(0x492, 24, 0); g = photo(l, F, 2, DIM(17)); ok('switched off: as in 505', g == [] and l.state()['looked'] == 0); new.d(0x492, 24, 1)
    new.d(0x492, 0, 0); g = photo(l, F, 2, DIM(17)); ok('490 as a whole off: all stay', g == [] and l.state()['photos'] == st['photos'] + 4); new.d(0x492, 0, 1)
    g = photo(l, F, 0, DIM(17), light=[1 / 8] * 3 + [1] * 14); w = wish(F, 0, sel=range(3, 17))[0]; ok('dark frames for lamps, one of them the reference: they stay', g == w == [3, 6, 10, 16], g, w)
    g = photo(l, F, 2, DIM(17), empty=(3, 5)); ok('frames that are gone already', g == [6, 10, 16], g)
    X = [0, 9, 9, 9, 0, 9, 9, 9, 9, 9, 9, 0]; G = shoot(base, X, 5); g = photo(l, G, 0, DIM(12)); st = l.state(); ok('9 of 12 blurred: against the reference frame, half stay', len(g) == 6 and set(g) <= {i for i in range(12) if X[i]} and st['blurred'] == 9 and st['kept'] == 6 and g == wish(G, 0)[0], g, st)
    [q.free() for q in G]; G = shoot(base, [0, 9, 0, 9, 9, 0, 0, 0], 6); g = photo(l, G, 0, DIM(8)); ok('8 frames: five stay', g == [1, 3, 4], g); g = photo(l, G[:5], 0, DIM(5)); ok('5 frames: all stay', g == [])
    [q.free() for q in G]; G = shoot(wall, [0, 9, 0, 9, 0, 12, 0, 9], 7); g = photo(l, G, 0, DIM(8)); st = l.state(); ok('a wall: nothing to compare, all stay', g == [] and st['looked'] == 2 and st['ref'] == 0 and st['blurred'] == 0)
    [q.free() for q in G]; c = base.copy(); c[300:900, 300:1100] = 3000; G = shoot(c, [0, 0, 9, 0, 0, 0, 9, 0], 8); g = photo(l, G, 0, DIM(8)); ok('a lamp in the picture: the same', g == [2, 6] == wish(G, 0)[0], g, wish(G, 0)[1])
    [q.free() for q in G]; G = shoot(base, [0] * 17, 9); g = photo(l, G, 4, DIM(17)); ok('17 sharp frames: all stay (%.2f at least)' % wish(G, 4)[1].min(), g == [] and l.state()['looked'] == 1)
    g = photo(l, F, 2, DIM(17), part=(100, 2700, 60, 2000)); ok('a part of the frame only', g == [3, 6, 10, 16], g); g = photo(l, F, 2, DIM(17), part=(-50, 99999, -9, 99999)); ok('a part larger than the frame: nothing read outside', g == [3, 6, 10, 16], g)
    # ---- where GCam's number can be trusted: 505, number for number
    r = np.random.default_rng(11); diff = cut = 0
    for t in range(1500):
        n = int(r.integers(5, 40)); nz = 10 ** r.uniform(-6, -4); k = [(nz * (1 + 10 ** r.uniform(.6, 1.6) * r.uniform(.1, 1)), nz * r.uniform(.97, 1.03)) for _ in range(n)]; b = int(r.integers(0, n)); k[b] = (nz * r.uniform(4.2, 40), nz); li = [1 / 8 if r.random() < .1 else 1 for _ in range(n)]; hs = [r.random() < .9 for _ in range(n)]; li[b] = 1
        FF = [F[0]] * n; a = photo(new, FF, b, k, light=li, has=hs); u = new.state(); c_ = photo(old, FF, b, k, light=li, has=hs); v = old.state(); cut += bool(a); diff += a != c_ or any(u[q] != v[q] for q in ('frames', 'blurred', 'kept', 'ref', 'noise')) or u['looked'] != 0
    ok('1500 made-up bursts in good light: %d lose frames, the same ones as in 505' % cut, diff == 0 and cut > 200, diff)
    diff = 0
    for t in range(600):                                                                              # all other modes near the noise
        n = int(r.integers(6, 30)); nz = 10 ** r.uniform(-6, -4); k = [(nz * r.uniform(.3, 4), nz) for _ in range(n)]; b = int(r.integers(0, n)); FF = [F[0]] * n; a = photo(new, FF, b, k, cfa=int(r.integers(0, 5))); u = new.state(); c_ = photo(old, FF, b, k); v = old.state(); diff += a != c_ or any(u[q] != v[q] for q in ('frames', 'blurred', 'kept', 'ref', 'noise'))
    ok('600 in the other modes, near the noise: as in 505', diff == 0, diff)
    print('ALL OK' if not BAD else 'FAIL: %s' % BAD); os._exit(bool(BAD))
