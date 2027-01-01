"""Host check for X96_523 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 522; X96Light521: what is switched on, what is said, where the sun is, the numbers for the desk;
X96Fine507: the cloud step gets the sun of this photo and of no other. LMC's RamPatcher with X96Top523: what arrives in GCam's library. (What the native code does to a picture: test/host523.c and test/finish523.py.)
python3 verify523.py SMALI5_522 SMALI5_523 SMALI4_522 SMALI4_523 GCAM_SMALI...        (GCAM_SMALI: classes2 of 516, classes, classes3)"""
import re, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
from smalivm import JThrow
ok = V5.ok; OFF = 'x96_light521_off.txt'; DARK = 'x96_dark522_off.txt'; gc = sys.argv[5:]; BASE = 0x7100000000; LIMIT = 800000000


if __name__ == '__main__':
    A, B = (phone(d, gc + [f]) for d, f in zip(sys.argv[1:3], sys.argv[3:5]))
    # ---- 1. text
    def text_(d, c): return (Path(d) / (c + '.smali')).read_text()
    a, b = (text_(d, 'acquire') for d in sys.argv[1:3]); x = [(l, m) for l, m in zip(a.split('\n'), b.split('\n')) if l != m]; ok('acquire: the start line only', len(a.split('\n')) == len(b.split('\n')) and len(x) == 1 and 'X96_523 the tone curve of the settings without a jump to white' in x[0][1] and 'the sun with a small core' in x[0][1] and x[0][0].split('X96_522')[1] == x[0][1].split('X96_522')[1], len(x))
    ok('X96Soft496: the same', text_(sys.argv[1], 'X96Soft496') == text_(sys.argv[2], 'X96Soft496'))
    a, b = ([l.strip() for l in text_(d, 'X96Fine507').split('\n') if l.strip()] for d in sys.argv[1:3]); more = [l for l in b if l in ('move/from16 v19, v8', 'invoke-static {}, LX96Light521;->sun()I', 'move-result v8', 'or-int v8, v8, v19', 'move/from16 v8, v19')]; ok('X96Fine507: five lines around the call', len(more) == 5 and [l for l in b if l not in more] == [l for l in a if l != 'move-result v8'], (more, len(a), len(b)))
    f = [{str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')} for d in sys.argv[3:5]]; K = 'com/RamPatcher.smali'; a, b = ([l.strip() for l in x[K].split('\n') if l.strip()] for x in f); i = b.index('invoke-static {v0}, LX96Top523;->top([D)[D')
    ok('LMC (classes4): only RamPatcher.setToneCurve, one call after the points are read', set(f[0]) == set(f[1]) and [k for k in f[0] if f[0][k] != f[1][k]] == [K] and b[:i] + b[i + 2:] == a and b[i - 1:i + 2] == ['move-result-object v0', b[i], 'move-result-object v0'] and b[i - 2].endswith('LMC/getToneCurve;->getToneCurve(I)[D'), len(b) - len(a))
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 35, 85 and 14 mm, evening, HDR+E, day: frame for frame as in 522' % name, all(g), g)
    # ---- 3. the class
    N = 'LTemporalBinning$N;'
    class H(B):
        lib_, on_, base_, lit_ = True, lambda s, b, y: 1 if s.first() else 2, BASE, 5370447 * 50
        def __init__(s, **k): s.did, s.said_, s.p999, s.time = [], [0] * 12 + [21, 0, 0, 0] + [0, 1000, 0, 0, 1626, 389], 211, 5000000; super().__init__(**k)
        def first(s): n = sum(1 for x in s.did if x[0] == 'on'); return n == 1
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Light521;' and 'native' in s.m[cls + '->' + sig][0]:
                if name == 'said': return s.said_[v[0]] if v[0] < 32 else 0 if v[0] == 70 else v[0] * 65537
                s.did.append((name,) + tuple(v)); return s.on_(*v)
            if cls == 'LX96Glow497;' and name == 'lit':
                if s.lit_ is None: raise JThrow('Ljava/lang/RuntimeException;', 'no light')
                return s.lit_
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
                if 'light521' in v[0]:
                    s.did.append(('load', v[0]))
                    if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            if cls in (N, 'LX96Soft496;') and 'native' in s.m.get(cls + '->' + sig, ('',))[0]: s.did.append((cls[1:-1].split('$')[0] + '.' + name,) + tuple(v)); return {'y': 0, 'h': s.p999 * 1000, 'top': 229}.get(name, 0)
            if cls == 'LX96Fine507;' and name in ('start', 'step', 'said', 'both', 'lib'): s.did.append((name,) + tuple(v[:9])); return {'start': 0, 'lib': 1}.get(name, 0)
            if cls == 'Landroid/os/SystemClock;' and name == 'elapsedRealtime': return s.time
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def press(s): n = len(s.lines); s.did = [x for x in s.did if x[0] == 'on']; k = len(s.did); s.call('LX96Light521;->press()V'); return s.did[k:], s.lines[n:]
        def picture(s, **rep): n = len(s.lines); keep = [x for x in s.did if x[0] == 'on']; s.did = []; r = s.go('LX96Soft496;->y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 0); d = s.did; s.did = keep; return r, d, s.lines[n:]
        def report(s, **k): s.said_ = list(s.said_); s.said_[0] += 1; [s.said_.__setitem__(int(a[1:]), b) for a, b in k.items()]
    text = lambda l: [x.split(' ', 1)[-1] for x in l]
    LIFT = [('TemporalBinning.y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 512), ('TemporalBinning.h',), ('X96Soft496.top', 0x7200000000, 8160, 6144, 3, 24480, 1, 211)]
    p = H(); d, l = p.press(); ok('first press, by day: loaded, GCam\'s library found, only the light switched on, said once', d == [('load', 'x96light521'), ('on', BASE, 1)] and len(l) == 1 and l[0].endswith('X96_523 light: GCam\'s finish goes through us now: 1'), (d, l)); d, l = p.press(); ok('    every press after it: only the switch', d == [('on', BASE, 1)] and l == [], (d, l))
    g = []
    for lit, want in ((0, 1), (LIMIT, 1), (LIMIT + 1, 7), (3400000000, 7), (214999815100, 7)): p.lit_ = lit; g.append(p.press()[0] == [('on', BASE, want)])
    ok('    evening or indoors (over 8.0e8 ns x ISO, as 497 and 501): the dark places too, and room for GR3\'s lamps', all(g), g); p.files.add(DARK); p.p.pop(DARK, None); ok('    with x96_dark522_off.txt: the light as before, the dark places not', p.press()[0] == [('on', BASE, 5)]); p.lit_ = 1; ok('    by day then: the same as without', p.press()[0] == [('on', BASE, 1)])
    r, d, l = p.picture(); ok('a finished picture without a report: the highlight step as in 520', r == 0 and d == LIFT and len(l) == 1 and 'highlights with a soft end above 211' in l[0], (r, d, l))
    p.report(_1=2040, _2=1536, _8=41000, _10=0, _11=0, _15=235892); r, d, l = p.picture(); ok('nothing over white: said, the highlight step as in 520', d == LIFT and len(l) == 2 and l[0].endswith('X96_523 light: nothing goes over white; dark places without colour noise: 23.6 % of the photo; 41 ms (off: x96_light521_off.txt, dark places only: x96_dark522_off.txt)'), (d, l))
    p.report(_1=2040, _2=1536, _3=2864, _4=139, _5=17090, _6=1976, _7=1177, _8=98400, _9=1708, _10=1, _11=9906, _14=1945); r, d, l = p.picture(); ok('lights over white (1 % of the photo): said, no lift on top', r == 0 and d == LIFT[:2] and len(l) == 7 and '0.99 % of the photo was over white, up to 1.98 times' in l[0] and '17090 places' in l[0] and '; 98 ms' in l[0] and l[1].endswith('cut by the highlight scale 2864 values, shadow step x1177/1000, RAW used up to 1708/1000, pressed light of GR3 spread in 0.19 % of the photo, sun 0/1000, sky beside it x1000/1000, small picture 2040 x 1536'), (d, l)); print('      ' + '\n      '.join(text(l)))
    ok('    the number for the log is GCam\'s then', p.go('LX96Soft496;->h') == 211000); r, d, l = p.picture(); ok('the next picture has no report of its own: as in 520, not as the one before', d == LIFT and len(l) == 1, (d, l))
    p.report(_10=1, _11=999); r, d, l = p.picture(); ok('a small light, under 0.1 % of the photo: the lift stays', d == LIFT and len(l) == 8, len(l)); p.report(_10=1, _11=1000); p.p999 = 250; r, d, l = p.picture(); ok('a photo that is at the top anyway: nothing to lift, as in 520', d == LIFT[:2] and len(l) == 7, len(l))
    p.p999 = 211; p.said_[12:14] = 0, 0; r, d, l = p.picture(); ok('a photo that never came to us: said, as in 520', d == LIFT and len(l) == 2 and l[0].endswith('X96_523 light: this photo did not come through here, it is as in 520 (calls 0, left out at 0)'), (d, l)); p.said_[12:14] = 5, 7; r, d, l = p.picture(); ok('    one that was left out on the way: said with the place', d == LIFT and l[0].endswith('(calls 5, left out at 7)'), (d, l))
    p = H(files=(OFF,)); p.lit_ = LIMIT + 1; d, l = p.press(); ok('switched off from the start: nothing is loaded', d == [] and l == [] and p.picture()[1] == LIFT, (d, l)); p.files.clear(); p.p.pop(OFF, None); d, l = p.press(); ok('    asked anew without the file (the app keeps an answer until it is closed): from this press on', d[:2] == [('load', 'x96light521'), ('on', BASE, 7)], (d, l))
    q = H(); q.lit_ = LIMIT + 1; q.press(); q.files.add(OFF); q.p.pop(OFF, None); d, l = q.press(); ok('switched off later, in the evening too: GCam\'s calls go straight on', d == [('on', BASE, 0)] and l == [], (d, l))
    p = H(); p.lib_ = False; d, l = p.press(); ok('library missing: said once', d == [('load', 'x96light521')] and len(l) == 1 and 'photos as in 520' in l[0], (d, l)); ok('    never asked for again, pictures as in 520', p.press() == ([], []) and p.picture()[1] == LIFT)
    p = H(); p.on_ = lambda b, y: -3; d, l = p.press(); ok('not the GCam library we know: said, never again', d == [('load', 'x96light521'), ('on', BASE, 1)] and l[0].endswith('not the GCam library we know, photos as in 520: -3') and p.press() == ([], []), (d, l)); p.said_[0] = 5; ok('    no report is read', p.picture()[1] == LIFT)
    p = H(); p.base_ = 0; ok('GCam\'s library is not there yet: nothing', p.press() == ([], [])); p.base_ = BASE; d, l = p.press(); ok('    at the next press it is', d == [('load', 'x96light521'), ('on', BASE, 1)], (d, l))
    p = H(); p.press(); p.lit_ = None; d, l = p.press(); ok('the light can\'t be asked for: said, the setting of the photo before stays, no crash', d == [] and len(l) == 1 and 'no light' in l[0], (d, l))
    p = H(files=('x96_soft496_off.txt',)); p.press(); p.report(_10=1, _11=9906); r, d, l = p.picture(); ok('496 switched off by the owner: the picture goes the way of 495, as in 520; ours is said', d == [('TemporalBinning.y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 0)] and len(l) == 7, len(l))
    # ---- 4. the numbers for the desk, the sun for the cloud step
    sys.path.insert(0, str(ME / 'test')); p = H(); p.press(); p.report(_10=1, _11=9906, _16=866, _17=853, _18=764, _19=246); r, d, l = p.picture(); import tempfile; t = Path(tempfile.mkdtemp()) / 'x.txt'; t.write_text('\n'.join('1798636635964 ' + x.split(' ', 1)[1] if x[:1].isdigit() else '1798636635964 ' + x for x in l) + '\n')
    try:
        from lines523 import photos; q = photos(t); ok('the numbers can be read again: 565 settings, four lines of 18 places, where they start', len(q) == 1 and len(q[0]['set']) == 565 and all(q[0]['set'][4 * i] == (64 + i) * 65537 for i in range(566) if i != 6) and 24 not in q[0]['set'] and sorted(q[0]['way']) == [0, 1, 2, 3] and all(len(x['d']) == 18 for x in q[0]['way'].values()) and q[0]['at_'] == ('1626', '389'), (len(q), q[0]['at_']))
    except ImportError as e: ok('lines523.py needs numpy', False, e)
    want = int(.866 * 127) << 24 | 246 * 255 // 1000 << 16 | 764 * 255 // 1000 << 8; ok('the sun: strength and place in one number', p.go('LX96Light521;->sun') == want, (hex(p.go('LX96Light521;->sun')), hex(want)))
    def clouds(p, day, w=8160, h=6128): p.did = []; p.static['LX96Fine507;->day:I'] = day; p.static['LX96Fine507;->when:J'] = p.time - 100; p.go('LX96Fine507;->go', 0x7200000000, w, h, 3, 3 * w, 1, 3); return [x for x in p.did if x[0] == 'start']
    s_ = clouds(p, 100); ok('    the cloud step of this photo gets it', len(s_) == 1 and s_[0][8] == want | 100, s_); p.picture(); ok('    the next photo has no sun: as in 507', p.go('LX96Light521;->sun') == 0 and clouds(p, 100)[0][8] == 100); p.report(_10=1, _11=9906, _16=0); p.picture(); ok('    lamps, no sun: as in 507', clouds(p, 55)[0][8] == 55)
    # ---- 5. the tone curve
    from smalivm import VM, Arr, b2d, d2b
    from top523 import GCAM, NIGHT, OWNER, top
    LMC = VM(Path(sys.argv[4]) / 'com')
    class C(B):
        def __init__(s, points=OWNER, **k): s.points, s.put = points, []; super().__init__(**k); [getattr(s, x).update(getattr(LMC, x)) for x in ('m', 'super', 'static', 'fields')]
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LMC/getToneCurve;': a = Arr('D', len(s.points)); a.a = [d2b(float(x)) for x in s.points]; return a
            if cls == 'Ljava/lang/Double;' and name == 'toString': return '%.17g' % b2d(v[0])
            if cls == 'Lcom/RamPatcher;' and name == 'doubleToHex': return '%.17g' % b2d(v[-1])
            if cls == 'Lcom/RamPatcher;' and name == 'PatchBytesToo': s.put.append((v[-2], float(v[-1]))); return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def write(s): n = len(s.lines); s.put = []; s.go('Lcom/RamPatcher;->setToneCurve', s.new('Lcom/RamPatcher;')); return [x for _, x in s.put], [a - 0x1966ea8 for a, _ in s.put] == list(range(0, 136, 8)), s.lines[n:]
    near = lambda x, y: len(x) == len(y) and max(abs(a - b) for a, b in zip(x, y)) < 1e-12; p = C(); g, at, l = p.write(); ok('LMC writes the curve of the settings: the top without a jump, the rest as set, said once', at and near(g, top(OWNER)) and g[:13] == OWNER[:13] and [round(x, 3) for x in g[13:]] == [.791, .848, .916, 1.0] and len(l) == 1 and '785>791 825>848 860>916 (off: x96_top523_off.txt' in l[0], (g, l)); print('      ' + '\n      '.join(text(l)))
    p = C(files=('x96_top523_off.txt',)); g, at, l = p.write(); ok('    with x96_top523_off.txt: as set', at and g == OWNER and l == [], (g, l)); p = C(points=GCAM); g, at, l = p.write(); ok('    GCam\'s own curve in the settings: as set', at and g == GCAM and l == [], (g, l)); p = C(points=OWNER[:9]); r = p.call('LX96Top523;->top([D)[D', None); ok('    no points: nothing', r is None)
    import random; rnd = random.Random(5); n = m = 0
    for i in range(300):
        c = sorted(rnd.random() * .98 for _ in range(17)) if i % 2 else [min(1, max(0, x * f_ + rnd.gauss(0, .004))) for f_ in (rnd.uniform(.7, 1.05),) for x in GCAM]; p = C(points=c) if not i else p; p.points = c; g, at, l = p.write(); want = top(c); n += near(g, want) and at; m += near(want, c)
    ok('    300 other curves: the rule of test/top523.py, %d of them left as they are' % m, n == 300 and 20 < m < 280, n)
    print('all right' if not V5.bad else '%d WRONG' % V5.bad); sys.exit(V5.bad)
