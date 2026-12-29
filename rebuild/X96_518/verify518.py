"""Host check for X96_518 on the phone model of ../X96_516/verify516.py: the compiled classes. Without a file: SR, GR3, GR1 on every lens call for call as in 517; the room limit of 517 with faces, after a tap, switched off; the test switch of GR3's dark frame.
python3 verify518.py SMALI5_517 SMALI5_518 GCAM_SMALI..."""
import struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
from smalivm import Box
ok = V5.ok; f2i = lambda f: struct.unpack('<i', struct.pack('<f', f))[0]; i2f = lambda i: struct.unpack('<f', struct.pack('<i', i))[0]; d2l = lambda d: struct.unpack('<q', struct.pack('<d', d))[0]
FILE = 'x96_bento10ms518_on.txt'


if __name__ == '__main__':
    A, B = (phone(d, [x for x in sys.argv[3:] if x[0] != '-']) for d in sys.argv[1:3])
    def shot(K, lens, he, mode, **k): p = K(lens=lens, mode=mode, **k); r = p.photo(he=he); return p, r, [round(p.keyms(q), 3) for _, q in p.live], p.faults + p.crash
    for m, name in () if '-short' in sys.argv else (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        for lens in '3459':
            g = []
            for he in 0, 1: (_, x, a, e), (_, y, b, f) = shot(A, lens, he, m), shot(B, lens, he, m); g.append(same(x, y) and a == b and e == f and x['frames'] == y['frames'] > 0)
            ok('%s %s, normal and HDR+E: as in 517, %d frames' % (name, NAME[lens], y['frames']), all(g), g)
    def ask(K, room=129., files=(), floor=0., tapped=0, day=0):
        class S(K):
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3 and v[0] in (0x485, 0x486):
                    if v[0] == 0x486: s.mem[v[1]] = round(i2f(v[-1]), 4); return v[-1]
                    return 0
                return super().invoke(kind, cls, sig, name, params, ret, v)
        p = S(mode='3', files=files); p.mem = {}; p.static['LX96Tap500;->floor:F'] = f2i(floor); p.static['LX96Tap500;->tapped:Z'] = tapped; p.go('LX96Dark483;->ask', d2l(10.), f2i(room), day); return p.mem
    a, b = ask(A, floor=80.9), ask(B, floor=80.9); ok('29 Dec 20:27:36, a face on the television: 517 had no limit (%g), now %g : 1 and at most %.2f times darker' % (a[28], b[28], b[29]), (a[28], a[29], b[28], b[29]) == (0, 0, 6, 1.7) and all(a[i] == b[i] for i in (0, 1, 2, 30)), (a, b))
    for what, k in ('no face, no tap', {}), ('after a tap', dict(floor=95., tapped=1)), ('by day', dict(day=1)), ('switched off, with a face', dict(floor=80.9, files=('x96_lamproom517_off.txt',))): a, b = ask(A, **k), ask(B, **k); ok('%s: as in 517, limit %g' % (what, b[28]), a == b and b[28] == (12 if 'day' in k else 0 if k else 6), (a, b))
    # ---- the dark frame of GR3
    def plan(et, iso, mode='2', files=(FILE,)): p = B(mode=mode, files=files); p.lines.clear(); r = p.go('LX96Short518;->plan', Box('Long', et), Box('Integer', iso)); return tuple(x.v for x in r.a), list(p.lines)
    for et, iso, want in (8000000, 72, (10000000, 58)), (8000000, 56, (10000000, 50)), (8675140, 187, (10000000, 162)), (9991546, 309, (10000000, 309)), (8000000, 50, None), (10000000, 90, None), (30671750, 529, None), (4000000, 400, None):
        r, l = plan(et, iso); ok("GR3's dark frame %d ns ISO %d -> %d ns ISO %d, light x %.3f" % ((et, iso) + r + (r[0] * r[1] / et / iso,)), r == (want or (et, iso)) and len(l) == (want is not None), (r, l))
    ok('the log: ' + plan(8000000, 72)[1][0], True); ok('no file: untouched', plan(8000000, 72, files=()) == ((8000000, 72), [])); ok('GR1 and SR: untouched', all(plan(8000000, 72, mode=m) == ((8000000, 72), []) for m in '13'))
    def burst(files, mode='2', lens='3'): p = B(lens=lens, mode=mode, files=files); r = p.photo(he=0, plan=[(8000000, 72), (12914560, 84)], vf=(20000000, 173)); return p, r, [(round(p.keyms(q) * 1e6), p.iso(q)) for _, q in p.live], p.faults + p.crash
    (p, x, a, e), (q, y, b, f) = burst(()), burst((FILE,)); d = [(u, v) for u, v in zip(a, b) if u != v]; ok('a whole GR3 photo with it: one frame differs, %s; the rest frame for frame' % d, d == [((8000000, 72), (10000000, 58))] and len(a) == len(b) and x['frames'] == y['frames'] > 0 and not e and not f, (a[:4], b[:4], x['frames'], y['frames'], e, f)); (_, x, a, _), (_, y, b, _) = burst((), '3'), burst((FILE,), '3'); ok('   and GR1 with the file: frame for frame the same', a == b and same(x, y))
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
