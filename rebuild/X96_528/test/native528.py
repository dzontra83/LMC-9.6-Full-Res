"""The finished ARM code of X96_528's native part (native/ae528.c), run here through ../../X96_516/test/arm2c.py on GCam's own library in memory: all 31 checks of ../../X96_517/test/native517.py on it, then the calmer room.
python3 native528.py libgcastartup.so [libx96cfa187.so of 528]     needs clang, llvm-objdump, numpy, opencv"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; T517 = HERE.parent.parent / 'X96_517/test'; sys.dont_write_bytecode = True; sys.path.insert(0, str(T517))
import native517 as M
from native517 import *

if __name__ == '__main__':
    new, old = Lib517('X96_528'), Lib517('X96_517')
    if len(sys.argv) > 2: b = Path(sys.argv[2]).read_bytes(); ok('the library of the APK holds exactly this code', b[0x29900:0x29900 + len(new.bin)] == new.bin)
    s = (T517 / 'native517.py').read_text(); assert s.count("lib('X96_517')") == 1; r = subprocess.run([sys.executable, '-c', "import sys; sys.argv = ['x', %r]; sys.path.insert(0, %r); __file__ = %r\n" % (sys.argv[1], str(T517), str(T517 / 'native517.py')) + s.replace("lib('X96_517')", "lib('X96_528')")], capture_output=True, text=True)
    n = r.stdout.count('\nok') + r.stdout.startswith('ok'); ok("517's own checks on it: %d right" % n, r.returncode == 0 and n >= 30 and 'FAIL' not in r.stdout and 'ALL OK' in r.stdout, r.stdout[-1500:], r.stderr[-1500:])
    for l in (new, old): a = l.d(0x484, l.L), l.d(0x490, l.L), l.d(0x490, l.L), l.d(0x484, l.L); ok("goes into GCam's library: %s" % (a,), a == (1, 1, 2, 2))
    # white, room: GCam's final short and long; T: the brightness it wants for the highlights; ideal: the long one before the EV offset and the limits; want: 500's limit
    def room(l, calm, white, long_, T, tet=320.4, want=0, ideal=None, most=0, deep=0, armed=True):
        ideal = ideal or long_; l.ask(want, tet * .75 if armed else 0, tet * 1.02 if armed else 0, most, deep); l.d(0x486, 25, f2i(calm)); return l.base(tet, {0: white * 1.23, 1: 1, 2: T, 11: ideal, 12: 1, 13: 102, 22: 1.16 * ideal, 23: 1}, {1: white, 12: long_, 23: 1.16 * long_})
    r = room(new, 1, 344.6, 593.9, 99.0, want=461.5, ideal=731.2); ok("tonight's gnome on a regular frame: white %.1f, room %.1f -> %.1f ms, %.2f : 1 -> %.2f : 1, told as %.2f and %.2f" % (r[1], 593.9, r[12], 593.9 / 344.6, r[12] / r[1], new.f(30), new.f(31)), abs(r[12] - 593.9 / 1.27) < .01 and abs(r[23] / r[12] - 1.16) < 1e-4 and abs(new.f(30) + 1.27) < 1e-4 and abs(new.f(31) - r[12] / r[1]) < 1e-4 and r[11] == np.float32(731.2) and r[1] == np.float32(344.6), r)
    for what, k, w in (('a lamp in the picture (GR3, 30 Dec 22:09:18)', dict(calm=1, white=60.4, long_=174.7, T=73.5), 174.7), ('the same in GR1, a dark frame with 517\'s limit', dict(calm=1, white=15.1, long_=121., T=73.9, tet=16.6, most=6, deep=1.7), 90.6), ("517's limit goes first, whatever the highlights are like", dict(calm=1, white=9.1, long_=28.1, T=104.5, tet=10, most=6, deep=1.7), 28.1),
                       ('already even, 1.09 : 1 (29 Dec 19:48:31)', dict(calm=1, white=274.9, long_=299.1, T=106.4), 299.1), ('GR3, 29 Dec 19:53:05: 1.43 -> 1.35 : 1', dict(calm=1, white=239.3, long_=341.9, T=99.9), 239.3 * 1.35), ('half of it', dict(calm=.5, white=344.6, long_=593.9, T=120), 593.9 / 1.135), ('highlights half way, 93', dict(calm=1, white=344.6, long_=593.9, T=93), 593.9 / 1.135),
                       ('no lamps (day): 0', dict(calm=0, white=344.6, long_=593.9, T=120), 593.9), ('a face, 85 %% of the viewfinder is more than that (29 Dec 19:48:43)' % (), dict(calm=1, white=709, long_=1466.6, T=104.6, want=1898, ideal=1898), 1466.6), ('that limit part of the way', dict(calm=1, white=344.6, long_=593.9, T=120, want=658, ideal=731.2), 593.9 * .9), ('that limit for a frame of another light: not asked', dict(calm=1, white=344.6, long_=593.9, T=120, want=5000, armed=False), 593.9 / 1.27)):
        r = room(new, **k); ok('%s: %.1f -> %.1f ms' % (what, k['long_'], r[12]), abs(r[12] - w) < .02 + 1e-4 * w and abs(r[23] / r[12] - 1.16) < 1e-4, w, r)
    r = new.base(320, {1: 1, 2: 120, 11: 700, 12: 1}, {1: 344, 12: 594}, plan=True); ok('the plan and the viewfinder: untouched', r[12] == 594)
    rnd = np.random.default_rng(528); same = bad = cut = 0
    for k in range(1500):
        w, lo, T, t = (float(np.float32(v)) for v in (10 ** rnd.uniform(0, 3), 10 ** rnd.uniform(0, 3.5), rnd.uniform(40, 170), 10 ** rnd.uniform(0, 3))); mo = float(rnd.choice((0, 0, 0, 6, 12))); de = 1.5 if mo == 6 else 0; id_ = lo * rnd.uniform(1, 1.6); wa = float(rnd.choice((0, id_ * rnd.uniform(.3, 1.3)))); k_ = dict(white=w, long_=lo, T=T, tet=t, want=wa, ideal=id_, most=mo, deep=de)
        a, b = room(new, 0, **k_), room(old, 0, **k_); same += (a == b).all() and new.f(30) == old.f(30) and new.ideal == old.ideal; c = float(rnd.choice((1, rnd.uniform(.05, 1)))); r = room(new, c, **k_)
        if mo: want = b[12]
        else: ide = max(id_, wa); f = max(1.35 * w / lo, 1 / (1 + .27 * c * min(1, max(0, (T - 88) / 10))), wa / ide); want = lo * min(1, f)
        bad += abs(r[12] - want) > 2e-4 * want or r[1] != np.float32(w); cut += r[12] < .999 * lo and not mo
    ok('switched off (0): 1500 results as in 517, bit for bit', same == 1500, same); ok('1500 with it: as the rule says, %d of them darker, never more than 1.27 times, the white never touched' % cut, bad == 0 and cut > 200, bad)
    s = lambda x: [float(room(new, 1, 344.6, 593.9, T)[12]) for T in x]; v = s(np.arange(80, 110, .25)); ok('no steps along the highlights: at most %.1f %% between two photos 0.25 apart' % (100 * max(abs(a / b - 1) for a, b in zip(v, v[1:]))), max(abs(a / b - 1) for a, b in zip(v, v[1:])) < .01 and v[0] > v[-1])
    print('ALL OK' if not N.BAD else 'FAIL: %s' % N.BAD); os._exit(bool(N.BAD))
