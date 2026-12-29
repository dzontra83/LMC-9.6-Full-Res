"""Host check for X96_517 on the phone model of ../X96_516/verify516.py: the compiled classes. SR, GR3, GR1 on every lens call for call as in 516; what is handed over when a lamp made a dark frame the reference, and what the log says; the switches of the blurred frames.
python3 verify517.py SMALI5_516 SMALI5_517 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3, classes4 of 516)"""
import math, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
ok = V5.ok; f2i = lambda f: struct.unpack('<i', struct.pack('<f', f))[0]; d2l = lambda d: struct.unpack('<q', struct.pack('<d', d))[0]; i2f = lambda i: struct.unpack('<f', struct.pack('<i', i))[0]


if __name__ == '__main__':
    A, B = (phone(d, [x for x in sys.argv[3:] if x[0] != '-']) for d in sys.argv[1:3])
    def shot(K, lens, he, mode): p = K(lens=lens, mode=mode); r = p.photo(he=he); return p, r, [round(p.keyms(q), 3) for _, q in p.live], p.faults + p.crash
    for m, name in () if '-short' in sys.argv else (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        for lens in '3459':
            g = []
            for he in 0, 1: (_, x, a, e), (_, y, b, f) = shot(A, lens, he, m), shot(B, lens, he, m); g.append(same(x, y) and a == b and e == f and x['frames'] == y['frames'] > 0)
            ok('%s %s, normal and HDR+E: as in 516, %d frames' % (name, NAME[lens], y['frames']), all(g), g)
    # ---- the room over a lamp
    def lamp(K, files=(), floor=0., taken=True, cut=None, want=None):
        class S(K):
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3 and v[0] in (0x485, 0x486):
                    if v[0] == 0x486: s.mem[v[1]] = v[-1]; s.order.append((v[1], round(i2f(v[-1]), 4))); return v[-1]
                    return s.mem.get(v[1], 0)
                return super().invoke(kind, cls, sig, name, params, ret, v)
        p = S(mode='3', files=files); p.mem, p.order = {4: 7}, []; p.static['LX96Tap500;->floor:F'] = f2i(floor); p.lines.clear(); return p
    def ask(p, tet, room, day): p.order.clear(); p.go('LX96Dark483;->ask', d2l(tet), f2i(room), day); return dict(p.order), list(p.order)
    deep = lambda room: 1.7 - .4 * math.log(min(max(room / 400, 1), 3)) / math.log(3)
    for room, what in (309., 'the 85 mm photo of 29 Dec'), (112., 'the 35 mm one'), (700., 'little light'), (1366., 'a dark place'), (2427., 'street lamp'):
        a, b = ask(lamp(A), 17.2, room, 0), ask(lamp(B), 17.2, room, 0); ok('%s, room %.0f: 6 : 1, at most %.2f times darker' % (what, room, deep(room)), b[0][28] == 6 and abs(b[0][29] - deep(room)) < 1e-4 and all(b[0][i] == a[0][i] for i in (0, 1, 2)), (a, b))
    o = b[1]; ok('   handed over while nothing is taken yet: closed first, opened last', o[0] == (1, 0) and o[-1][0] == 1 and o[-1][1] > 0 and [i for i, _ in o].count(1) == 2 and dict(o)[30] == 0, o)
    for what, k, day in ('after a tap or with faces', dict(floor=500.), 0), ('switched off', dict(files=('x96_lamproom517_off.txt',)), 0), ('outdoors by day', {}, 1):
        a, b = ask(lamp(A, **{x: y for x, y in k.items() if x == 'floor'}), 17.2, 309., day)[0], ask(lamp(B, **k), 17.2, 309., day)[0]; ok('%s: as in 516, limit %g' % (what, b[28]), b[29] == 0 and all(b[i] == a[i] for i in (0, 1, 2, 28)) and b[28] == (12 if day else 0), (a, b))
    def tell(K, yes, cut, to, **k): p = lamp(K, **k); ask(p, 17.2, 309., 0); p.mem[4] += yes; p.mem[3] = f2i(330.1); p.mem[30], p.mem[31] = f2i(cut), f2i(to); p.lines.clear(); p.go('LX96Dark483;->told', 1); n = list(p.lines); p.lines.clear(); p.go('LX96Dark483;->told', 1); assert not p.lines; return n, p
    old = tell(A, 1, 0, 0)[0]; n, p = tell(B, 1, 1.7, 10.1); line = 'X96_517 lamp in the picture: room planned 1.70 times darker, 10.1 times the white of the photo instead of 17.2 (off: x96_lamproom517_off.txt)'; ok('the log: ' + line, n == [line] + old and i2f(p.mem[28]) == 0, (n, old))
    n = tell(B, 1, 0, 0)[0]; ok('the log: ' + n[0], n == ['X96_517 lamp in the picture: the room is not over 6 times the white of the photo, it stays'] + old, n)
    n = tell(B, 0, 0, 0)[0]; ok('GCam did not ask: ' + n[0], n == tell(A, 0, 0, 0)[0] == ['X96_484 GCam did not ask for the planned brightness'], n); n = tell(B, 1, 0, 0, files=('x96_lamproom517_off.txt',))[0]; ok('switched off: the log as in 516', n == old, n)
    # ---- blurred frames
    def press(files=()):
        class S(B):
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3 and v[0] in (0x490, 0x491, 0x492):
                    if v[0] == 0x492: s.got.append((v[1], v[-1])); return v[-1]
                    return 1 if v[0] == 0x490 else 0
                return super().invoke(kind, cls, sig, name, params, ret, v)
        p = S(files=files); p.got = []; p.static['LX96Sharp490;->hook:I'] = 1; p.go('LX96Sharp490;->shot', Obj('Lcom/google/googlex/gcam/ShotParams;', a=7)); return p.got
    a, b = 'x96_dimblur516_off.txt', 'x96_dimblur517_off.txt'
    for files, want, what in ((), 3, 'every mode looks at its frames in little light'), ((b,), 1, 'off: GR1 only, as in 516'), ((a,), 2, '516 off: SR and GR3 only'), ((a, b), 0, 'both off: as in 515'): g = press(files); ok('blurred frames: ' + what, g == [(0, 1), (24, want)], g)
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
