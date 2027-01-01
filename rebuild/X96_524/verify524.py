"""Host check for X96_524 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 523; X96Learn524: when the taught list is switched on and off, what goes to the log;
X96Top523 says a curve once. (What the native code does to GCam's exposure: test/list524.c, run by test/check524.py.)
python3 verify524.py SMALI5_523 SMALI5_524 SMALI4 GCAM_SMALI...        (SMALI4: classes4 of 523; GCAM_SMALI: classes2 of 516, classes, classes3)"""
import sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_516'), str(R / 'X96_523/test')]
from verify516 import *
from smalivm import JThrow, VM, Arr, b2d, d2b
ok = V5.ok; OFF = 'x96_learn524_off.txt'; gc = sys.argv[4:]; BASE = 0x7100000000; L_ = 'LX96Learn524;'


if __name__ == '__main__':
    A, B = (phone(d, gc + [sys.argv[3]]) for d in sys.argv[1:3])
    # ---- 1. text
    f = [{str(p.relative_to(d)): [l.strip() for l in p.read_text().split('\n') if l.strip()] for p in Path(d).rglob('*.smali')} for d in sys.argv[1:3]]; new = sorted(set(f[1]) - set(f[0])); other = sorted(k for k in f[0] if f[0][k] != f[1][k])
    ok('classes5: X96Learn524 is new, three others differ', new == ['X96Learn524.smali'] and not set(f[0]) - set(f[1]) and other == ['X96Soft496.smali', 'X96Top523.smali', 'acquire.smali'], (new, other))
    for c, w in (('acquire', 'press'), ('X96Soft496', 'tell')):
        a, b = (x[c + '.smali'] for x in f); line = 'invoke-static {}, LX96Learn524;->%s()V' % w; i = b.index(line); rest = b[:i] + b[i + 1:]; x = [(l, m) for l, m in zip(a, rest) if l != m]
        ok('%s: one call more, right behind the light step%s' % (c, ', and the start line' if c == 'acquire' else ''), b.count(line) == 1 and b[i - 1] == 'invoke-static {}, LX96Light521;->%s()V' % w and len(a) == len(rest) and (not x if c != 'acquire' else len(x) == 1 and "X96_524 GCam's example scenes taught with your good photos" in x[0][1].replace("\\'", "'") and x[0][0].split('X96_523')[1] == x[0][1].split('X96_523')[1]), len(x))
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 35, 85 and 14 mm, evening, HDR+E, day: frame for frame as in 523' % name, all(g), g)
    # ---- 3. the class
    class H(B):
        lib_, on_, base_, says = True, lambda s, b, y: 1 if sum(1 for x in s.did if x[0] == 'on') == 1 else 2, BASE, []
        def __init__(s, **k): s.did = []; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == L_ and 'native' in s.m[cls + '->' + sig][0]:
                s.did.append((name,) + tuple(v))
                if name == 'on': return s.on_(*v)
                q = s.says[v[0]] if v[0] < len(s.says) else None
                if isinstance(q, JThrow): raise q
                return q
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
                if 'learn524' in v[0]:
                    s.did.append(('load', v[0]))
                    if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def do(s, w): n = len(s.lines); k = len(s.did); s.call(L_ + '->%s()V' % w); return s.did[k:], s.lines[n:]
    ON = 'X96_524 learned: GCam looks into the taught list of scenes now, your 20 photos are in it (off: x96_learn524_off.txt, then start the app again): 1'
    p = H(); ok('before the first photo: nothing to tell', p.do('tell') == ([], [])); d, l = p.do('press'); ok('first press: loaded, GCam\'s library found, the taught list switched on, said once', d == [('load', 'x96learn524'), ('on', BASE, 1)] and l == [ON], (d, l)); d, l = p.do('press'); ok('    every press after it: only the switch', d == [('on', BASE, 1)] and l == [], (d, l))
    p.says = ['highlights: 10.00 ms', 'room: 10.00 ms, light 0.05']; d, l = p.do('tell'); ok('a finished picture: a line for each measurement, until there is no more', d == [('say', 0), ('say', 1), ('say', 2)] and l == ['X96_524 scene, highlights: 10.00 ms', 'X96_524 scene, room: 10.00 ms, light 0.05'], (d, l)); p.says = ['x'] * 40; d, l = p.do('tell'); ok('    16 at most', len(l) == 16 and len(d) == 16, len(l))
    p.says = ['a', JThrow('Ljava/lang/RuntimeException;', 'broken')]; d, l = p.do('tell'); ok('    an error on the way: said, no crash', len(l) == 2 and 'broken' in l[1], l)
    p = H(files=(OFF,)); ok('switched off from the start: nothing is loaded, nothing told', p.do('press') == ([], []) and p.do('tell') == ([], [])); p.files.clear(); p.p.pop(OFF, None); d, l = p.do('press'); ok('    without the file after a new start: on', d == [('load', 'x96learn524'), ('on', BASE, 1)] and l == [ON], (d, l)); p.files.add(OFF); p.p.pop(OFF, None); ok('    switched off later: GCam\'s own list', p.do('press') == ([('on', BASE, 0)], []))
    p = H(); p.lib_ = False; d, l = p.do('press'); ok('library missing: said once, exposure as in 523', d == [('load', 'x96learn524')] and len(l) == 1 and 'exposure as in 523' in l[0], (d, l)); ok('    never asked for again', p.do('press') == ([], []) and p.do('tell') == ([], []))
    p = H(); p.on_ = lambda b, y: -3; d, l = p.do('press'); ok('not the GCam library we know: said, never again', l == ['X96_524 learned: this is not the GCam library we know, exposure as in 523: -3'] and p.do('press') == ([], []) and p.do('tell') == ([], []), (d, l))
    p = H(); p.base_ = 0; ok('GCam\'s library is not there yet: nothing', p.do('press') == ([], [])); p.base_ = BASE; ok('    at the next press it is', p.do('press')[0] == [('load', 'x96learn524'), ('on', BASE, 1)])
    # ---- 4. the tone curve is said once
    from top523 import OWNER, top
    LMC = VM(Path(sys.argv[3]) / 'com')
    class C(B):
        def __init__(s, **k): s.points, s.put = OWNER, []; super().__init__(**k); [getattr(s, x).update(getattr(LMC, x)) for x in ('m', 'super', 'static', 'fields')]
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LMC/getToneCurve;': a = Arr('D', len(s.points)); a.a = [d2b(float(x)) for x in s.points]; return a
            if cls == 'Ljava/lang/Double;' and name == 'toString': return '%.17g' % b2d(v[0])
            if cls == 'Lcom/RamPatcher;' and name == 'doubleToHex': return '%.17g' % b2d(v[-1])
            if cls == 'Lcom/RamPatcher;' and name == 'PatchBytesToo': s.put.append(float(v[-1])); return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def write(s): n = len(s.lines); s.put = []; s.go('Lcom/RamPatcher;->setToneCurve', s.new('Lcom/RamPatcher;')); return s.put, s.lines[n:]
    near = lambda x, y: len(x) == len(y) and max(abs(a - b) for a, b in zip(x, y)) < 1e-12; p = C(); g = [p.write() for _ in range(6)]; ok('LMC writes the curve six times: the same every time, said once', all(near(x, top(OWNER)) for x, _ in g) and [len(l) for _, l in g] == [1, 0, 0, 0, 0, 0] and '785>791 825>848 860>916' in g[0][1][0], [len(l) for _, l in g])
    p.points = OWNER[:14] + [.82, .85, .9]; a = p.write(); b = p.write(); p.points = OWNER; c = p.write(); ok('    another curve: said, and the first one again when it comes back', [len(x[1]) for x in (a, b, c)] == [1, 0, 1] and near(c[0], top(OWNER)), [len(x[1]) for x in (a, b, c)])
    p = C(files=('x96_top523_off.txt',)); ok('    with x96_top523_off.txt: as set, nothing said', p.write() == (OWNER, []))
    print('all right' if not V5.bad else '%d WRONG' % V5.bad); sys.exit(V5.bad)
