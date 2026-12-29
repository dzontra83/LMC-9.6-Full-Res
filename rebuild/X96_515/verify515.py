"""Host check for X96_515 on the phone model of ../X96_505/verify505.py: the compiled classes of the finished APK. Outdoors at dusk or not: his photos of 29 Dec, 127 looked at scenes with the distance in focus, every lens and light; EV offsets;
the planned ground holds; off files; everything else and all frames as 514 (rooms, lamps, day: as 513).
python3 verify515.py SMALI5_513 SMALI5_514 SMALI5_515 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3 as smali)"""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in ('X96_500', 'X96_505'): sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify505 as W
from verify505 import *
AE = 'Lcom/google/googlex/gcam/AeShotParams;'; AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'; DUSK, PLAIN = 'x96_dusk514_off.txt', 'x96_shade503_off.txt'


def phone(d, gcam):
    Q = W.day(d, gcam)

    class K(Q):
        far, af = 0.0007, 4                              # distance in focus (1 / m), state of the autofocus
        def __init__(s, *a, **k): super().__init__(*a, **k); s.jni = []
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls.endswith('GcamModuleJNI;') and name.startswith('AeShotParams'): s.jni.append((name, v[0], round(i2f(v[-1]) if isinstance(v[-1], int) else v[-1], 2))); return 0
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def frame(s, vf): o = super().frame(vf); o.f['keys'].update({'LENS_FOCUS_DISTANCE': None if s.far is None else Box('Float', s.far), 'CONTROL_AF_STATE': Box('Integer', s.af)}); return o
        def tell(s, name, *a):
            r = super().tell(name, *a)
            if name == 'plan': s.call('LX96Corner502;->plan(Ljava/lang/Object;)V', Obj(AE, a=0x7000))
            return r
        def bias(s, light, rb, far=.0007, wait=0, slider=0.0):
            """GCam plans the exposure: what is it told, and our exposure offset"""
            s.rb, s.far = rb, far; light = int(light); s.view((max(1, light // 100), 100)); s.p.update({'X96VET': Box('Long', light // 100), 'X96VISO': Box('Integer', 100)}); s.t += wait; s.jni = []; r = s.call(AP, s.new('Lacquire;'), Obj(AE, a=0x7000), Box('Float', slider))
            assert all(x[:2] == ('AeShotParams_general_brightness_preference_set', 0x7008) for x in s.jni) and len(s.jni) < 2; return s.jni[0][2] if s.jni else 0, round(r.v - slider, 3)
    return K


if __name__ == '__main__':
    gcam = sys.argv[4:]; O, A, B = (phone(d, gcam) for d in sys.argv[1:4])
    def cam(K, lens, *files, he=1): p = K(lens=lens); p.files.update(files); p.photo(he=he, **({'plan': [(8000000, 100)] * 20} if he else {})); return p
    P = {(l, h): (cam(O, l, he=h), cam(B, l, he=h)) for l in '3459' for h in (0, 1)}; f = lambda l: FACTOR[l]
    #      time, lens, light as the 35 mm sees it, red / blue, dioptres
    HIS = (('15:57 pine', '3', 1.51e9, 1.49, .087), ('16:14:19 bank', '5', 2.4e10, 1.315, .107), ('16:14:36 bus', '5', 3.3e10, 1.316, .104), ('16:27:15', '5', 1.1e10, .93, .058), ('16:27:33 red sky', '5', 4.96e10, 1.193, .070), ('16:28:14 sunset', '3', 2.15e9, 1.213, .0007), ('16:28:25', '3', 5.1e9, 1.21, .0007))
    for n, l, x, c, d in HIS:
        for he in 1, 0:
            a, b = (p.bias(x * f(l), c, d) for p in P[l, he]); day = -.3 if l == '3' and he else 0; ok('%s, %s, %s: ground %d brighter, EV offset as by day' % (n, NAME[l], 'HDR+E' if he else 'normal', 35 if day else 30), a[0] == 0 and b == (35 if day else 30, day), (a, b))
    ok('   told in the log', any('X96_515 outdoors at dusk' in x and DUSK in x for x in P['5', 1][1].lines), [x for x in P['5', 1][1].lines if 'X96_515 outdoors' in x][-1:])
    room, out, lamp = [], [], []
    for t in (R / 'X96_515/test/scenes515.txt').read_text().split('\n'):
        t = t.split()
        if len(t) == 6: a, b = (p.bias(float(t[1]), float(t[2]), float(t[5])) for p in P[t[3], 1]); (lamp if float(t[2]) < .85 else out if t[4] == 'out' else room).append((t[0], t[3], float(t[2]), float(t[5]), a, b))
    ch = lambda q: [x for x in q if x[4] != x[5]]
    ok('%d scenes under lamps: as 513' % len(lamp), not ch(lamp), ch(lamp)[:3]); ok('%d rooms with daylight: as 513 or next to it' % len(room), all(abs(x[4][0] - x[5][0]) <= 2.5 and abs(x[4][1] - x[5][1]) <= .03 for x in room), ch(room)); ok('%d outside: never less than 513, the dim ones in full' % len(out), all(x[5][0] >= x[4][0] for x in out) and all(x[5][0] >= 30 for x in out if x[4][0] == 0 and x[1] != '4'), ch(out))
    L = [0, 1e7, 3.9e8, 6e8, 8.1e8, 1.15e9, 2e9, 5e9, 1e10, 9.9e10, 1.5e11, 2.5e11, 1e12]
    for l in '3459':
        for he in 1, 0:
            p, q = P[l, he]; z = [(p.bias(x * f(l), 1.1), q.bias(x * f(l), 1.1)) for x in L]; ok('%s, %s, far, colour 1.1, by light' % (NAME[l], 'HDR+E' if he else 'normal'), all(b[0] >= a[0] and b[1] >= a[1] for a, b in z) and (l != '4' or all(a == b for a, b in z)) and z[1][0] == z[1][1] and z[-1][0] == z[-1][1] and z[0][0] == z[0][1], [b for a, b in z])
            g = [p.bias(x * f(l), c, d) == q.bias(x * f(l), c, d) for x in L for c, d in ((.5, .0007), (.64, .05), (.74, .09), (1.1, .19), (1.24, .3), (1.1, None), (1.24, None))]; ok('   lamps far away, rooms by day, focus not known: as 513', all(g), g.count(False))
    q = P['5', 1][1]; x = 2e10
    q.bias(x, 1.1, .05); q.af = 1; ok('the focus searches: the last one counts for 5 s', q.bias(x, 1.1, 2.)[0] == 30 and q.bias(x, 1.1, 2., wait=5100)[0] == 0); q.af = 6; ok('nothing in focus: as 513', q.bias(x, 1.1, .001)[0] == 0); q.af = 2; ok('in focus again', q.bias(x, 1.1, .001)[0] == 30)
    q.p['X96CAM'] = '9'; q.lens = '9'; q.af = 1; ok('another lens now, not in focus yet: as 513', q.bias(x, 1.1, .001)[0] == 0); q.p['X96CAM'] = '5'; q.lens = '5'; q.af = 4
    ok('white balance by hand: as 513', (setattr(q, 'awb', 5), q.bias(x, 1.1, .001)[0] == 0, setattr(q, 'awb', 1))[1]); q.p['X96MANUALNS'] = 'x'; ok('shutter by hand: nothing', q.bias(x, 1.1)[0] == 0); del q.p['X96MANUALNS']; ok('the EV slider stays the user\'s', q.bias(x, 1.1, slider=-1.) == (30, 0) and q.bias(x, 1.1, slider=.7) == (30, 0))
    ok('off file: as 513', all(cam(B, l, DUSK).bias(x * f(l), c, d) == P[l, 1][0].bias(x * f(l), c, d) for n, l, x, c, d in HIS)); ok('off file of 503: nothing at all', all(cam(B, l, PLAIN).bias(x * f(l), c, d) == P[l, 1][0].bias(x * f(l), c, d) and cam(B, l, PLAIN).bias(1e7, c)[0] == 0 for n, l, x, c, d in HIS[4:6]))
    # ---- whole photos: the ground holds
    def shoot(K, lens, he, sc, **s): p = K(lens=lens); p.blown = 0; p.rb, p.far = 1.2, .0007; [setattr(p, k, v) for k, v in s.items()]; vf, pl, w, r = sc; y = p.press(he, [pl] * (20 if he else 2), vf, w, r, ev=-.3); return p, y
    RED, SUN35, LAMPS, ROOM = ((49999957, 2381), (83382648, 246), 411.2, 3730.65), ((9999992, 215), (8000000, 180), 28.92, 38.75), ((71924954, 800), (34074064, 546), 372.6, 628.8), ((49999957, 2381), (83382648, 246), 411.2, 3730.65)
    for n, l, he, sc in (('red sky, 85 mm, HDR+E', '5', 1, RED), ('red sky, 85 mm, normal', '5', 0, RED), ('sunset, 35 mm, HDR+E', '3', 1, SUN35), ('sunset, 35 mm, normal', '3', 0, SUN35)):
        (p, y), (q, z) = shoot(A, l, he, sc), shoot(B, l, he, sc); lim = [round(i2f(q.st[i]), 2) for i in (2, 28, 0, 1)]; ok('%s: the ground not under 0.9 of the plan, at most 10 x the white; frames as 514' % n, same(y, z) and p.tet == q.tet and not troubles(q, z, 20 if he else 17) and abs(lim[0] / sc[3] / .9 - 1) < .01 and lim[1] == 10 and lim[2] < min(q.tet) < lim[3] and p.st[1] == 0, lim)
    q, z = shoot(B, '5', 1, RED); q.rb, q.far = .55, .4; z = q.press(1, [LAMPS[1]] * 20, LAMPS[0], LAMPS[2], LAMPS[3]); ok('dusk, then a room with lamps: the limit is gone', q.st[1] == 0 and not troubles(q, z, 20), [i2f(q.st[i]) for i in (1, 2, 28)])
    for n, s in (('room by day', dict(far=.4)), ('lamps', dict(rb=.6)), ('off file', dict(files={DUSK})), ('focus not known', dict(far=None))): (p, y), (q, z) = shoot(A, '5', 1, ROOM, **s), shoot(B, '5', 1, ROOM, **s); ok('%s: as 514, no limit' % n, same(y, z) and p.tet == q.tet and p.st[:5] == q.st[:5] and q.st[1] == 0 and q.st[28] == 0)
    (p, y), (q, z) = shoot(A, '5', 1, LAMPS, blown=3000, lamp=6), shoot(B, '5', 1, LAMPS, blown=3000, lamp=6); ok('dusk with lamps, dark frames of ours: as 514, their reference frame has the plan already', same(y, z) and p.tet == q.tet and not troubles(q, z, 20), [round(i2f(q.st[i]), 1) for i in (0, 1, 2, 28)])
    for t in 0, 1: (p, y), (q, z) = shoot(A, '3', 1, SUN35, tapped=bool(t), nface=1 - t), shoot(B, '3', 1, SUN35, tapped=bool(t), nface=1 - t); ok('%s at dusk: the higher limit counts' % ('tap' if t else 'a face'), same(y, z) and p.tet == q.tet and i2f(q.st[2]) >= max(i2f(p.st[2]), 34.8), (i2f(p.st[2]), i2f(q.st[2])))
    m = lambda d: (Path(d) / 'acquire.smali').read_text().split('\n'); o, n = m(sys.argv[2]), [x for x in m(sys.argv[3])]; import difflib; ch = [x for x in difflib.unified_diff(o, n, lineterm='', n=0) if x[0] in '+-' and x[:3] not in ('+++', '---') and x[1:].strip()]
    ok('acquire: the start line and one call', len(ch) == 4 and sum('X96Corner502;->ev(F)F' in x for x in ch) == 1, [x.strip()[:60] for x in ch])
    ok('no other class differs', [f.name for f in sorted(Path(sys.argv[2]).glob('*.smali')) if f.read_bytes() != (Path(sys.argv[3]) / f.name).read_bytes()] == ['X96Corner502.smali', 'X96Sky505.smali', 'X96Tap500.smali', 'acquire.smali'])
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
