"""Host check for X9U_021 on the phone model of ../X9U_020/verify020.py: photos of all lenses as in 020; the colour matrix of the camera (values of DB's photos, 27 and 28 Dec) and what LMC makes of it; the tone curve; the off files.
python3 verify021.py SMALI5_020 SMALI5_021 SMALI4_021 GCAM_SMALI..."""
import re, shutil, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019', 'X9U_020': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify018 as V, verify020 as U
from verify020 import *
from smalivm import VM, f2b, b2f, d2b, b2d
F9 = 'Lcom/google/googlex/gcam/FloatArray9;'; CO = 'LX96Phone;->colour(%sLjava/lang/Object;)%s' % (F9, F9); CU = 'LX96Phone;->curve([D)[D'
# the camera's matrix x 128 in the session 019 to 021 ask for, and in a normal one: same lens, same kind of light
PAIRS = {'2': (('197 -56 -13 -26 190 -36 1 -70 197', '228 -92 -8 -33 192 -31 7 -107 228'), ('186 -50 -8 -20 177 -30 5 -63 185', '218 -83 -8 -29 187 -30 9 -97 216')),
         '3': (('212 -98 13 -17 177 -32 2 -114 240', '256 -138 10 -33 195 -33 -3 -135 267'), ('195 -85 18 -15 155 -12 6 -81 203', '245 -127 9 -27 187 -32 -1 -124 253')),
         '4': (('217 -82 -7 -19 190 -43 3 -66 192', '223 -65 -30 -29 203 -47 2 -89 215'), ('197 -57 -12 -18 171 -25 6 -62 184', '201 -50 -23 -22 186 -36 2 -69 195')),
         '5': (('166 -43 4 7 125 -3 18 -100 209', '234 -101 -5 -39 177 -10 -4 -115 247'), ('177 -45 -3 7 125 -4 15 -91 205', '212 -78 -7 -24 148 4 6 -90 211'))}
nums = lambda s: [int(x) for x in s.split()]; ROLE = {'2': '3', '3': '4', '4': '5', '5': '9'}
CURVE = [0, .0376, .0854, .1467, .2205, .3030, .3891, .4767, .5588, .6340, .7044, .7688, .8302, .8858, .9357, .9738, 1.0]


def phone(d, gcam):
    Q = U.phone(d, gcam)

    class K(Q):
        slot = ''; front = 0
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == F9 and name == 'a' and len(v) == 2: return f2b(v[0].f['m'][v[1]])
            if cls == F9 and name == 'b': v[0].f['m'][v[1]] = b2f(v[2]); return
            if cls == 'LX96Side494;' and name in ('back', 'side'): return s.slot if name == 'back' else s.front
            if name == 'b' and v and getattr(v[0], 'cls', '') == 'Lpro;' and 'id' in v[0].f: return v[0].f['id']
            if cls == '[D' and name == 'clone': a = Arr('D', len(v[0].a)); a.a = list(v[0].a); return a
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def matrix(s, cam, m, light, kind=32777):
            if kind is not None: s.static['LX96Phone;->kind:I'] = kind
            s.p.update({'X96VET': Box('Long', int(light // 100)), 'X96VISO': Box('Integer', 100)}); a = Obj(F9, m=[x / 128 for x in nums(m)]); r = s.call(CO, a, Obj('Lpro;', id=cam)); assert r is a; return [x * 128 for x in a.f['m']]
        def curve(s, c): a = Arr('D', len(c)); a.a = [d2b(x) for x in c]; r = s.call(CU, a); return [b2d(x) for x in r.a]
    return K


def lmc(folder, m, sat='1.08', r='0.95', g='0.95', warm='0.9'):
    """LMC's own step after ours, on its smali: saturation and warmth of DB's settings file, 10x"""
    import math
    t = Path(tempfile.mkdtemp()); shutil.copy(Path(folder) / 'mod/Color/ColorTransformSaturation.smali', t); S = {'pref_satcct_key': sat, 'pref_satcct_r_key': r, 'pref_satcct_g_key': g, 'pref_satcct_b_key': '1', 'pref_autocct_key': '1', 'pref_colortransform_adjust_key': '1', 'pref_wbcorrection_key': '1',
                                                                                                'pref_wbcolor_space_key': '1', 'pref_cct_wbintensity_key': '1.0', 'pref_cct_wboffset_key': warm}
    class L(VM):
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'Lmod/lens/LensValue;': return v[0]
            if cls == 'Lmod/Fix/Pref;': x = S.get(v[0]); return int(float(x or 0)) if name.startswith('MenuValue') else f2b(float(x) if x else 1.0 if 'Def_1' in name else 0.0)
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def api(s, cls, name, params, ret, v, sig):
            if cls == 'Ljava/lang/Float;' and name == 'toString': return ''
            if cls == 'Ljava/lang/Math;':
                f = {'max': max, 'min': min, 'abs': abs, 'log': math.log, 'pow': math.pow, 'sqrt': math.sqrt, 'cos': math.cos, 'sin': math.sin, 'toRadians': math.radians}[name]; g, h = {'D': (b2d, d2b), 'F': (b2f, f2b), 'I': (int, int)}[params[0]]; return h(f(*map(g, v)))
            return super().api(cls, name, params, ret, v, sig)
    vm = L(t); shutil.rmtree(t); [vm.static.__setitem__('Lmod/Color/ColorTransformSaturation;->WB%d:F' % i, f2b(1.0)) for i in (1, 2, 3)]; a = Arr('F', 9); a.a = [f2b(x) for x in m]
    return [b2f(x) for x in vm.call('Lmod/Color/ColorTransformSaturation;->a([F)[F', a).a]


if __name__ == '__main__':
    A, B = U.phone(sys.argv[1], sys.argv[4:]), phone(sys.argv[2], sys.argv[4:]); OFFS = ('x9u_color021_off.txt', 'x9u_tone021_off.txt')
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K, f in (A, ()), (B, ()), (B, OFFS): p = K(lens=lens); p.files.update(f); p.photo(he=he); x = p.photo(he=he); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], troubles(p, x, 20 if he else 17)))
            ok('%s %s: photo as in 020, also with the off files' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0] == r[1] == r[2] and not r[1][2], r[1][2] or '%d frames' % r[1][1][1])
        p = B(lens=lens); p.photo(he=0); t = p.call('LX96Phone;->type(I)I', 0); ok('   session kind kept for the colours', (t, p.static['LX96Phone;->kind:I']) == (32777, 32777), t)
        p.files.add('x9u_ses019_off.txt'); q = B(lens=lens); q.files.add('x9u_ses019_off.txt'); q.photo(he=0); t = q.call('LX96Phone;->type(I)I', 0); cam = {v: k for k, v in ROLE.items()}[lens]
        ok('   normal session: matrix left alone', t == 0 and q.matrix(cam, PAIRS[cam][0][0], 3.6e8, None) == nums(PAIRS[cam][0][0]), t)
    near = lambda a, b, e: max(abs(x - y) for x, y in zip(a, b)) <= e; show = lambda m: ' '.join('%.0f' % x for x in m)
    for cam, role in ROLE.items():
        (d0, d1), (n0, n1) = PAIRS[cam]; p = B(lens=role); p.photo(he=0); q = B(lens=role); q.photo(he=0); q.files.add('x9u_color021_all.txt'); o = B(lens=role); o.photo(he=0); o.files.update(('x9u_color021_all.txt', 'x9u_color021_off.txt'))
        a = p.matrix(cam, d0, 3.6e8); b = q.matrix(cam, d0, 3.6e8); c = q.matrix(cam, n0, 5e11); e = o.matrix(cam, d0, 3.6e8)
        ok('%s: matrix %s' % (NAME[role], 'of a normal session' if cam == '5' else 'left alone'), near(a, nums(d1), 2.2) if cam == '5' else a == nums(d0), show(a)); ok('   all lenses, day and night', near(b, nums(d1), 2.2) and near(c, nums(n1), 3.5), show(b) + ' | ' + show(c)); ok('   off file', e == nums(d0))
        grey = lambda m, z: max(abs(sum(m[i:i + 3]) - sum(z[i:i + 3])) for i in (0, 3, 6)); ok('   grey stays grey', grey(b, nums(d0)) < 2.1 and grey(c, nums(n0)) < 3, '%.2f %.2f of 128' % (grey(b, nums(d0)), grey(c, nums(n0))))
    p = B(lens='9'); p.photo(he=0); d0, d1 = PAIRS['5'][0]; ok('10x that has its normal matrix already: left alone', p.matrix('5', d1, 3.6e8) == nums(d1)); ok('   no matrix (1 0 0 ...): left alone', p.matrix('5', '128 0 0 0 128 0 0 0 128', 3.6e8) == nums('128 0 0 0 128 0 0 0 128'))
    m = [p.matrix('5', d0, x)[0] for x in (1e8, 1e10, 3e10, 1e11, 3e11, 1e13)]; ok('   between day and night', m[0] == m[1] > m[2] > m[3] > m[4] and m[4] - m[5] < .1, show(m))
    n = lmc(sys.argv[3], [x / 128 for x in p.matrix('5', d0, 3.6e8)]); w = [1.919, -.850, -.043, -.318, 1.397, -.082, -.050, -1.003, 2.029]; ok('   after LMC: as in the photo of 018, 28 Dec 10:40', near(n, w, .02), ' '.join('%.3f' % x for x in n))
    n = lmc(sys.argv[3], [x / 128 for x in nums(d0)]); w = [1.35946929, -.37253505, .0309894681, .0504288711, .981268704, -.0258812178, .131777257, -.879207194, 1.71615553]; ok('   (the model of LMC: photo of 020 to the last digit)', near(n, w, 2e-6), ' '.join('%.3f' % x for x in n))
    ids = {'Lmod/lens/IdentifyIds;->GetBackId_%s:I' % k: v for k, v in (('Main', 2), ('2', 3), ('3', 4), ('4', 5), ('5', 2))}; p.static.update(ids)      # as in the OPPO's settings file
    suf = lambda x: x.call('LX96Phone;->suffix(Ljava/lang/String;)Ljava/lang/String;', '5'); s5 = suf(p); p.slot = s5; g = p.curve(CURVE); f = [1, .74, .76, .81, .86, .92, .98] + [1] * 10
    ok('tone curve of the 10x (%s)' % s5, s5 == '_4' and near(g, [x * y for x, y in zip(CURVE, f)], 1e-6) and all(x < y for x, y in zip(g, g[1:])), ' '.join('%.3f' % x for x in g[:8]))
    st = [(y - x) * 16 for x, y in zip(g, g[1:])]; ok('   no kink: steps grow, then fall', all(x <= y + .02 for x, y in zip(st, st[1:6])), ' '.join('%.2f' % x for x in st[:9]))
    for k in ['', '_2', '_3', '_5']: p.slot = k; ok('   lens %s: as set' % (k or 'main'), p.curve(CURVE) == CURVE)
    p.slot = s5; p.front = 1; ok('   front camera: as set', p.curve(CURVE) == CURVE); p.front = 0; ok('   other length: as set', p.curve(CURVE[:9]) == CURVE[:9]); q = B(lens='9'); q.static.update(ids); q.slot = s5; q.files.add('x9u_tone021_off.txt'); q.photo(he=0); ok('   off file', q.curve(CURVE) == CURVE)
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
