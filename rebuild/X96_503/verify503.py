"""Host check for X96_503 on the phone model of ../X96_500/verify500.py: photos of all lenses frame for frame as in 502, vignette switch as in 502, brighter shadows without any file exactly as 502 planned them with its file
(daylight only, 50 MP only, not with a shutter set by hand); off file: as 502 without its file; the old on file changes nothing any more.
python3 verify503.py SMALI5_502 SMALI5_503 GCAM_SMALI..."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in ('X9U_016', 'X96_500'): sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify500 as V
from verify500 import *
AE = 'Lcom/google/googlex/gcam/AeShotParams;'; OFF, ON, PLAIN = 'x96_corner502_off.txt', 'x96_shade502_on.txt', 'x96_shade503_off.txt'; AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'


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
    def cam(K, lens, *files): p = K(lens=lens); p.files.update(files); p.photo(he=0); return p
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K, f in (A, ()), (A, (ON,)), (B, ()), (B, (PLAIN,)), (B, (OFF,)):
                p = K(lens=lens); p.files.update(f); n = 20 if he else 17; x = p.press(he, [(15678806, 224)] * (20 if he else 2), (29999993, 429), 70.4, 160.3); r.append((x, troubles(p, x, n)))
            ok('%s %s: photo as in 502, also with each file' % (NAME[lens], 'HDR+E' if he else 'normal'), all(same(r[0][0], x[0]) and x[1] == r[0][1] for x in r[1:]), r[2][1] or '%d frames' % r[2][0]['frames'])
        q, p = cam(A, lens), cam(B, lens); a, b = q.prepare(), p.prepare(); want = ('ShotParams_extra_finish_vignetting_enabled_set', 0x5000, 0)
        ok('%s: vignette off for every photo, as in 502; with its off file as before' % NAME[lens], a == b == p.prepare() and b.count(want) == 1 and p.out == q.out and want not in cam(B, lens, OFF).prepare())
        k = {'3': 1, '4': 1.6, '5': 2.4, '9': 2.4}[lens]; L = [0, 1e7, 3.9e8 * k, 6e8 * k, 8.1e8 * k, 1e10, 1e12]; run = lambda p: [p.expose(l) for l in L]
        new, on, no = run(p), run(cam(A, lens, ON)), run(q); s = [x[1][0][2] if x[1] else None for x in new]
        ok('%s: shadows brighter without any file, by light, exactly as 502 with its file' % NAME[lens], s == [None, 20, 20, 10, None, None, None] and new == on and all(x[1][0][:2] == ('AeShotParams_general_brightness_preference_set', 0x7008) for x in new if x[1]), s)
        ok('   off file: as 502 without; the old on file alone or next to it: no matter', run(cam(B, lens, PLAIN)) == no == run(cam(B, lens, PLAIN, ON)) and run(cam(B, lens, ON)) == new and all(not x[1] for x in no)); ok('   exposure offsets as in 502', [x[0] for x in new] == [x[0] for x in no])
        ok('   told in the log, with the way back', any('X96_503 daylight' in l and PLAIN in l for l in p.lines), [l for l in p.lines if 'X96_503 daylight' in l][:1])
        p.p['X96MANUALNS'] = 'x'; ok('   shutter by hand: nothing', not p.expose(1e7)[1])
    p = cam(B, '3'); p.p['X96CAM'] = '1'; ok('front camera: left alone', not p.expose(1e7)[1] and not [x for x in p.prepare() if 'vignetting' in x[0]])
    m = lambda d: [l for l in (Path(d) / 'acquire.smali').read_text().split('\n')]; o, n = m(sys.argv[1]), m(sys.argv[2]); ch = [(x, y) for x, y in zip(o, n) if x != y]
    ok('acquire: only the start line differs', len(o) == len(n) and len(ch) == 1 and 'X96_503 brighter shadows in daylight (off: %s)' % PLAIN in ch[0][1] and ON not in ch[0][1])
    ok('no other class differs', [f.name for f in sorted(Path(sys.argv[1]).glob('*.smali')) if f.read_bytes() != (Path(sys.argv[2]) / f.name).read_bytes()] == ['X96Corner502.smali', 'acquire.smali'])
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
