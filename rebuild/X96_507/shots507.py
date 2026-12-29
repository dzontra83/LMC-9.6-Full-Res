"""Host check for X96_507 on the phone model of ../X96_505/verify505.py: whole photos through the compiled classes of the finished APK and GCam's own frame code. How photos are taken is as in 506, frame for frame, four lenses,
normal and HDR+ Enhanced, outdoors, lamps, by chance; and the press notes how much of the cloud step the photo gets.
python3 shots507.py SMALI5_506 SMALI5_507 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3, classes4 as smali)"""
import math, random, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_505'))

from verify505 import *
import smalivm
CLICK = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'


def real(d, gcam):
    class K(day(d, gcam)):
        """the light at the press comes from X96Glow497 itself (the older models leave it out); the shutter is pressed as GCam does it: acquire.apply("acquire")"""
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Glow497;' and name in ('press', 'lit', 'look'): return s.call(cls + '->' + sig, *v)
            if cls == 'Ljava/lang/Math;' and name == 'round' and params == ['D']: return math.floor(smalivm.b2d(v[0]) + .5)
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def click(s, vf): s.view(vf); s.call(CLICK, Obj('Lacquire;'), 'acquire', None)
    return K


A, B = (real(d, sys.argv[3:]) for d in sys.argv[1:3]); got = lambda p: p.static.get('LX96Fine507;->day:I')
SUN = {'3': ((3243403, 50), (640969, 50), .64, 6.28), '4': ((1200000, 50), (420000, 72), .42, 3.27), '5': ((21200000, 50), (6038000, 50), 6.04, 42.5), '9': ((21200000, 50), (6038000, 50), 6.04, 42.5)}
def pair(lens, he, set_, vf, pl, w, r, **k):
    o = []
    for K in A, B: p = K(lens=lens); p.lamp = 6; p.blown = 90000; set_(p); p.click(vf); o.append((p, p.press(he, [pl] * (20 if he else 2), vf, w, r, **k), [round(t, 5) for t in p.tet]))
    (p, x, s), (q, y, t) = o; return same(x, y) and s == t and p.st[:5] == q.st[:5] and p.st[28] == q.st[28] and p.reference(r / 3) == q.reference(r / 3), got(q), y, p, q
for lens in '3459':
    for he in 0, 1:
        for rb, want in (1.4, 100), (1.05, 50), (.96, 5), (.6, 0):
            g, n, y, p, q = pair(lens, he, lambda p: setattr(p, 'rb', rb), *SUN[lens], ev=0); ok('%s%s, red / blue %.2f: as 506, %d frames; clouds %s %%' % (NAME[lens], ', HDR+E' if he else '', rb, y['frames'], n), g and abs(n - want) <= 1)
rnd = random.Random(507)
for lens in '3459':
    g = []
    for i in range(8):
        iso = int(math.exp(rnd.uniform(math.log(UNIT[lens]), math.log(6400)))); et = max(rnd.choice((16666667, 19999998, 29999993, 33333333, 40000000, 50000000)), int(1.55e9 / iso)); tet = et / 1e6 * iso / UNIT[lens]; w = tet * 2 ** rnd.uniform(-1.5, .3); r = w * 2 ** rnd.uniform(0, 3)
        def s_(p, a=(rnd.choice((0, 5000, 90000)), rnd.choice((.55, .8, 1.3)), rnd.random() < .3, rnd.random() < .3)): p.blown, p.rb, p.tapped, p.nface, p.size = a[0], a[1], a[2], int(a[3]), .003
        k, n, *_ = pair(lens, i % 2, s_, (et, iso), (min(et, 40000000), iso), w, r); g.append(k and n == 0)
    ok('%s, 8 evenings by chance: frame for frame as 506, no clouds' % NAME[lens], all(g), g)
p = B(lens='3'); p.lamp = 6; p.blown = 90000; p.rb = 1.4; s = SUN['3']; p.click(s[0]); p.press(0, [s[1]] * 2, s[0], s[2], s[3], ev=0); a = got(p); p.rb = .55; p.click((29999993, 4000)); p.press(0, [(66666667, 905)] * 2, (29999993, 4000), 1206., 3000.); ok('outdoors, then a lamp: noted anew at every press', (a, got(p)) == (100, 0), (a, got(p)))
print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
