"""The finished ARM code of libx96tone520.so, run here through ../../X96_516/test/arm2c.py as in ../../X96_519/test/native519.py. python3 native520.py [libx96tone520.so] [photo.jpg ..]     needs clang, ld.lld, llvm-objdump, numpy, opencv
Photos: finished ones of the 85 mm up to 519; our shadow curve is taken out of them first."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(HERE.parent.parent / 'X96_519/test'))
import native519 as N
from native519 import *
before = arm2c.one; arm2c.MOST['movi'] = 3
def one(at, op, a, nxt):
    if op == 'movi' and len(a) == 3: n = int(re.fullmatch(r'v(\d+)\.2s', a[0]).group(1)); v = arm2c.imm(a[1]) << arm2c.imm(a[2].split()[1]); return 'p->v[%d][1] = 0; p->v[%d][0] = %dULL;' % (n, n, v << 32 | v)          # a constant in two places
    return before(at, op, a, nxt)
arm2c.one = one
KN = np.array([(0, 0), (15, 12.7), (30, 25.8), (57, 49.5), (80, 72), (96, 88.5), (125, 121.5), (150, 150.5), (182, 188.5), (191, 197.5), (210, 214.5), (230, 232.5), (255, 255)], float)


class Tone(Lib):
    def tone(s, a, day=100, haze=1, order=(0, 1)):
        h, w = a.shape[:2]; r = s.call('start', addr(a), w, h, 3, a.strides[0], 1)
        if r: return None
        [s.call('step', 0, i) for i in order]; m = s.call('decide', day, haze); m > 0 and [s.call('step', 2, i) for i in order]; d, b = s.call('said', 0), s.call('said', 1); s.call('step', 9, 0); return m / 1000, d / 1000, b


def curve(y):
    x, v = KN.T; h = np.diff(x); d = np.diff(v) / h; m = np.r_[d[0], [(3 * (h[i] + h[i - 1])) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i]) for i in range(1, len(d))], d[-1]]; i = np.clip(np.searchsorted(x, y, 'right') - 1, 0, len(h) - 1); t = (y - x[i]) / h[i]
    return (2 * t ** 3 - 3 * t ** 2 + 1) * v[i] + (t ** 3 - 2 * t ** 2 + t) * h[i] * m[i] + (3 * t ** 2 - 2 * t ** 3) * v[i + 1] + (t ** 3 - t ** 2) * h[i] * m[i + 1]
def want(im, s): y = enc(lin(im) @ W); m = im.max(2); g = 1 + np.where(m < 192, (1 - s) * (192. - m) ** 2 / 92160, 0); return np.clip((im * g[..., None] + 14.025) * ((y + s * (curve(y) - y) + 14.025) / (y + 14.025))[..., None] - 14.025, 0, 255)
G154 = np.array([4096 + (((((192 - m) ** 2 if m < 192 else 0) * 8192 + 92160) * 0x16c16c17 >> 32) >> 14) for m in range(256)]); LIFT = np.array([(m * int(G154[m]) + 2048) >> 12 if m < 192 else m for m in range(256)]); BACK = np.array([np.argmin(np.abs(LIFT - v)) for v in range(256)])
def lift(im): m = im.max(2); return np.where(((m > 0) & (m < 192))[..., None], (im.astype(np.int64) * G154[m][..., None] + 2048) >> 12, im).astype(np.uint8)
def unlift(im): m = im.max(2); k = BACK[m] / np.maximum(m, 1); return np.ascontiguousarray(np.clip(np.where((m < 192)[..., None], im * k[..., None], im) + .5, 0, 255).astype(np.uint8))
def place(rng, h, w, dark, black=4):
    """patches over a bright ground; a share of dark ones"""
    a = np.empty((h, w, 3), np.float32); a[:] = rng.uniform(110, 170, 3); n = int(w * dark); a[:, :n] = rng.uniform(12, 34, 3)
    for _ in range(120): y, x, p, q = rng.integers(0, h), rng.integers(0, w), rng.integers(8, h // 6), rng.integers(8, w // 8); a[y:y + p, x:x + q] = rng.uniform(12, 40, 3) if x < n else rng.uniform(85, 240, 3)
    a[h // 2:h // 2 + 40, w // 3:w // 3 + 60] = black; return np.clip(a + rng.normal(0, 1.2, a.shape), 0, 255).astype(np.uint8)


if __name__ == '__main__':
    elf = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.so') else T + '/libx96tone520.so'
    if not Path(elf).exists(): subprocess.run(['sh', str(HERE.parent / 'native/build.sh'), elf], check=True)
    need = subprocess.run(['llvm-readelf-18', '-dW', elf], check=True, capture_output=True, text=True).stdout + subprocess.run(['llvm-nm-18', '-uD', elf], check=True, capture_output=True, text=True).stdout; ok('the library needs no other and asks for nothing', 'NEEDED' not in need and ' U ' not in need and 'RELA' not in need)
    L = Tone(elf); ok('ways in: %s' % sorted(L.sym), sorted(L.sym) == ['decide', 'said', 'start', 'step']); rng = np.random.default_rng(520)
    for dark, what in ((.1, 'a bright scene'), (.27, 'in between'), (.5, 'a dark scene')):
        b, a = guarded(1031, 1543, 5); a[:] = place(np.random.default_rng(5), 1031, 1543, dark); im = a.copy(); c = b.copy(); s, d, k = L.tone(a); rows = np.lib.stride_tricks.as_strided(b[64:], (1031, 3 * 1543 + 5), (3 * 1543 + 5, 1)); whole = np.all(b[:64] == 0x5a) and np.all(b[-64:] == 0x5a) and np.all(rows[:, -5:] == 0x5a)
        if dark == .5: ok('%s (%.3f of it in the dark): bit for bit untouched, 154 has it' % (what, d), s == 0 and np.array_equal(b, c)); continue
        e = a - want(im, s); ok('%s (%.3f in the dark): %.0f %% of the curve; against exact numbers: mean %.3f, worst %.2f' % (what, d, 100 * s, e.mean(), np.abs(e).max()), (s == 1 if dark == .1 else 0 < s < 1) and abs(e.mean()) < .05 and np.abs(e).max() < 2.6 and whole, (s, whole))
        q = np.frombuffer(c.tobytes(), np.uint8).copy(); z = np.lib.stride_tricks.as_strided(q[64:], (1031, 1543, 3), (3 * 1543 + 5, 3, 1)); L.tone(z, order=(1, 0)); ok('   the other half first: the same picture', np.array_equal(q, b))
    v = [(x, *L.tone(place(np.random.default_rng(9), 700, 1000, x))[:2]) for x in np.arange(0, .6, .03)]; ok('by the dark part: ' + ' '.join('%.2f:%.0f' % (d, 100 * s) for _, s, d in v), v[0][1] == 1 and v[-1][1] == 0 and all(p[1] >= q[1] for p, q in zip(v, v[1:])))
    f = place(np.random.default_rng(3), 700, 1000, .1); v = [L.tone(np.maximum(f, x).astype(np.uint8))[0] for x in range(4, 60, 4)]; w_ = [L.tone(np.maximum(f, x).astype(np.uint8), haze=0)[0] for x in range(4, 60, 4)]; ok('haze (darkest places from 4 to 56): ' + ' '.join('%.0f' % (100 * x) for x in v) + ' %; with 519 switched off all of it', v[0] == 1 and v[-1] == 0 and all(p >= q for p, q in zip(v, v[1:])) and min(w_) == 1, w_)
    v = [L.tone(f.copy(), day=x)[0] for x in (0, 3, 25, 50, 75, 100, 250)]; ok('less daylight, less of it: %s' % v, v == [0, 0, .25, .5, .75, 1, 1])
    g = np.repeat(np.arange(256, dtype=np.uint8)[None, :, None], 3, 2).repeat(16, 1).repeat(1024, 0).copy(); im = g.copy(); s, d, _ = L.tone(g, haze=0); m = np.array([g[:, 16 * i:16 * i + 16].mean() for i in range(256)]); ok('greys: %.0f %%, lighter stays lighter, no place where levels fall together: smallest step %.2f, largest %.2f' % (100 * s, np.diff(m).min(), np.diff(m).max()), s > 0 and np.diff(m).min() > .5 and np.diff(m).max() < 1.6)
    sky = np.empty((900, 1200, 3), np.float32); sky[:] = np.linspace(0, 1, 1200)[None, :, None] * np.array([28, 22, 10]) + np.array([163, 189, 217]); sky = np.floor(sky + rng.random((900, 1200, 1))).astype(np.uint8); im = sky.copy(); s = L.tone(sky, haze=0)[0]; k = np.ones(64) / 64; q = lambda x: np.convolve(x[..., 1].mean(0), k, 'valid'); ok('a blue sky: %.0f %%, no steps in it (largest from one column to the next %.3f, before %.3f)' % (100 * s, np.abs(np.diff(q(sky))).max(), np.abs(np.diff(q(im))).max()), np.abs(np.diff(q(sky))).max() < 2 * np.abs(np.diff(q(im))).max() + .02)
    for t, q in (('too small', (200, 300, 3, 900, 1)), ('RGBA', (2000, 1500, 4, 8000, 1)), ('row shorter than the picture', (2000, 1500, 3, 5000, 1)), ('planes', (2000, 1500, 1, 2000, 9))): ok('left alone: ' + t, L.call('start', 0x7f0000000000, *q) == 1 and L.call('step', 0, 0) == 0 and L.call('decide', 100, 1) == 0 and L.call('step', 2, 1) == 0)
    for f in [x for x in sys.argv[1:] if not x.endswith('.so')]:
        im = unlift(cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)); a = im.copy(); z = L.steps; s, d, b = L.tone(a); q = lambda x: np.percentile(enc(lin(cv2.resize(x, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA)) @ W), [5, 25, 50, 75, 95]).round(0).astype(int)
        print('    ', Path(f).name[4:19], '%.3f in the dark, darkest %d: %.0f %% new' % (d, b, 100 * s), '| 519', q(lift(im)), '520', q(a if s else lift(im)), '| %.0f instructions a pixel' % ((L.steps - z) / im.shape[0] / im.shape[1]), '| as in 519' if not s and np.array_equal(a, im) else ''); np.save('/tmp/arm520_%s.npy' % Path(f).name[4:19], a)
    print('instructions seen:', len(L.seen)); print('ALL OK' if not N.bad else 'WRONG: %s' % N.bad); sys.exit(bool(N.bad))
