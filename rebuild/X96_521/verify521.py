"""Host check for X96_521 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 520; X96Light521: loading, switching, what is said; X96Soft496 leaves its lift out for a photo whose lights were
brought back, and works as in 520 for all others. (What the native code does to a picture: test/host521.c and test/finish521.py.)
python3 verify521.py SMALI5_520 SMALI5_521 GCAM_SMALI...        (GCAM_SMALI: classes2 of 516, classes, classes3, classes4)"""
import re, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
from smalivm import JThrow
ok = V5.ok; OFF = 'x96_light521_off.txt'; gc = sys.argv[3:]; BASE = 0x7100000000; DAY = 268772250


if __name__ == '__main__':
    A, B = (phone(d, gc) for d in sys.argv[1:3])
    # ---- 1. text
    def method(d, c, n): t = (Path(d) / (c + '.smali')).read_text(); return [l.strip() for l in re.search(r'^\.method [^\n]* ?%s\(.*?^\.end method' % re.escape(n), t, re.S | re.M).group(0).split('\n') if l.strip()]
    def more(c, n): a, b = method(sys.argv[1], c, n), method(sys.argv[2], c, n); x = list(b); [x.remove(l) for l in ADD[c]]; norm = lambda q: [re.sub(r':\w+', ':x', l) for l in q if not l.startswith(':')]; return norm(a) == norm(x)
    ADD = {'acquire': ['invoke-static {}, LX96Light521;->press()V'], 'X96Soft496': ['invoke-static {}, LX96Light521;->tell()V', 'invoke-static {}, LX96Light521;->held()Z']}
    ok('acquire.apply: one line more', more('acquire', 'apply'))
    a, b = method(sys.argv[1], 'X96Soft496', 'y'), method(sys.argv[2], 'X96Soft496', 'y'); d = [l for l in b if 'Light521' in l]; ok('X96Soft496.y: the two calls and the way out', d == ADD['X96Soft496'] and len(b) == len(a) + 4, (d, len(a), len(b)))
    ok('acquire.rg: not touched', method(sys.argv[1], 'acquire', 'rg') == method(sys.argv[2], 'acquire', 'rg'))
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 35, 85 and 14 mm, evening, HDR+E, day: frame for frame as in 520' % name, all(g), g)
    # ---- 3. the class
    N = 'LTemporalBinning$N;'
    class H(B):
        lib_, on_, base_ = True, lambda s, b, y: 1 if s.first() else 2, BASE
        def __init__(s, **k): s.did, s.said_, s.p999, s.time = [], [0] * 12 + [21, 0, 0, 0], 211, 5000000; super().__init__(**k)
        def first(s): n = sum(1 for x in s.did if x[0] == 'on'); return n == 1
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Light521;' and 'native' in s.m[cls + '->' + sig][0]:
                if name == 'said': return s.said_[v[0]]
                s.did.append((name,) + tuple(v)); return s.on_(*v)
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
                if 'light521' in v[0]:
                    s.did.append(('load', v[0]))
                    if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            if cls in (N, 'LX96Soft496;') and 'native' in s.m.get(cls + '->' + sig, ('',))[0]: s.did.append((cls[1:-1].split('$')[0] + '.' + name,) + tuple(v)); return {'y': 0, 'h': s.p999 * 1000, 'top': 229}.get(name, 0)
            if cls == 'Landroid/os/SystemClock;' and name == 'elapsedRealtime': return s.time
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def press(s): n = len(s.lines); s.did = [x for x in s.did if x[0] == 'on']; k = len(s.did); s.call('LX96Light521;->press()V'); return s.did[k:], s.lines[n:]
        def picture(s, **rep): n = len(s.lines); keep = [x for x in s.did if x[0] == 'on']; s.did = []; r = s.go('LX96Soft496;->y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 0); d = s.did; s.did = keep; return r, d, s.lines[n:]
        def report(s, **k): s.said_ = list(s.said_); s.said_[0] += 1; [s.said_.__setitem__(int(a[1:]), b) for a, b in k.items()]
    text = lambda l: [x.split(' ', 1)[-1] for x in l]
    LIFT = [('TemporalBinning.y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 512), ('TemporalBinning.h',), ('X96Soft496.top', 0x7200000000, 8160, 6144, 3, 24480, 1, 211)]
    p = H(); d, l = p.press(); ok('first press: loaded, GCam\'s library found, switched on, said once', d == [('load', 'x96light521'), ('on', BASE, 1)] and len(l) == 1 and l[0].endswith('goes through us now: 1'), (d, l)); d, l = p.press(); ok('    every press after it: only the switch', d == [('on', BASE, 1)] and l == [], (d, l))
    r, d, l = p.picture(); ok('a finished picture without a report: the highlight step as in 520', r == 0 and d == LIFT and len(l) == 1 and 'highlights with a soft end above 211' in l[0], (r, d, l))
    p.report(_1=2040, _2=1536, _8=41000, _10=0, _11=0); r, d, l = p.picture(); ok('nothing over white: said, the highlight step as in 520', d == LIFT and len(l) == 2 and l[0].endswith('X96_521 light: nothing goes over white, the photo is as in 520; 41 ms'), (d, l))
    p.report(_1=2040, _2=1536, _3=2864, _4=139, _5=17090, _6=1976, _7=1177, _8=98400, _9=1, _10=1, _11=9906); r, d, l = p.picture(); ok('lights over white (1 % of the photo): said, no lift on top', r == 0 and d == LIFT[:2] and len(l) == 2, (d, l)); print('      ' + '\n      '.join(text(l)))
    ok('    the number for the log is GCam\'s then', p.go('LX96Soft496;->h') == 211000); r, d, l = p.picture(); ok('the next picture has no report of its own: as in 520, not as the one before', d == LIFT and len(l) == 1, (d, l))
    p.report(_10=1, _11=999); r, d, l = p.picture(); ok('a small light, under 0.1 % of the photo: the lift stays', d == LIFT and len(l) == 3, (d, l)); p.report(_10=1, _11=1000); p.p999 = 250; r, d, l = p.picture(); ok('a photo that is at the top anyway: nothing to lift, as in 520', d == LIFT[:2] and len(l) == 2, (d, l))
    p.p999 = 211; p.said_[12:14] = 0, 0; r, d, l = p.picture(); ok('a photo that never came to us: said, as in 520', d == LIFT and len(l) == 2 and l[0].endswith('X96_521 light: this photo did not come through here, it is as in 520 (calls 0, left out at 0)'), (d, l)); p.said_[12:14] = 5, 7; r, d, l = p.picture(); ok('    one that was left out on the way: said with the place', d == LIFT and l[0].endswith('(calls 5, left out at 7)'), (d, l))
    p = H(files=(OFF,)); d, l = p.press(); ok('switched off from the start: nothing is loaded', d == [] and l == [] and p.picture()[1] == LIFT, (d, l)); p.files.clear(); p.p.pop(OFF, None); d, l = p.press(); ok('    asked anew without the file (the app keeps an answer until it is closed): from this press on', d[:2] == [('load', 'x96light521'), ('on', BASE, 1)], (d, l))
    q = H(); q.press(); q.files.add(OFF); q.p.pop(OFF, None); d, l = q.press(); ok('switched off later: GCam\'s calls go straight on', d == [('on', BASE, 0)] and l == [], (d, l))
    p = H(); p.lib_ = False; d, l = p.press(); ok('library missing: said once', d == [('load', 'x96light521')] and len(l) == 1 and 'photos as in 520' in l[0], (d, l)); ok('    never asked for again, pictures as in 520', p.press() == ([], []) and p.picture()[1] == LIFT)
    p = H(); p.on_ = lambda b, y: -3; d, l = p.press(); ok('not the GCam library we know: said, never again', d == [('load', 'x96light521'), ('on', BASE, 1)] and l[0].endswith('not the GCam library we know, photos as in 520: -3') and p.press() == ([], []), (d, l)); p.said_[0] = 5; ok('    no report is read', p.picture()[1] == LIFT)
    p = H(); p.base_ = 0; ok('GCam\'s library is not there yet: nothing', p.press() == ([], [])); p.base_ = BASE; d, l = p.press(); ok('    at the next press it is', d == [('load', 'x96light521'), ('on', BASE, 1)], (d, l))
    p = H(files=('x96_soft496_off.txt',)); p.press(); p.report(_10=1, _11=9906); r, d, l = p.picture(); ok('496 switched off by the owner: the picture goes the way of 495, as in 520; ours is said', d == [('TemporalBinning.y', 0x7200000000, 8160, 6144, 3, 24480, 1, 3, 0)] and len(l) == 2, (d, l))
    print('all right' if not V5.bad else '%d WRONG' % V5.bad); sys.exit(V5.bad)
