"""Host check for X96_526 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 525; GCam's own copy of the lens table (Ltbt;.q) with X96Tint526 in it, run instruction by instruction;
X96Learn524: how much of what was taught counts, by the colour of the light; X96Near526: when it is asked, switched, and what it logs. (What the native code does: test/check526.py; what the table does to a photo: test/tint526.py.)
python3 verify526.py SMALI5_525 SMALI5_526 SMALI2_525 SMALI2_526 SMALI4 GCAM_SMALI...        (SMALI4: classes4 of 523; GCAM_SMALI: classes, classes3)"""
import math, re, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_516')]
from verify516 import *
from smalivm import Box, JThrow, Obj, b2f, f2b, d2b
ok = V5.ok; OFF, TAUGHT = 'x96_tint526_off.txt', 'x96_learn524_off.txt'; BASE = 0x7100000000; L_, T_ = 'LX96Learn524;', 'LX96Tint526;'


if __name__ == '__main__':
    d5, d2 = sys.argv[1:3], sys.argv[3:5]; gc = sys.argv[6:] + [sys.argv[5]]; A, B = phone(d5[0], [d2[0]] + gc), phone(d5[1], [d2[1]] + gc)
    # ---- 1. text
    read = lambda d: {str(p.relative_to(d)): [l.strip() for l in p.read_text().split('\n') if l.strip()] for p in Path(d).rglob('*.smali')}; f = [read(d) for d in d5]; new = sorted(set(f[1]) - set(f[0])); other = sorted(k for k in f[0] if f[0][k] != f[1].get(k))
    ok('classes5: X96Near526 and X96Tint526 are new, three others differ', new == ['X96Near526.smali', 'X96Tint526.smali'] and not set(f[0]) - set(f[1]) and other == ['X96Learn524.smali', 'X96Soft496.smali', 'acquire.smali'], (new, other))
    CALL = {'acquire.smali': 'invoke-static {}, LX96Near526;->press()V', 'X96Soft496.smali': 'invoke-static {}, LX96Near526;->tell()V'}; more = {k: [i for i, l in enumerate(f[1][k]) if 'X96Near526' in l and 'const-string' not in l] for k in CALL}
    ok('one call more each in acquire.apply and X96Soft496.y, right behind those of X96Res525', all(len(v) == 1 and f[1][k][v[0]] == CALL[k] and f[1][k][v[0] - 1] == CALL[k].replace('Near526', 'Res525') for k, v in more.items()) and [l for i, l in enumerate(f[1]['X96Soft496.smali']) if i != more['X96Soft496.smali'][0]] == f[0]['X96Soft496.smali'], more)
    a, b = f[0]['acquire.smali'], [l for i, l in enumerate(f[1]['acquire.smali']) if i != more['acquire.smali'][0]]; x = [(l, m) for l, m in zip(a, b) if l != m]
    ok('acquire: besides that only the start line', len(a) == len(b) and len(x) == 1 and 'X96_526 near things (star, twigs, flowers before a wall) lined up too' in x[0][1] and '35 mm without green corners' in x[0][1] and x[0][1].endswith(x[0][0][x[0][0].index('X96_525'):]), len(x))
    a, b = (x['X96Learn524.smali'] for x in f); c = '\n'.join(b); i = c.index('.method private static much(I)I'); j = c.index('.end method', i) + len('.end method\n'); c = (c[:i] + c[j:]).replace('.field private static part:I = 0x64\n', '').replace('invoke-static {v1}, LX96Learn524;->much(I)I\nmove-result v1\n', ''); keep = lambda t: [l for l in t if not l.startswith('#')]
    ok('X96Learn524: much() is new and asked once, by press(); all else word for word', keep(c.split('\n')) == keep(a)); a, b = (read(d)['tbt.smali'] for d in d2); g = [read(d) for d in d2]
    ok('classes2: only GCam\'s class tbt differs, by two calls', set(g[0]) == set(g[1]) and [k for k in g[0] if g[0][k] != g[1][k]] == ['tbt.smali'] and [l for l in b if T_ in l] == ['invoke-static/range {p1 .. p1}, LX96Tint526;->how(Lpro;)[F', 'invoke-static/range {v13 .. v18}, LX96Tint526;->at(IIIFI[F)F'] and len(b) == len(a) + 3, (len(a), len(b)))
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 35, 85 and 14 mm, evening, HDR+E, day: frame for frame as in 525' % name, all(g), g)
    # ---- 3. the lens table
    W, H_ = 17, 13
    def model(K, dirs):
        class M(K):
            v26, focal_, gains_, shade_, fifty_, cfa_, broken_ = False, 11.56, (2.2, 1.7), staticmethod(lambda c, x, y: 1 + .9 * ((x - 8) ** 2 / 64 * .64 + (y - 6) ** 2 / 36 * .36) * (1 + .1 * c)), 1, 0, None      # only while copy() runs
            def __init__(s, **k):
                super().__init__(**k)
                for c in ('tbt', 'com/google/googlex/gcam/SpatialGainMap'): s.load(c, dirs)
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if not s.v26: return super().invoke(kind, cls, sig, name, params, ret, v)
                if cls == 'Lpro;' and name == 'a':
                    k = str(v[1])
                    if s.broken_ and s.broken_ in k: raise JThrow('Ljava/lang/IllegalStateException;', 'closed')
                    return (Box('Float', s.focal_) if s.focal_ else None) if 'FOCAL_LENGTH' in k else (Obj('Lmap;') if s.shade_ else None) if 'SHADING' in k else (Obj('Lgains;') if s.gains_ else None) if 'CORRECTION_GAINS' in k else None
                if cls.endswith('LensShadingMap;'): return {'getColumnCount': lambda: W, 'getRowCount': lambda: H_, 'getGainFactor': lambda: f2b(s.shade_(*v[1:4]))}[name]()
                if cls.endswith('RggbChannelVector;'): return f2b(s.gains_[name == 'getBlue'])
                if cls == 'Ltbt;' and name in ('g', 'r'): return Obj('Lpnu;') if name == 'g' else Box('Integer', s.cfa_)
                if cls == 'Lacquire;' and name == 'on': return s.fifty_
                if name == 'new_SpatialGainMap__SWIG_2': s.put_ = {}; return 0x7000
                if name == 'SpatialGainMap_WriteRggb': s.put_[(v[4], v[2], v[3])] = b2f(v[5]); return None
                if cls == 'Ljava/lang/Math;' and name == 'pow': from smalivm import b2d; return d2b(b2d(v[0]) ** b2d(v[1]))
                if cls == 'Ljava/lang/Math;' and name == 'round': return math.floor(b2f(v[0]) + .5)
                return super().invoke(kind, cls, sig, name, params, ret, v)
            def sget(s, k): return k if s.v26 and 'CaptureResult;->' in k else super().sget(k)
            def copy(s):
                n = len(s.lines); t = s.new('Ltbt;'); s.v26, s.put_ = True, {}
                try: s.call('Ltbt;->q(Lpro;)Lcom/google/googlex/gcam/SpatialGainMap;', t, Obj('Lmeta;'))
                finally: s.v26 = False
                return dict(s.put_), s.lines[n:]
        return M
    P, Q = model(A, [d2[0]] + gc), model(B, [d2[1]] + gc); was = P(lens='3'); old, _ = was.copy(); ok('GCam alone (525): the table as vivo gives it, 4 x 17 x 13', len(old) == 884 and all(abs(old[k] - was.shade_(k[0], k[1], k[2])) < 1e-5 for k in old), len(old))
    def want(rb, k):
        c, x, y = k; r2 = .64 * (2 * x / 16 - 1) ** 2 + .36 * (2 * y / 12 - 1) ** 2; kr, kb = .085, .12 - .065 * min(1, max(0, (rb - .65) / .6)); m = max(kr, kb) / 3; return 2 ** (kr * r2 + m - kr / 3 if c == 0 else kb * r2 + m - kb / 3 if c == 3 else m)
    for rb, g in ((1.294, (2.2, 1.7)), (.56, (1.45, 2.59)), (.95, (1.9, 2.0))):
        p = Q(lens='3'); p.gains_ = g; now, l = p.copy(); e = max(abs(now[k] / old[k] / want(g[0] / g[1], k) - 1) for k in old); z = lambda c, x, y: now[(c, x, y)] / old[(c, x, y)]; mean = [sum(math.log2(z(c, x, y) / z(1, x, y)) for x in range(W) for y in range(H_)) / 221 for c in (0, 3)]
        ok('526, light with red / blue %.2f: red in the corners %+.1f %% against the middle, blue %+.1f %%, green the same everywhere; every value as worked out here' % (g[0] / g[1], 100 * (z(0, 0, 0) / z(0, 8, 6) - 1), 100 * (z(3, 16, 12) / z(3, 8, 6) - 1)), len(now) == 884 and e < 2e-6 and abs(z(1, 0, 0) - z(1, 8, 6)) < 1e-6 and abs(z(1, 3, 3) - z(2, 3, 3)) < 1e-6, e)
        ok('    no value under 1 (GCam would throw the table away), the middle at most 1.05 (its other limit)', min(now.values()) >= 1 and min(now[(c, 8, 6)] for c in range(4)) <= 1.05, (min(now.values()), min(now[(c, 8, 6)] for c in range(4)))); ok('    said once', len(l) == 1 and 'X96_526 35 mm: colour of the corners put right in the lens table, red +6 %' in l[0] and p.copy()[1] == [], l)
    for t, k, q in (('85 mm', dict(focal_=22.48), {}), ('14 mm', dict(focal_=4.5), {}), ('12 MP', dict(fifty_=0), {}), ('switched off', {}, dict(files=(OFF,))), ('no focal length', dict(focal_=None), {}), ('no white balance', dict(gains_=None), {}), ('focal length cannot be read', dict(broken_='FOCAL'), {}), ('white balance cannot be read', dict(broken_='GAINS'), {})):
        p = Q(lens='3', **q); [setattr(p, a, b) for a, b in k.items()]; now, l = p.copy(); ok('%s: the table bit for bit as in 525, nothing said' % t, now == old and l == [], (len(now), l))
    for mid, yes in (((1.055, 1.045, 1.045, 1.05), False), ((1.04, 1.04, 1.04, 1.04), True)):
        p = Q(lens='3'); p.shade_ = lambda c, x, y, mid=mid: mid[c] * was.shade_(c, x, y); s_ = P(lens='3'); s_.shade_ = p.shade_; now, l = p.copy(); o2, _ = s_.copy(); ok('a table whose middle is %s: %s' % (' '.join('%.3f' % v for v in mid), 'changed' if yes else 'left alone, GCam would refuse it after the change (test/tint526.py)'), (now != o2 and len(l) == 1) if yes else (now == o2 and l == []), l)
    p = Q(lens='3'); p.cfa_ = 3; now, _ = p.copy(); p2 = P(lens='3'); p2.cfa_ = 3; o2, _ = p2.copy(); ok('another order of the greens in vivo\'s table: red and blue are still the ones that change', all(abs(now[k] / o2[k] / want(2.2 / 1.7, k) - 1) < 2e-6 for k in o2) and any(o2[k] != old[k] for k in old))
    p = Q(lens='3'); p.shade_ = None; s = P(lens='3'); s.shade_ = None
    def empty(v):
        try: v.copy(); return 'done'
        except Exception as e: return type(e).__name__ + re.sub('@[0-9a-f]+', '', str(e))[:60]
    ok('no table at all: what GCam does then is as in 525', empty(p) == empty(s), (empty(p), empty(s)))
    # ---- 4. how much of what was taught
    class K(B):
        base_, colour = BASE, 0.
        def __init__(s, **k): s.did = []; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == L_ and 'native' in s.m[cls + '->' + sig][0]: s.did.append((name,) + tuple(v)); return (1 if len(s.did) == 1 else 2) if name == 'on' else None
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'LX96Sky505;' and name == 'ratio': return d2b(s.colour)
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary': return None
            if cls == 'Ljava/lang/Math;' and name == 'round': from smalivm import b2d; return math.floor((b2f(v[0]) if params[0] == 'F' else b2d(v[0])) + .5)
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def press(s, c): s.colour = c; n = len(s.lines); k = len(s.did); s.call(L_ + '->press()V'); return s.did[k:], [l for l in s.lines[n:] if 'X96_526' in l]
    p = K(); r = {c: p.press(c)[0][0][2] for c in (.46, .57, .75, .80, .83, .86, .89, .92, 1.05, 1.31, 2.)}; ok('under lamps all of it, by day nothing, in between in proportion', [r[c] for c in (.46, .57, .75, .80)] == [100] * 4 and [r[c] for c in (.92, 1.05, 1.31, 2.)] == [0] * 4 and r == dict(sorted(r.items())) and [r[c] for c in (.83, .86, .89)] == [75, 50, 25], r)
    p = K(); a = p.press(0.); b = p.press(1.1); c = p.press(0.); d = p.press(.5); e = p.press(.52); ok('colour not known: as the last time, at first all of it', [x[0][0][2] for x in (a, b, c, d, e)] == [100, 0, 0, 100, 100]); ok('    said when it changes, and only then', [len(x[1]) for x in (a, b, c, d, e)] == [0, 1, 0, 1, 0] and 'red / blue of the light 110 %, what your evening photos taught counts 0 %' in b[1][0], [x[1] for x in (a, b, d)])
    p = K(files=(TAUGHT,)); ok('switched off with x96_learn524_off.txt: nothing is loaded', p.press(.5) == ([], [])); p = K(); p.press(.5); p.files.add(TAUGHT); p.p.pop(TAUGHT, None); ok('    switched off later: 0', p.press(.5)[0] == [('on', BASE, 0)])
    # ---- 5. the near things: when the library is asked. Locks and pairs of registers: the build script asks tools/dex/tyck.py about every method
    N_, NOFF = 'LX96Near526;', 'x96_near526_off.txt'
    class H(B):
        lib_, on_, base_, says = True, lambda s, b, y: 1 if sum(1 for x in s.did if x[0] == 'on') == 1 else 2, BASE, []
        def __init__(s, **k): s.did = []; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == N_ and 'native' in s.m[cls + '->' + sig][0]:
                s.did.append((name,) + tuple(v))
                if name == 'on': return s.on_(*v)
                q = s.says.pop(0) if s.says else None
                if isinstance(q, JThrow): raise q
                return q
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
                if 'near526' in v[0]:
                    s.did.append(('load', v[0]))
                    if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def do(s, w): n = len(s.lines); k = len(s.did); s.call(N_ + '->%s()V' % w); return s.did[k:], s.lines[n:]
    ON = 'X96_526 near things (star, twigs, flowers before a wall) lined up too (GR1 only, off: x96_near526_off.txt): 1'; T = 'X96_526 near things: '
    p = H(); ok('near things. Before the first photo: nothing to tell', p.do('tell') == ([], [])); d, l = p.do('press'); ok('first press: loaded, GCam\'s library found, switched on, said once', d == [('load', 'x96near526'), ('on', BASE, 1)] and l == [ON], (d, l)); d, l = p.do('press'); ok('    every press after it: only the switch', d == [('on', BASE, 1)] and l == [], (d, l))
    p.says = ['16 frames', '15 frames']; d, l = p.do('tell'); ok('a finished picture: a line for each photo, until there is no more', d == [('say',)] * 3 and l == [T + '16 frames', T + '15 frames'], (d, l)); p.says = ['x'] * 40; d, l = p.do('tell'); ok('    8 at most', len(l) == 8 and len(d) == 8, len(l))
    p.says = ['a', JThrow('Ljava/lang/RuntimeException;', 'broken')]; d, l = p.do('tell'); ok('    an error on the way: said, no crash', len(l) == 2 and 'broken' in l[1], l)
    p = H(files=(NOFF,)); ok('switched off from the start: nothing is loaded, nothing told', p.do('press') == ([], []) and p.do('tell') == ([], [])); p.files.clear(); p.p.pop(NOFF, None); d, l = p.do('press'); ok('    without the file: on', d == [('load', 'x96near526'), ('on', BASE, 1)] and l == [ON], (d, l)); p.files.add(NOFF); p.p.pop(NOFF, None); ok('    switched off later: GCam\'s own way', p.do('press') == ([('on', BASE, 0)], []))
    p = H(); p.lib_ = False; d, l = p.do('press'); ok('library missing: said once, as in 525', d == [('load', 'x96near526')] and len(l) == 1 and 'as in 525' in l[0], (d, l)); ok('    never asked for again', p.do('press') == ([], []) and p.do('tell') == ([], []))
    p = H(); p.on_ = lambda b, y: -3; d, l = p.do('press'); ok('not the GCam library we know: said, never again', l == ['X96_526 near things: this is not the GCam library we know, frames lined up as in 525: -3'] and p.do('press') == ([], []) and p.do('tell') == ([], []), (d, l))
    p = H(); p.base_ = 0; ok('GCam\'s library is not there yet: nothing', p.do('press') == ([], [])); p.base_ = BASE; ok('    at the next press it is', p.do('press')[0] == [('load', 'x96near526'), ('on', BASE, 1)])
    print('all right' if not V5.bad else '%d WRONG' % V5.bad); sys.exit(V5.bad)
