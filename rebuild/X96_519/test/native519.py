"""The finished ARM code of libx96haze519.so, run here through ../../X96_516/test/arm2c.py. python3 native519.py [libx96haze519.so] [photo.jpg ..]     needs clang, ld.lld, llvm-objdump, numpy, opencv"""
import ctypes as C, re, struct, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, cv2
HERE = Path(__file__).resolve().parent; sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent.parent / 'X96_516/test'))
import arm2c
old = arm2c.one; arm2c.MOST.update(fsqrt=2, umaddl=4, smaddl=4)
def one(at, op, a, nxt):
    if op == 'fsqrt': return arm2c.wr(a[0], 'sqrtf(%s)' % arm2c.rd(a[1]))
    if op in ('scvtf', 'ucvtf') and a[1][0] == 's' and len(a) == 2: return arm2c.wr(a[0], '(float)(%s)p->v[%s][0]' % ('i32' if op[0] == 's' else 'u32', a[1][1:]))          # the whole number lies in the same kind of register
    if op in ('umaddl', 'smaddl'): t = 'u64)(u32' if op[0] == 'u' else 'i64)(i32'; return arm2c.wr(a[0], '%s + (%s)%s * (%s)%s' % (arm2c.rd(a[3]), t, arm2c.rd(a[1]), t, arm2c.rd(a[2])))
    return old(at, op, a, nxt)
arm2c.one = one
class CPU(C.Structure): _fields_ = [('x', C.c_uint64 * 32), ('v', C.c_uint64 * 2 * 32), ('n', C.c_int), ('z', C.c_int), ('c', C.c_int), ('o', C.c_int), ('steps', C.c_uint64)]
T = tempfile.mkdtemp(); addr = lambda a: a.ctypes.data; bad = []


def ok(s, v, more=''):
    print(('ok   ' if v else 'WRONG'), s, '' if v else more)
    if not v: bad.append(s)


class Lib:
    """the finished library, loaded as the phone does it: its parts at their places, the rest zero"""
    def __init__(s, elf):
        c, s.seen = arm2c.translate(str(elf)); q = T + '/run'; Path(q + '.c').write_text(c); subprocess.run(['clang', '-O1', '-w', '-shared', '-fPIC', q + '.c', '-o', q + '.so', '-lm'], check=True); s.so = C.CDLL(q + '.so'); s.so.failed.restype = C.c_uint64
        b = Path(elf).read_bytes(); s.img = np.zeros(0x300000, np.uint8); o, n = struct.unpack_from('<Q', b, 32)[0], struct.unpack_from('<H', b, 56)[0]; s.parts = []
        for i in range(n):
            t, f, at, v, _, size, mem, al = struct.unpack_from('<IIQQQQQQ', b, o + 56 * i)
            if t == 1: s.img[v:v + size] = np.frombuffer(b[at:at + size], np.uint8); s.parts.append((v, mem, f))
        s.end = max(v + m for v, m, f in s.parts); s.img[s.end:] = 0xa5                                    # nothing behind the data may be touched
        y = subprocess.run(['llvm-nm-18', '-D', str(elf)], check=True, capture_output=True, text=True).stdout; s.sym = {l.split()[2].split('_')[-1]: int(l.split()[0], 16) for l in y.splitlines() if ' T ' in l}
        s.keep = s.img.copy(); s.cb = C.CFUNCTYPE(C.c_int, C.POINTER(CPU), C.c_uint64)(lambda p, pc: 0); s.so.setup(C.c_void_p(addr(s.img)), s.cb); s.stack = np.zeros(1 << 16, np.uint8); s.steps = 0
    def call(s, name, *x):
        p = CPU(); s.stack[:] = 0xa5
        for i in range(32): p.x[i] = 0x1111 * i; p.v[i][0] = 0x4000000000000000 + i
        for i, v in enumerate(x): p.x[i + 2] = v & (1 << 64) - 1
        top = p.x[31] = (addr(s.stack) + (1 << 16) - 4096) & -16; p.x[30] = 0xfffffff0; keep = [p.x[i] for i in range(19, 30)] + [p.v[i][0] for i in range(8, 16)]
        s.so.run(C.byref(p), C.c_uint64(s.sym[name]), C.c_uint64(0xfffffff0)); assert not s.so.failed(), hex(s.so.failed())
        assert p.x[31] == top and keep == [p.x[i] for i in range(19, 30)] + [p.v[i][0] for i in range(8, 16)], 'registers'; assert np.all(s.img[s.end:] == 0xa5), 'behind the data'; s.steps += p.steps
        for v, m, f in s.parts:
            if not f & 2: assert np.array_equal(s.img[v:v + m], s.keep[v:v + m]), 'code or constants changed'
        r = int(p.x[0]) & 0xffffffff; return r - (1 << 32) if r >> 31 else r
    def haze(s, a, order=(0, 1)):
        h, w = a.shape[:2]; r = s.call('start', addr(a), w, h, 3, a.strides[0], 1)
        if r: return None
        n = [s.call('step', 0, i) for i in order]; m = s.call('step', 1, 0); c = sum(s.call('step', 2, i) for i in order) if m > 0 else 0; d, s.level = s.call('said', 1), s.call('said', 0); s.call('step', 9, 0); return d / 1e5, m / 1e4, c, sum(n)


W = np.array([.299, .587, .114])
def lin(x): x = np.asarray(x, np.float64) / 255; return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
def enc(l): l = np.clip(l, 0, 1); return np.where(l <= .0031308, l * 12.92, 1.055 * np.power(l, 1 / 2.4) - .055) * 255
def exact(im, r, keep=.0050):
    l = lin(im); y = l @ W; s = min(r, keep); a, b, e = r - s, r + s, 1 - r; f = np.where(y <= a, 0, np.where(y < b, (y - a) ** 2 / (4 * s * e), (y - r) / e)); return enc(l * (f / np.maximum(y, 1e-9))[..., None])
def guarded(h, w, pad=0):
    """a picture with 64 bytes before and behind it that must stay"""
    b = np.full(h * (3 * w + pad) + 128, 0x5a, np.uint8); return b, np.lib.stride_tricks.as_strided(b[64:], (h, w, 3), (3 * w + pad, 3, 1))
def scene(rng, h, w, black, white=235):
    """patches of all colours over a slope, the darkest at black"""
    a = np.full((h, w, 3), 128, np.float32)
    for _ in range(160): y, x, p, q = rng.integers(0, h), rng.integers(0, w), rng.integers(8, h // 3), rng.integers(8, w // 3); a[y:y + p, x:x + q] = rng.uniform(black + 6, white, 3) if rng.random() < .6 else rng.uniform(black + 2, white)
    a[h // 3:h // 3 + h // 8, w // 5:w // 5 + w // 8] = black; return np.clip(a + rng.normal(0, 1.2, a.shape), 0, 255).astype(np.uint8)


if __name__ == '__main__':
    elf = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.so') else T + '/libx96haze519.so'
    if not Path(elf).exists(): subprocess.run(['sh', str(HERE.parent / 'native/build.sh'), elf], check=True)
    need = subprocess.run(['llvm-readelf-18', '-dW', elf], check=True, capture_output=True, text=True).stdout + subprocess.run(['llvm-nm-18', '-uD', elf], check=True, capture_output=True, text=True).stdout; ok('the library needs no other and asks for nothing', 'NEEDED' not in need and ' U ' not in need and 'RELA' not in need)
    L = Lib(elf); ok('three ways in: %s' % sorted(L.sym), sorted(L.sym) == ['said', 'start', 'step']); rng = np.random.default_rng(519)
    b, a = guarded(1031, 1543, 5); a[:] = scene(rng, 1031, 1543, 8); c = b.copy(); r = L.haze(a); ok('black at 8 of 255: nothing taken off, bit for bit the same %s' % (r,), r[1] == 0 and np.array_equal(b, c))
    for black in (56, 64, 48, 40):
        b, a = guarded(1031, 1543, 5); a[:] = scene(rng, 1031, 1543, black); im = a.copy(); c = b.copy(); r = L.haze(a); e = a.astype(float) - exact(im, r[1]); rows = np.lib.stride_tricks.as_strided(b[64:], (1031, 3 * 1543 + 5), (3 * 1543 + 5, 1))
        ok('black at %d: darkest %.4f, taken off %.4f, black after %.0f; against exact numbers: mean %.3f, worst %.2f' % (black, r[0], r[1], np.percentile(a @ W, .1), e.mean(), np.abs(e).max()), r[1] > 0 and abs(e.mean()) < .08 and np.abs(e).max() < 3 and np.all(b[:64] == 0x5a) and np.all(b[-64:] == 0x5a) and np.all(rows[:, -5:] == 0x5a), (e.mean(), np.abs(e).max()))
        q = np.frombuffer(c.tobytes(), np.uint8).copy(); z = np.lib.stride_tricks.as_strided(q[64:], (1031, 1543, 3), (3 * 1543 + 5, 3, 1)); L.haze(z, (1, 0)); ok('   the other half first: the same picture', np.array_equal(q, b))
        ok('   lighter stays lighter (greys)', all(np.diff([a[(im == v).all(2)].mean() for v in range(black + 3, 235) if (im == v).all(2).sum() > 200]) > -.6))
    last = 0; v = []                                                                                    # from no haze to fog: no jump
    for black in range(4, 150, 3): a = scene(np.random.default_rng(7), 700, 900, black); r = L.haze(a); v.append((black, r[0], r[1]))
    d = np.diff([x[2] for x in v]); ok('taken off by black level: ' + ' '.join('%d:%.3f' % (x[0], x[2]) for x in v[::4]) + ' | largest step %.3f' % np.abs(d).max(), np.abs(d).max() < .012 and v[0][2] == 0 and v[-1][2] == 0 and max(x[2] for x in v) <= .0481)
    a = np.clip(rng.normal(75, 4, (900, 1200, 1)), 0, 255).astype(np.uint8).repeat(3, 2); m0 = a.mean(); r = L.haze(a); ok('a flat grey wall, 75 of 255: %.0f after, taken off %.4f' % (a.mean(), r[1]), a.mean() > m0 - 9)
    ok('what it says in the log is the level', all(abs(L.haze(scene(np.random.default_rng(7), 700, 900, v)) and L.level - v) <= 4 for v in (5, 20, 45, 60, 90)))
    for t, q in (('too small', (200, 300, 3, 900, 1)), ('RGBA', (2000, 1500, 4, 8000, 1)), ('row shorter than the picture', (2000, 1500, 3, 5000, 1)), ('planes', (2000, 1500, 1, 2000, 9))): ok('left alone: ' + t, L.call('start', 0x7f0000000000, *q) == 1 and L.call('step', 0, 0) == 0 and L.call('step', 2, 1) == 0)
    ok('no picture at all', L.call('start', 0, 2000, 1500, 3, 6000, 1) == 1)
    for f in [x for x in sys.argv[1:] if not x.endswith('.so')]:
        im = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB); a = im.copy(); s = L.steps; r = L.haze(a); print('    ', Path(f).name[:22], im.shape, 'darkest %.4f, taken off %.4f, %.0f %% of the pixels, %.1f instructions for each' % (r[0], r[1], 100 * r[2] / im.shape[0] / im.shape[1], (L.steps - s) / im.shape[0] / im.shape[1]), 'the same' if np.array_equal(a, im) else '')
    print('instructions seen:', len(L.seen)); print('ALL OK' if not bad else 'WRONG: %s' % bad); sys.exit(bool(bad))
