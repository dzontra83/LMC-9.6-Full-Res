"""The finished ARM code of X96_530's native part (native/ae530.c), run here through ../../X96_516/test/arm2c.py on GCam's own library in memory: all checks of ../../X96_528/test/native528.py (and with them those of 517) on it, then the
photo that is laid on a frame with half the light and planned as on the regular one.
python3 native530.py libgcastartup.so [libx96cfa187.so of 530]     needs clang, llvm-objdump, numpy, opencv"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; T528, T517 = (HERE.parent.parent / q for q in ('X96_528/test', 'X96_517/test')); sys.dont_write_bytecode = True; sys.path.insert(0, str(T517))
import native517 as M
from native517 import *


class Plan(Lib517):
    """GCam's "finalise the exposure" as its report describes it: both wishes times 0.8123 (his EV), not under the lower and not over the upper limit, the long one not under the short one"""
    own = False
    def out(s, p, pc):
        if s.own and pc - s.L == FINAL:
            r = np.ctypeslib.as_array(C.cast(p[0].x[3], C.POINTER(C.c_float)), (2,)); t = s.taken; s.lim = r.copy(); q = t.copy(); q[1] = np.clip(t[0] * np.float32(.8123), *r); q[12] = max(np.clip(t[11] * np.float32(.8123), *r), q[1]); q[23] = 1.16 * q[12]; s.result = q.astype(np.float32)
        return super().out(p, pc)


if __name__ == '__main__':
    new, old = Plan('X96_530'), Plan('X96_528')
    if len(sys.argv) > 2: b = Path(sys.argv[2]).read_bytes(); ok('the library of the APK holds exactly this code', b[0x29900:0x29900 + len(new.bin)] == new.bin)
    s = (T528 / 'native528.py').read_text(); assert s.count("Lib517('X96_528')") == 1 and s.count("\"lib('X96_528')\")") == 1; s = s.replace("Lib517('X96_528')", "Lib517('X96_530')").replace("\"lib('X96_528')\")", "\"lib('X96_530')\")")
    r = subprocess.run([sys.executable, '-c', 'import sys; sys.argv = ["x", %r]; sys.path.insert(0, %r); __file__ = %r\n' % (sys.argv[1], str(T517), str(T528 / 'native528.py')) + s], capture_output=True, text=True); n = r.stdout.count('\nok') + r.stdout.startswith('ok'); ok("528's own checks on it: %d right" % n, r.returncode == 0 and n >= 18 and 'FAIL' not in r.stdout and 'ALL OK' in r.stdout, r.stdout[-1500:], r.stderr[-1500:])
    for l in (new, old): a = l.d(0x484, l.L), l.d(0x490, l.L), l.d(0x490, l.L), l.d(0x484, l.L); ok("goes into GCam's library: %s" % (a,), a == (1, 1, 2, 2)); l.own = True
    def photo(l, tet, short, long_, T, calm, up=0, floor=0, want=None, armed=True):
        """tet: light of the reference frame; short, long_: GCam's wishes; up: as X96Bright530.keep hands it over; want: as 484 asks on a dark frame (None: a regular one; with a floor 500's)"""
        arm = armed and (up or want is not None or floor); l.ask(floor if up or want is None else want, tet * .75 if arm else 0, tet * 1.02 if arm else 0, -up if up else 0, 0); l.d(0x486, 25, f2i(calm)); return l.base(.9009 * tet, {0: short, 1: 1, 2: T, 11: long_, 12: 1, 13: 102, 22: 1.16 * long_, 23: 1}, {}).copy()
    a = photo(new, 322, 143.06, 298.48, 70.4, 1); ok('1 Jan 06:37 on the regular frame: white %.2f, room %.2f ms, as in the report' % (a[1], a[12]), abs(a[1] - 290.06) < .1 and abs(a[12] - 290.06) < .1)
    b = photo(new, 161, 143.06, 298.48, 70.4, 1); ok('   on the 1/2 frame, GCam left alone: %.1f and %.1f' % (b[1], b[12]), b[1] < 150 and abs(b[12] - 242.5) < .3)
    c = photo(new, 161, 143.06, 298.48, 70.4, 1, up=2); ok('   on the 1/2 frame with 530: %.2f and %.2f; the limit GCam saw %.2f' % (c[1], c[12], new.lim[0]), np.allclose(a, c, rtol=2e-6) and abs(new.lim[0] - 290.09) < .1)
    rnd = np.random.default_rng(530); far = 0; cut = 0; same = 0
    for k in range(2000):
        f = float(np.float32(rnd.uniform(1.3, 2.7))); reg = 10 ** rnd.uniform(1, 3.2); k_ = dict(short=reg * 2 ** rnd.uniform(-3, 2), long_=reg * 2 ** rnd.uniform(-2, 3), T=rnd.uniform(50, 160), calm=float(rnd.choice((1, rnd.uniform(.5, 1)))), floor=float(rnd.choice((0, 0, reg * 2 ** rnd.uniform(-1, 1.5)))))
        a = photo(new, reg, **k_); u = new.f(30), new.f(31); c = photo(new, reg / f, up=f, **k_); v = new.f(30), new.f(31); far += not np.allclose(a, c, rtol=3e-5) or not np.allclose(u, v, rtol=3e-5); cut += v[0] < 0
        d = dict(k_); d['want'] = float(rnd.choice((0, reg * rnd.uniform(.3, 2)))); x, y = (photo(l, reg / f, **d) for l in (new, old)); same += (x == y).all() and new.f(30) == old.f(30)
    ok('2000 photos on a frame with 1/1.3 to 1/2.7 of the light: planned as on the regular one, also where 528 takes the room down (%d) and with faces' % cut, far == 0 and cut > 200, far); ok('   not asked for: as in 528, bit for bit', same == 2000, same)
    r = new.base(145, {0: 143, 1: 1, 2: 70, 11: 298, 12: 1}, {}, plan=True); ok('the plan and the viewfinder: the limit untouched', abs(new.lim[0] - 145) < 1e-3); new.ask(0, 161 * .75, 161 * 1.02, -2, 0); new.base(290, {0: 143, 1: 1, 2: 70, 11: 298, 12: 1}, {}); ok('a reference frame of another light: the limit untouched', abs(new.lim[0] - 290) < 1e-3)
    new.ask(0, 75, 102, -2.7, 0); lo = np.array([90, 200, 0, 0], np.float32); new.taken = np.zeros(28, np.float32); new.taken[[0, 2, 11]] = 50, 70, 60; at = FREE + 16; new.call(new.word(at + 8) | new.word(at + 12) << 32, 1, 2, 3, addr(lo), 4, addr(new.taken)); ok("never over GCam's upper limit, and its own number is put back", new.lim[0] == 200 and lo[0] == 90 and lo[1] == 200, new.lim, lo)
    print('ALL OK' if not N.BAD else 'FAIL: %s' % N.BAD); os._exit(bool(N.BAD))
