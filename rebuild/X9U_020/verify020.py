"""Host check for X9U_020 on the phone model of ../X9U_019/verify019.py: photos of all lenses as in 019; the told noise; the vignette; which picture gets which step; every off file.
python3 verify020.py SMALI5_019 SMALI5_020 GCAM_SMALI..."""
import math, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify018 as V, verify019 as W
from verify019 import *
AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'; GO = 'LX96Grid020;->go(JIIIIII)V'


def phone(d, gcam):
    Q = W.phone(d, gcam)

    class K(Q):
        found = 990; size = 0; moved = 1
        def __init__(s, *a, **k): s.did = []; s.jni = []; s.lib_ = []; super().__init__(*a, **k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if name == 'ShotParams_extra_finish_vignetting_enabled_set': s.jni.append((v[0], v[-1])); return
            if cls == 'LX96Grid020;' and name in ('start', 'step', 'sharpen') and 'static' in kind:
                s.did.append((name,) + tuple(x - (1 << 32) if isinstance(x, int) and x >> 31 == 1 else x for x in ([v[0]] + [x for x in v[1:] if x is not None][-5:] if name == 'start' else v[-2:]))); return s.size if name == 'start' else s.found if name == 'step' and v[0] == 1 else 24000 * 1024 // 1024
            if cls == 'LX96Uw497;' and name in ('start', 'step', 'said'): s.did.append(('edges ' + name,) + tuple(v[-2:] if name == 'step' else ())); return {'start': 0, 'said': 376}.get(name, s.moved)
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary': s.lib_.append(v[0]); return
            if cls == 'Ljava/lang/Thread;' and v and name == '<init>' and len(v) > 1 and getattr(v[1], 'cls', '') in ('LX96Grid020;', 'LX96Uw497;'): v[0].f['job2'] = v[1]; return
            if cls == 'Ljava/lang/Thread;' and v and isinstance(v[0], Obj) and 'job2' in v[0].f and name in ('start', 'join'): name == 'start' and s.call(v[0].f['job2'].cls + '->run()V', v[0].f['job2']); return
            if cls == 'Lacquire;' and name in ('portrait164', 'bento192', 'merge217', 'zs') or cls == 'LX96Sharp490;' and name == 'shot': return
            if v and v[0] is not None and v[0] is s.static.get('LX96Phone;->photos:Ljava/util/ArrayDeque;') or v and 'it20' in getattr(v[0], 'f', {}):
                o = v[0]; o.f.setdefault('q', [])
                if name == 'iterator': return Obj('Ljava/util/Iterator;', it20=list(o.f['q']))
                if name == 'hasNext': return int(bool(o.f['it20']))
                if name == 'next': return o.f['it20'].pop(0)
                q = o.f['q']; return {'addLast': lambda: q.append(v[1]), 'size': lambda: len(q), 'isEmpty': lambda: int(not q), 'getFirst': lambda: q[0], 'removeFirst': lambda: q.pop(0)}[name]()
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def isa(s, x, t, cast): return True if t == '[J' and isinstance(x, Arr) else super().isa(x, t, cast)
        def math(s, op, a, r): return super().math(op, a, r)
        def picture(s, w=8160, h=6144): s.did = []; s.lib_ = []; n = len(s.lines); s.call(GO, 0x7000, w, h, 3, w * 3, 1, 3); return s.did, [l for l in s.lines[n:] if 'X9U_020' in l]
        def told(s, S, O): a = Arr('L', 4); a.a = [Obj('Landroid/util/Pair;', first=Box('Double', S), second=Box('Double', O)) for _ in range(4)]; a.kind_ = '[Landroid/util/Pair;'; r = s.call('LX96Phone;->noise(Ljava/lang/Object;)Ljava/lang/Object;', a); g = lambda x: x if isinstance(x, float) else smalivm.b2d(x); return [(g(p.f['first'].v), g(p.f['second'].v)) for p in r.a], r is a
    return K


if __name__ == '__main__':
    A, B = phone(sys.argv[1], sys.argv[3:]), phone(sys.argv[2], sys.argv[3:]); OFFS = ('x9u_grid020_off.txt', 'x9u_merge020_off.txt', 'x9u_sharp020_off.txt', 'x9u_edges020_off.txt', 'x9u_corner020_off.txt', 'x9u_even020_off.txt')
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K, f in (A, ()), (B, ()), (B, OFFS): p = K(lens=lens); p.files.update(f); p.photo(he=he); x = p.photo(he=he); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], troubles(p, x, 20 if he else 17)))
            ok('%s %s: photo as in 019, also with all off files' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0] == r[1] == r[2] and not r[1][2], r[1][2] or '%d frames' % r[1][1][1])
        for f, want in ((), [(0x5000, 0)]), (('x9u_corner020_off.txt',), []): p = B(lens=lens); p.files.update(f); p.photo(he=0); p.jni = []; p.call(AP, p.new('Lacquire;'), Obj(V.SHOT, a=0x5000), Box('Float', 0.0)); ok('   vignette%s' % (' with the off file' if f else ''), p.jni == want, p.jni)
        p = B(lens=lens); p.photo(he=0); q = A(lens=lens); q.photo(he=0); T = [(2.17e-4, 1.4e-6), (4.33e-4, 2.8e-6), (1.2e-3, 1e-5), (2.9e-3, 4e-5), (6e-3, 1e-4)]; g = [p.told(*t)[0][0] for t in T]; o = [q.told(*t)[0][0] for t in T]
        if lens in '35': ok('   told noise as in 019', g == o, ' '.join('%.2g' % x[0] for x in g))
        else:
            a, b = (4e-3, 5e-5) if lens == '9' else (4e-4, 5e-6); want = [(s + a * max(0, min(1, (3e-3 - s) / 2.5e-3)), c + b * max(0, min(1, (3e-3 - s) / 2.5e-3))) for s, c in T]; ok('   told noise', all(abs(x / y - 1) < 1e-9 for u, v in zip(g, want) for x, y in zip(u, v)) and o == T, ' '.join('%.2g>%.2g' % (t[0], x[0]) for t, x in zip(T, g)))
            z = B(lens=lens); z.files.add('x9u_merge020_off.txt'); z.photo(he=0); ok('   told noise, off file', z.told(*T[0])[1])
    fl = lambda b: struct.unpack('<f', struct.pack('<I', b & 0xffffffff))[0]; bi = lambda f: struct.unpack('<i', struct.pack('<f', f))[0]; ev = 'LX96Phone;->even(IIIIF)F'
    for lens, top in ('3', .65), ('4', .65), ('5', .65), ('9', .3):
        for light, part in (3e8, 1), (6e9, .7), (4e10, .4):
            p = B(lens=lens); p.photo(he=0); p.p.update({'X96VET': Box('Long', int(light // 100)), 'X96VISO': Box('Integer', 100)}); m = [[fl(p.call(ev, x, y, 17, 13, bi(2.0))) for x in range(17)] for y in range(13)]
            c = [math.log2(m[y][x] / 2) for y, x in ((0, 0), (0, 16), (12, 0), (12, 16))]; q = [m[y][x] for y, x in ((6, 8), (5, 10), (3, 12), (1, 15), (0, 16))]
            ok('   lens correction %s' % NAME[lens], all(abs(z - top * part) < 1e-3 for z in c) and abs(q[0] - 2) < 1e-6 and q == sorted(q) and max(map(max, m)) <= 2 * 2 ** top + 1e-3, 'corner %.2f stops, at half the way %.2f' % (c[0], math.log2(m[3][12] / 2)))
        p = B(lens=lens); p.photo(he=0); p.files.add('x9u_even020_off.txt'); ok('   lens correction, off file', all(p.call(ev, x, y, 17, 13, bi(1.7)) == bi(1.7) for y in range(13) for x in range(17)))
    p = B(lens='3'); p.photo(he=0); ok('   lens correction, map of one column or row', p.call(ev, 0, 0, 1, 1, bi(1.7)) == p.call(ev, 0, 0, 1, 9, bi(1.7)) == bi(1.7))
    H = lambda n, *a: sorted([(n,) + a + (i,) for i in (0, 1)]); both = lambda d, i, *w: sorted(d[i:i + 2]) == H(*w)
    p = B(lens='9'); p.photo(he=1, plan=[(3000000, 100)] * 15, vf=(3400000, 100)); d, l = p.picture(); ok('10x: grid, then sharper', d[0] == ('start', 0x7000, 8160, 6144, 3, 24480, 1) and both(d, 1, 'step', 0) and d[3] == ('step', 1, 0) and both(d, 4, 'step', 2) and d[6] == ('sharpen', 120, -1) and both(d, 7, 'sharpen', 120) and len(d) == 9, l[-1]); ok('   library', p.lib_ == ['x96grid020'], p.lib_)
    for lens, w, h in ('3', 8160, 6128), ('5', 8160, 6144): p = B(lens=lens); p.photo(he=1); p.found = 12; d, l = p.picture(w, h); ok('%s: grid only asked and nearly nothing found, not sharper' % NAME[lens], not [x for x in d if x[0] in ('sharpen', 'edges start')] and len(d) == 6, l[-1])
    p = B(lens='4'); p.photo(he=1); d, l = p.picture(8192, 6144); ok('14 mm: colours first, then the grid, no lens correction of the vivo', d[0] == ('edges start',) and [x for x in d if x[0] == 'edges step'] and max(x[1] for x in d if x[0] == 'edges step') == 2 and d.index(('start', 0x7000, 8192, 6144, 3, 24576, 1)) > max(i for i, x in enumerate(d) if x[0].startswith('edges')) and not [x for x in d if x[0] == 'sharpen'], l[-2:])
    for f, lens, size, gone in (OFFS[0], '9', (8160, 6144), 'step'), (OFFS[2], '9', (8160, 6144), 'sharpen'), (OFFS[3], '4', (8192, 6144), 'edges start'): p = B(lens=lens); p.files.add(f); p.photo(he=0); d, l = p.picture(*size); ok('   %s' % f, not [x for x in d if x[0] == gone] and d, l[-1:])
    p = B(lens='9'); p.photo(he=0); ok('12 MP: nothing', not p.picture(4080, 3072)[0]); p.size = 1; ok('unknown kind of picture: only asked', [x[0] for x in p.picture()[0]] == ['start'])
    # which lens a finished picture is from
    note, photo = 'LX96Phone;->note(Ljava/lang/String;)V', 'LX96Phone;->photo()[J'; J = lambda p: [int(x) for x in p.call(photo).a][:2]; p = B(lens='9'); p.photo(he=0); [J(p) for _ in range(8)]; p.p.update({'X96VET': Box('Long', 1000000), 'X96VISO': Box('Integer', 300)})
    p.call(note, '5'); p.call(note, '5'); a = J(p); p.call(note, '4'); b = J(p); c = J(p); d = J(p); ok('photos in work: one lens is certain, two are not, none left', (a[0], b[0], c[0], d) == (5, 0, 4, [0, 0]) and a[1] == 300000000, (a, b, c, d))
    p.call(note, '4'); p.call(note, '5'); p.found = 990; d1 = p.picture()[0]; p.found = 20; d2 = p.picture()[0]; p.call(note, '5'); p.call(note, '4'); d3 = p.picture()[0]
    ok('   not certain: sharper only with the grid in it', bool([x for x in d1 if x[0] == 'sharpen']) and bool([x for x in d2 if x[0] == 'sharpen']) and not [x for x in d3 if x[0] == 'sharpen'])
    pw = 'LX96Grid020;->power(J)I'; g = [p.call(pw, int(x)) for x in (0, 3e8, 2e9, 6.3e9, 2e10, 1e12)]; ok('sharper by the light', g[0] == g[1] == g[2] == 120 and 84 <= g[3] <= 86 and g[4] == g[5] == 50, g)
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
