"""The native part of X96_505 with GCam's own library in an emulator: everything 490 (with 484 and 485) was checked with, then the new limit: Martin's photos of 28 Dec with a dark frame as reference, and the old code against the new
one where the limit is not asked for.   python3 -B native505.py NEW/libx96cfa187.so libgcastartup.so OLD/libx96cfa187.so"""
import random, struct, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent.parent
new, gcam, old = sys.argv[1:4]
r = subprocess.run([sys.executable, '-B', R / 'X96_490/test/native490.py', new, gcam], capture_output=True, text=True); print('490 with its parents:', r.stdout.strip().split('\n')[-1], r.stdout.count('ok   '), 'checks'); good = r.returncode == 0
src = (R / 'X96_485/test/native485.py').read_text().split('\n'); src = '\n'.join(src[:next(k for k, l in enumerate(src) if l.startswith('def put(v)'))])


def bench(lib):
    sys.argv[1:3] = [lib, gcam]; g = {'__name__': 'x', '__file__': str(R / 'X96_485/test/native485.py')}; exec(src, g); assert g['d'](0x484) == 1; return g
A, B = bench(new), bench(old); f = lambda v: struct.unpack('<i', struct.pack('<f', v))[0]
def ask(g, want, lo, hi, most):
    for i, v in (1, 0), (2, want), (28, most), (0, lo), (1, hi): g['d'](0x486, i, f(v))
def ok(t, c, *m):
    global good; print('ok   ' if c else 'FAIL ', t, *m); good &= bool(c)


#         photo      measured short, long, EV; regular frames; plan's long
MARTIN = (('150619', .26, 1.51, 0, .539, 2.19), ('151129', .26, 4.54, 0, .641, 6.28), ('151142', .31, 7.42, -.3, .781, 9.42))
for n, s, l, ev, tet, room in MARTIN:
    under = 1.2265 if n != '150619' else 1.1
    ask(A, 0, 0, 0, 0); was, t = A['run'](s, l, ev, tet / under, tet * 26.5)
    for part in 1.75, 3:
        u = tet / part; ask(A, room * .5, u * .75, u * 1.02, 12); r, t = A['run'](s, l, ev, u / under, u * 26.5); e = 2 ** ev; low = u / under
        want_s = min((max(s * e, low), max(s, low)), key=lambda x: abs(x - r[1])); want_l = min(max(l, room * .5) * e, 12 * want_s)              # an EV below 0 goes to the ground alone when the two are far apart
        ok('%s, reference 1/%.2f: white %.2f -> %.2f ms (%.2f stops more sky), ground %.2f -> %.2f (%.2f stops), %.1f : 1' % (n, part, was[1], r[1], __import__('math').log2(was[1] / r[1]), was[3], r[3], __import__('math').log2(r[3] / was[3]), r[3] / r[1]),
           abs(r[1] / want_s - 1) < .03 and abs(r[3] / want_l - 1) < .03 and abs(r[5] / r[3] - r[4] / r[2]) < .02)
ask(A, 0, 0, 0, 0)
rnd = random.Random(505); same = 0
for k in range(400):
    s = 10 ** rnd.uniform(-1, 3.3); l = s * 2 ** rnd.uniform(-1, 5); t = s * 2 ** rnd.uniform(-2, 2); q = (s, l, rnd.choice((0, -.3, .5, 1, -1)), t / rnd.choice((1.1, 1.2265)), t * 26.5); w = rnd.choice((0, l * rnd.uniform(.5, 3))); lo, hi = rnd.choice(((0, 0), (t * .75, t * 1.02), (t * 2, t * 3)))
    ask(B, w, lo, hi, 0); ask(A, w, lo, hi, 0); a, b = A['run'](*q), B['run'](*q); same += a == b and A['run'].kept == B['run'].kept
    if k % 4 == 0: p = (s, l, q[2], 0, 0); ask(A, w, lo, hi, 12); same += A['run'](*p, plan=True) == B['run'](*p, plan=True) and (lo <= q[3] < hi or A['run'](*q) == b)
ok('without the limit, for other frames and in the plan: digit by digit as in 504, %d of 500' % same, same == 500)
print('ALL OK' if good else 'FAIL'); sys.exit(not good)
