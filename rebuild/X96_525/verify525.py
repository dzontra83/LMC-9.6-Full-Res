"""Host check for X96_525 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 524; X96Res525: when the step is switched on and off, what goes to the log.
(What the native code does to GCam's last merge step: test/last525.c, run by test/check525.py.)
python3 verify525.py SMALI5_524 SMALI5_525 SMALI4 GCAM_SMALI...        (SMALI4: classes4 of 523; GCAM_SMALI: classes2 of 516, classes, classes3)"""
import sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_516')]
from verify516 import *
from smalivm import JThrow
ok = V5.ok; OFF = 'x96_res525_off.txt'; gc = sys.argv[4:]; BASE = 0x7100000000; L_ = 'LX96Res525;'


if __name__ == '__main__':
    A, B = (phone(d, gc + [sys.argv[3]]) for d in sys.argv[1:3])
    # ---- 1. text
    f = [{str(p.relative_to(d)): [l.strip() for l in p.read_text().split('\n') if l.strip()] for p in Path(d).rglob('*.smali')} for d in sys.argv[1:3]]; new = sorted(set(f[1]) - set(f[0])); other = sorted(k for k in f[0] if f[0][k] != f[1][k])
    ok('classes5: X96Res525 is new, three others differ', new == ['X96Res525.smali'] and not set(f[0]) - set(f[1]) and other == ['X96Learn524.smali', 'X96Soft496.smali', 'acquire.smali'], (new, other))
    a, b = ('\n'.join(l for l in x['X96Learn524.smali'] if not l.startswith('#')) for x in f); m = lambda t: t[t.index('.method public static declared-synchronized press()V'):].split('.end method')[0]
    ok('X96Learn524: press() is the same but for its lock, which is in v6 now; everything else word for word', a.replace(m(a), '') == b.replace(m(b), '') and m(a).replace('v5', 'v6').replace('.locals 6', '.locals 7') == m(b) and 'v5' in m(a) and 'v5' not in m(b))
    for c, w in (('acquire', 'press'), ('X96Soft496', 'tell')):
        a, b = (x[c + '.smali'] for x in f); line = 'invoke-static {}, LX96Res525;->%s()V' % w; i = b.index(line); rest = b[:i] + b[i + 1:]; x = [(l, m) for l, m in zip(a, rest) if l != m]
        ok('%s: one call more, right behind that of 524%s' % (c, ', and the start line' if c == 'acquire' else ''), b.count(line) == 1 and b[i - 1] == 'invoke-static {}, LX96Learn524;->%s()V' % w and len(a) == len(rest) and (not x if c != 'acquire' else len(x) == 1 and 'X96_525 merge 1 (GR1): last step made for quad frames' in x[0][1] and x[0][0].split('X96_524')[1] == x[0][1].split('X96_524')[1]), len(x))
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 35, 85 and 14 mm, evening, HDR+E, day: frame for frame as in 524' % name, all(g), g)
    # ---- 3. the classes. Locks and pairs of registers: the build script asks tools/dex/tyck.py about every method (524 had such a mistake)
    class H(B):
        lib_, on_, base_, says = True, lambda s, b, y: 1 if sum(1 for x in s.did if x[0] == 'on') == 1 else 2, BASE, []
        def __init__(s, **k): s.did = []; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == L_ and 'native' in s.m[cls + '->' + sig][0]:
                s.did.append((name,) + tuple(v))
                if name == 'on': return s.on_(*v)
                q = s.says.pop(0) if s.says else None
                if isinstance(q, JThrow): raise q
                return q
            if cls == 'Lacquire;' and name == 'base469': return s.base_
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
                if 'res525' in v[0]:
                    s.did.append(('load', v[0]))
                    if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def do(s, w): n = len(s.lines); k = len(s.did); s.call(L_ + '->%s()V' % w); return s.did[k:], s.lines[n:]
    ON = 'X96_525 merge 1: last step made for quad frames, moving things keep their detail and colour (GR1 only, off: x96_res525_off.txt): 1'
    p = H(); ok('before the first photo: nothing to tell', p.do('tell') == ([], [])); d, l = p.do('press'); ok('first press: loaded, GCam\'s library found, switched on, said once', d == [('load', 'x96res525'), ('on', BASE, 1)] and l == [ON], (d, l)); d, l = p.do('press'); ok('    every press after it: only the switch', d == [('on', BASE, 1)] and l == [], (d, l))
    p.says = ['17 frames', '16 frames']; d, l = p.do('tell'); ok('a finished picture: a line for each merge, until there is no more', d == [('say',)] * 3 and l == ['X96_525 merge 1: 17 frames', 'X96_525 merge 1: 16 frames'], (d, l)); p.says = ['x'] * 40; d, l = p.do('tell'); ok('    8 at most', len(l) == 8 and len(d) == 8, len(l))
    p.says = ['a', JThrow('Ljava/lang/RuntimeException;', 'broken')]; d, l = p.do('tell'); ok('    an error on the way: said, no crash', len(l) == 2 and 'broken' in l[1], l)
    p = H(files=(OFF,)); ok('switched off from the start: nothing is loaded, nothing told', p.do('press') == ([], []) and p.do('tell') == ([], [])); p.files.clear(); p.p.pop(OFF, None); d, l = p.do('press'); ok('    without the file after a new start: on', d == [('load', 'x96res525'), ('on', BASE, 1)] and l == [ON], (d, l)); p.files.add(OFF); p.p.pop(OFF, None); ok('    switched off later: GCam\'s own step', p.do('press') == ([('on', BASE, 0)], []))
    p = H(); p.lib_ = False; d, l = p.do('press'); ok('library missing: said once, last step as in 524', d == [('load', 'x96res525')] and len(l) == 1 and 'last step as in 524' in l[0], (d, l)); ok('    never asked for again', p.do('press') == ([], []) and p.do('tell') == ([], []))
    p = H(); p.on_ = lambda b, y: -3; d, l = p.do('press'); ok('not the GCam library we know: said, never again', l == ['X96_525 merge 1: this is not the GCam library we know, last step as in 524: -3'] and p.do('press') == ([], []) and p.do('tell') == ([], []), (d, l))
    p = H(); p.base_ = 0; ok('GCam\'s library is not there yet: nothing', p.do('press') == ([], [])); p.base_ = BASE; ok('    at the next press it is', p.do('press')[0] == [('load', 'x96res525'), ('on', BASE, 1)])
    p = H(); p.call('LX96Learn524;->press()V'); ok('X96Learn524 still does its part at the press', any('X96_524 learned' in l for l in p.lines), p.lines)
    print('all right' if not V5.bad else '%d WRONG' % V5.bad); sys.exit(V5.bad)
