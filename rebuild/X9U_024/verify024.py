"""Host check for X9U_024 on the phone model of ../X9U_021/verify021.py, with a camera whose gain begins at ISO 100 whatever is asked for (as DB's logs of 27 and 28 Dec show). DB's four lamp photos that asked for less, lamps by
chance on every lens in both modes: what is asked for, what light is there, what GCam is told, and the noise of the dark frames; photos without dark frames, scenes that never went under ISO 100 and the off file: as 023.
python3 verify024.py SMALI5_023 SMALI5_024 GCAM_SMALI..."""
import math, os, random, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019', 'X9U_020', 'X9U_021': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
from verify021 import *
import verify018 as V, verify021 as N
from verify018 import END, REAL, troubles, i2f
OFF24 = 'x9u_iso100_024_off.txt'; AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'


def phone(d, gcam):
    class K(N.phone(d, gcam)):
        def seen(s, r):
            """per frame that GCam got: shutter ms, ISO asked for, light in its RAW, light GCam is told, noise factor of S and O it is told over the phone's own for that ISO"""
            live = dict(s.live); o = []
            for m, ts, prw, g in r['got']:
                if ts not in live: continue
                q = live[ts]; e, i = s.keyms(q), s.iso(q); told, noise = s.tell(m); p = s.arr('Landroid/util/Pair;', [Obj('Landroid/util/Pair;', first=Box('Double', 1e-3), second=Box('Double', 1e-5))])
                n = s.call('LX96Dark483;->noise(Ljava/lang/Object;)Ljava/lang/Object;', p); f = [n.a[0].f[k].v for k in ('first', 'second')]
                o.append((round(e, 2), i, e * max(100, min(i, END[s.real])) / 100, s.rd(m, 'SENSOR_EXPOSURE_TIME').v / 1e6 * told, round(f[0] / 1e-3, 2), round(f[1] / 1e-5, 2)))
            return o
    return K


def text(z): return '; '.join('%d x %g ms ISO %d, light %.1f, told %.1f, noise x %g' % (z.count(q), q[0], q[1], q[2], q[3], q[4]) for q in sorted(set(z), key=lambda q: q[2]))


if __name__ == '__main__':
    A, B = phone(sys.argv[1], sys.argv[3:]), phone(sys.argv[2], sys.argv[3:]); ORDER = ('order', 'frames', 'late', 'none', 'first', 'last', 'back')
    for name, lens, vf, plan, white, room, blown in (('1x 15:59:11', '3', (29607771, 841), [(30000000, 139)] * 20, 42.0, 292.7, 23945), ('1x 16:03:22', '3', (29988933, 962), [(30000000, 195)] * 20, 58.7, 365.6, 20850),
                                                     ('1x 16:09:27', '3', (19992623, 612), [(10000000, 203)] + [(20000000, 201)] * 19, 40.4, 156.3, 18160), ('10x 01:00:41', '9', (9999999, 353), [(10000000, 152)] * 15, 15.2, 65.4, 13953)):
        r = []
        for K, f in (A, ()), (B, ()), (B, (OFF24,)):
            p = K(lens=lens); p.files.update(f); x = p.press(1, plan, vf, white, room, blown); r.append((p.seen(x), troubles(p, x, len(plan)), [x[k] for k in ORDER], [l for l in x['log'] if 'two dark frames each' in l]))
        (f, e, o, _), (g, h, w, log), (z, _, y, _) = r; print('  %s\n     023: %s\n     024: %s' % (name, text(f), text(g))); [print('     ' + l[l.index('X96_483'):][:230]) for l in log]
        ok(name + ': 023 as in the log (ISO under 100, told too little light)', min(x[1] for x in f) < 95 and max(x[2] / x[3] for x in f) > 1.3 and not e, e); ok(name + ': 024 no fault, nothing under ISO 100, GCam is told what is there', not h and min(x[1] for x in g) >= 100 and max(abs(x[2] / x[3] - 1) for x in g) < .015, h)
        full = max(x[2] for x in g); own = [x for x in g if x[:2] == (10, 203)]; d = [x for x in g if x[2] < .75 * full and x not in own]; ok(name + ': 4 or 2 dark frames of ours, whole flickers of the lamp, noise told x 2.5; the others as they are', len(d) == (4 if own else 2) and all(abs(x[0] / 10 - round(x[0] / 10)) < .01 and x[4] == 2.5 and x[5] <= 2.5 for x in d) and all(x[4] == 1 for x in g if x not in d)); ok(name + ': regular frames as in 023', {x[:2] for x in g if x[2] > .75 * full} == {(plan[-1][0] / 1e6, plan[-1][1])} == {x[:2] for x in f if x[1] == plan[-1][1]})
        ok(name + ': off file, as 023 frame for frame', z == f and y == o)
    rnd = random.Random(int(os.environ.get('SEED', 24)))
    for lens in '3459':
        for he in 1, 0:
            wrong, low, same, dark, n = [], 0, 0, 0, int(os.environ.get('N', 14))
            for k in range(n):
                vf = (rnd.choice((8333333, 10000000, 19992623, 29607771, 50000000)), rnd.randrange(150, 3000)); et = rnd.choice((10000000, 16666667, 20000000, 30000000, 40000000)); iso = max(100, min(1600, int(vf[0] * vf[1] * 2 ** rnd.uniform(-1.6, .3) / et)))
                plan = [(et, iso)] * (20 if he else 2); white = et * iso / 1e8; room = white * rnd.uniform(1.3, 8); r = []
                for K in A, B: p = K(lens=lens); x = p.press(he, plan, vf, white, room, rnd.randrange(600, 30000)); r.append((p.seen(x), troubles(p, x, 20 if he else 17), [x[j] for j in ORDER]))
                (f, e, o), (g, h, w) = r; line = '%s %s viewfinder %s plan %s room / white %.1f: 023 %s | 024 %s' % (NAME[lens], he, vf, (et, iso), room / white, text(f), text(g)); full = max(x[2] for x in g); d = [x for x in g if x[2] < .75 * full]; dark += bool(d)
                if h or min(x[1] for x in g) < 100 or max(abs(x[2] / x[3] - 1) for x in g) > .015 or any(x[4] <= 1 or x[5] > x[4] for x in d): wrong.append((line, h))
                if min(x[1] for x in f) < 100: low += 1
                else:
                    same += 1
                    if [x[:4] for x in f] != [x[:4] for x in g] or o != w: wrong.append(('not as in 023: ' + line, h))
            ok('%s %s, %d lamps by chance: never under ISO 100, told right, dark frames noise told higher' % (NAME[lens], 'HDR+E' if he else 'normal', n), not wrong, '%d with dark frames, %d went under ISO 100 in 023, the other %d as in 023' % (dark, low, same)); [print('         ', x) for x in wrong[:4]]
            wrong, low, was = [], 0, 0
            for k in range(n):
                vf = (rnd.choice((500000, 2000000, 4196559, 8333333, 10000000, 16666667)), rnd.randrange(100, 700)); et = rnd.choice((500000, 1000000, 2383332, 4196559, 8333333, 10000000, 16666667)); iso = max(100, min(800, int(vf[0] * vf[1] * 2 ** rnd.uniform(-1.6, .3) / et))); plan = [(et, iso)] * (20 if he else 2); r = []
                for K in A, B: p = K(lens=lens); x = p.photo(he=he, plan=plan, vf=vf); r.append((p.seen(x), troubles(p, x, 20 if he else 17), [x[j] for j in ORDER]))
                (f, e, o), (g, h, w) = r; line = '%s %s viewfinder %s plan %s: 023 %s | 024 %s' % (NAME[lens], he, vf, (et, iso), text(f), text(g)); was = max(was, max(x[2] / x[3] for x in f))
                if h or min(x[1] for x in g) < 100 or max(abs(x[2] / x[3] - 1) for x in g) > .015: wrong.append((line, h))
                if min(x[1] for x in f) < 100:
                    low += 1
                    if max(x[2] for x in g) > 1.02 * max(x[3] for x in f): wrong.append(('more light than planned: ' + line, h))
                elif [x[:4] for x in f] != [x[:4] for x in g] or o != w: wrong.append(('not as in 023: ' + line, h))
            ok('%s %s, %d photos in good light by chance: never under ISO 100, the light that was planned' % (NAME[lens], 'HDR+E' if he else 'normal', n), not wrong, '%d went under ISO 100 in 023, with up to %.1f times the light GCam was told; the others as in 023' % (low, was)); [print('         ', x) for x in wrong[:4]]
            r = []
            for K in A, B: p = K(lens=lens); p.photo(he=he); x = p.photo(he=he); r.append((p.seen(x), [x[k] for k in ORDER], troubles(p, x, 20 if he else 17)))
            ok('%s %s, no lamp: as in 023' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0] == r[1] and not r[1][2], r[1][2])
    p = B(lens='3'); x = p.photo(he=0); m = x['got'][0][0]; s = p.rd(m, 'SENSOR_SENSITIVITY').v; ok('a 50 MP frame that comes with ISO 60 all the same: GCam is told gain 1, noise as at ISO 100', [round(v, 3) for v in p.tell(m, 60)] == [1.0, 100], p.tell(m, 60)); q = B(lens='3'); q.files.add(OFF24); x = q.photo(he=0); ok('   off file: as 023', round(q.tell(x['got'][0][0], 60)[0], 3) == .6)
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
