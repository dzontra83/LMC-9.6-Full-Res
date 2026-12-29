"""Host check for X96_514 on the phone model of ../X96_505/verify505.py: the compiled classes of the finished APK. The brighter shadows: his three photos at dusk, the 146 looked at scenes of 505, every lens and light; off files, no colour,
old colour, shutter by hand, front camera; whole photos frame for frame as 513.
python3 verify514.py SMALI5_513 SMALI5_514 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3 as smali)"""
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
        def __init__(s, *a, **k): super().__init__(*a, **k); s.jni = []
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls.endswith('GcamModuleJNI;') and name.startswith('AeShotParams'): s.jni.append((name, v[0], round(i2f(v[-1]) if isinstance(v[-1], int) else v[-1], 2))); return 0
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def bias(s, light, rb, wait=0, slider=0.0):
            """GCam plans the exposure: what is it told, and the exposure offset"""
            s.rb = rb; light = int(light); s.view((max(1, light // 100), 100)); s.p.update({'X96VET': Box('Long', light // 100), 'X96VISO': Box('Integer', 100)}); s.t += wait; s.jni = []; r = s.call(AP, s.new('Lacquire;'), Obj(AE, a=0x7000), Box('Float', slider))
            assert all(x[:2] == ('AeShotParams_general_brightness_preference_set', 0x7008) for x in s.jni) and len(s.jni) < 2; return s.jni[0][2] if s.jni else 0, round(r.v - slider, 3)
    return K


if __name__ == '__main__':
    gcam = sys.argv[3:]; A, B = phone(sys.argv[1], gcam), phone(sys.argv[2], gcam)
    def cam(K, lens, *files): p = K(lens=lens); p.files.update(files); p.photo(he=0); return p
    P = {l: (cam(A, l), cam(B, l)) for l in '3459'}
    HIS = (('15:57, pine, 35 mm', '3', 9999992 * 151, 2.350 / 1.577), ('16:14:19, bank, 85 mm', '5', 71924954 * 800, 1.966 / 1.495), ('16:14:36, bus, 85 mm', '5', 99749936 * 800, 1.988 / 1.511))
    for n, l, x, c in HIS: a, b = (p.bias(x, c) for p in P[l]); ok('%s: 20 of 255 brighter, 513 nothing; exposure offset as before' % n, a[0] == 0 and b[0] == 20 and a[1] == b[1], (a, b))
    ok('   told in the log', any('X96_514 outdoors at dusk' in x and DUSK in x for x in P['5'][1].lines), [x for x in P['5'][1].lines if 'X96_514 outdoors' in x][-1:])
    room, out, lamp = [], [], []
    for t in (R / 'X96_505/java/test/scenes.txt').read_text().split('\n'):
        t = t.split()
        if len(t) == 5: a, b = (p.bias(float(t[1]), float(t[2])) for p in P[t[3]]); assert a[1] == b[1]; (lamp if float(t[2]) < .85 else out if t[4] == 'out' else room).append((t[0], t[3], float(t[2]), a[0], b[0]))
    ch = lambda q: [x for x in q if x[3] != x[4]]
    ok('%d scenes under lamps: as 513' % len(lamp), not ch(lamp)); ok('%d rooms with daylight: as 513 or next to it' % len(room), all(abs(x[4] - x[3]) <= 2 for x in room), ch(room)); ok('%d outside: never less than 513, the two dim ones in full' % len(out), all(x[4] >= x[3] for x in out) and [x[4] for x in out if x[3] == 0] == [20, 20], ch(out))
    L = [0, 1e7, 3.9e8, 6e8, 8.1e8, 2e9, 3e9, 5e9, 1e10, 3.9e10, 6e10, 8.1e10, 1e12]; G = {}
    for l, (p, q) in P.items():
        for c in .5, .9, 1.1, 1.24, 1.28, 1.33, 1.5: G[l, c] = [(p.bias(x * FACTOR[l], c), q.bias(x * FACTOR[l], c)) for x in L]
        ok('%s: up to a colour of 1.24 as 513, never darker, offsets as 513' % NAME[l], all(a == b for c in (.5, .9, 1.1, 1.24) for a, b in G[l, c]) and all(a[1] == b[1] and b[0] >= a[0] for c in (1.28, 1.33, 1.5) for a, b in G[l, c]))
        z = [b[0] for a, b in G[l, 1.5]]; ok('   by light, colour 1.5', z == ([0, 20, 20, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0] if l == '4' else [0, 20, 20, 20, 20, 20, 20, 20, 20, 20, 10, 0, 0]), z); ok('   colour 1.33', True, [b[0] for a, b in G[l, 1.33]])
    n, l, x, c = HIS[0]
    ok('off file: as 513', all(cam(B, l, DUSK).bias(x, c) == cam(A, l).bias(x, c) for n, l, x, c in HIS) and cam(B, '3', DUSK).bias(6e8, 1.5) == (10, 0) == cam(A, '3').bias(6e8, 1.5)); ok('off file of 503: nothing at all', cam(B, '3', PLAIN).bias(x, c)[0] == 0 == cam(B, '3', PLAIN).bias(1e7, c)[0])
    ok('colour older than 3 s: as 513', P['3'][1].bias(x, c, wait=3100)[0] == 0 and P['3'][1].bias(x, c, wait=2900)[0] == 20); q = cam(B, '3'); q.awb = 5; ok('white balance by hand: as 513', q.bias(x, c)[0] == 0)
    q = cam(B, '3'); q.p['X96MANUALNS'] = 'x'; ok('shutter by hand: nothing', q.bias(x, c)[0] == 0)
    for lens in '3459':
        for sc, w in ((((9999992, 151), (8604609, 135), 23.4, 36.8), 'dusk, lamps'), (((71924954, 800), (34074064, 546), 372.6, 510.8), 'after sunset, lamps'), (((21200000, 50), (6038000, 50), 6.04, 42.5), 'sun behind branches')):
            g = []
            for he in 0, 1:
                r = []
                for K in A, B: p = K(lens=lens); p.blown = 3000; p.rb = 1.4; p.lamp = 6; vf, pl, wh, gr = sc; y = p.press(he, [pl] * (20 if he else 2), vf, wh, gr, ev=0); r.append((p, y))
                (p, y), (q, z) = r; g.append(same(y, z) and p.tet == q.tet and p.st[:5] == q.st[:5] and not troubles(q, z, 20 if he else 17))
            ok('%s, %s: photos frame for frame as 513' % (NAME[lens], w), all(g), '' if all(g) else g)
    m = lambda d: (Path(d) / 'acquire.smali').read_text().split('\n'); o, n = m(sys.argv[1]), m(sys.argv[2]); ch = [(x, y) for x, y in zip(o, n) if x != y]
    ok('acquire: only the start line differs', len(o) == len(n) and len(ch) == 1 and 'X96_514 brighter shadows also outdoors at dusk (off: %s); X96_513' % DUSK in ch[0][1])
    ok('no other class differs', [f.name for f in sorted(Path(sys.argv[1]).glob('*.smali')) if f.read_bytes() != (Path(sys.argv[2]) / f.name).read_bytes()] == ['X96Corner502.smali', 'X96Sky505.smali', 'acquire.smali'])
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
