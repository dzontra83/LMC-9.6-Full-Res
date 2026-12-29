"""Host check for X96_502 on the phone model of ../X96_500/verify500.py: photos of all lenses frame for frame as in 501; GCam's vignette goes off for every photo of a rear lens, by acquire.apply itself; brighter shadows only with the
file, only in daylight, only 50 MP; off file.
python3 verify502.py SMALI5_501 SMALI5_502 GCAM_SMALI..."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in ('X9U_016', 'X96_500'): sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify500 as V
from verify500 import *
AE = 'Lcom/google/googlex/gcam/AeShotParams;'; OFF, ON = 'x96_corner502_off.txt', 'x96_shade502_on.txt'; AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'


def phone(d, gcam):
    Q = V.tap(d, gcam)

    class K(Q):
        def __init__(s, *a, **k): super().__init__(*a, **k); s.jni = []; s.out = []
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls.endswith('GcamModuleJNI;'): s.jni.append((name, v[0], v[-1])); return super().invoke(kind, cls, sig, name, params, ret, v) if name == 'ShotParams_base_frame_override_index_set' else 0
            if cls == 'Lacquire;' and name in ('portrait164', 'bento192', 'merge217', 'zs') or cls in ('LX96Sharp490;',) and name == 'shot': s.out.append(name); return      # not touched by this build
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def prepare(s): s.jni = []; s.out = []; p = Obj(SHOT, a=0x5000); s.call(AP, s.new('Lacquire;'), p, Box('Float', 0.0)); return s.jni
        def expose(s, light, slider=0.0):
            s.jni = []; s.p.update({'X96VET': Box('Long', int(light) // 100), 'X96VISO': Box('Integer', 100)}); r = s.call(AP, s.new('Lacquire;'), Obj(AE, a=0x7000), Box('Float', slider)); return round(r.v - slider, 3), [(n, a, round(i2f(x) if isinstance(x, int) else x, 2)) for n, a, x in s.jni if n.startswith('Ae')]
    return K


if __name__ == '__main__':
    A, B = phone(sys.argv[1], sys.argv[3:]), phone(sys.argv[2], sys.argv[3:]); NAME = {'3': '35 mm', '4': '14 mm', '5': '85 mm', '9': '200 mm'}
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K, f in (A, ()), (B, ()), (B, (ON,)), (B, (OFF,)):
                p = K(lens=lens); p.files.update(f); n = 20 if he else 17; x = p.press(he, [(15678806, 224)] * (20 if he else 2), (29999993, 429), 70.4, 160.3); r.append((x, troubles(p, x, n)))
            ok('%s %s: photo as in 501, also with each file' % (NAME[lens], 'HDR+E' if he else 'normal'), all(same(r[0][0], x[0]) and x[1] == r[0][1] for x in r[1:]), r[1][1] or '%d frames' % r[1][0]['frames'])
        q = A(lens=lens); q.photo(he=0); p = B(lens=lens); p.photo(he=0); a, b, c = q.prepare(), p.prepare(), p.prepare(); z = B(lens=lens); z.files.add(OFF); z.photo(he=0); d = z.prepare(); want = ('ShotParams_extra_finish_vignetting_enabled_set', 0x5000, 0)
        ok('%s: GCam prepares a photo: one call more, vignette off, every time' % NAME[lens], [x for x in b if x != want] == a and b.count(want) == 1 == c.count(want), [l for l in p.lines if 'X96_502 ' in l and 'vignette' in l and 'GR' not in l][-1:]); ok('   the steps after it as before; off file: as in 501', p.out == q.out and d == a, p.out)
        k = {'3': 1, '4': 1.6, '5': 2.4, '9': 2.4}[lens]; L = [0, 1e7, 3.9e8 * k, 6e8 * k, 8.1e8 * k, 1e10, 1e12]; y = B(lens=lens); y.files.add(ON); y.photo(he=0)
        g, h, o = [y.expose(l) for l in L], [p.expose(l) for l in L], [q.expose(l) for l in L]; s = [x[1][0][2] if x[1] else None for x in g]
        ok('%s: shadows with the file' % NAME[lens], s == [None, 20, 20, 10, None, None, None] and all(x[1][0][:2] == ('AeShotParams_general_brightness_preference_set', 0x7008) for x in g if x[1]), s); ok('   without it nothing; EV offsets as in 501 either way', all(not x[1] for x in h) and [x[0] for x in g] == [x[0] for x in h] == [x[0] for x in o])
        y.p['X96MANUALNS'] = 'x'; ok('   shutter by hand: nothing', not y.expose(1e7)[1])
    p = B(lens='3'); p.photo(he=0); p.p['X96CAM'] = '1'; ok('front camera: left alone', not [x for x in p.prepare() if 'vignetting' in x[0]])
    f = lambda d: [l.strip() for l in (Path(d) / 'acquire.smali').read_text().split('.method public apply(Ljava/lang/Object;Ljava/lang/Object;)')[-1].split('.end method')[0].split('\n') if l.strip()]
    o, n = f(sys.argv[1]), f(sys.argv[2]); ok('acquire.apply: two calls more, nothing else', [x for x in n if 'X96Corner502' not in x] == o and sum('X96Corner502' in x for x in n) == 2, [x for x in n if 'X96Corner502' in x])
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
