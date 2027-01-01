"""Host check for X96_529 on the phone model of ../X96_528/verify528.py: the compiled classes of the finished APK.
X96Base529 alone against the rule once more in Python, 6000 made-up bursts. Whole GR1 photos: the burst of 1 Jan 2027 06:37 (light, contrast and shares as in his log and GCam's report), the same with the jump between the dark and the regular
frames, a blurred frame, off, by day; same light in all frames: frame for frame as in 528, GR1, GR3 and SR. What the light step is asked. (What it does with it: test/light529.py.)
python3 verify529.py SMALI5_528 SMALI5_529 SMALI2_526 SMALI4 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; SMALI2, SMALI4: classes2 and classes4 of 528; GCAM_SMALI: classes, classes3)"""
import difflib, random, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_528')]
import verify528 as Z
from verify528 import *
ok = W.V.ok; OFF = 'x96_burnt529_off.txt'; N_ = 'LX96Base529;'


def rule(info, b, day, off):                                                                       # the two rules once more
    if b < 0 or day or off or not info[b] or info[b][0] != 0 or not info[b][6] > 2e-4: return b
    l = lambda d: d[2] * d[4]; c = min((i for i, d in enumerate(info) if d and d[0] == 0), key=lambda i: (l(info[i]), i)); d, e = info[b], info[c]
    if c == b or not 2 * e[6] < d[6] or not l(d) / l(e) > 1.05: return b
    return b if d[3] > 3 * d[5] and e[3] * (l(d) / l(e)) ** 2 < .6 * d[3] else c
def rule2(info, up, n, top, day, off):
    up = list(up); l = lambda d: d[2] * d[4]; least = lambda k: min((d for d in info if d and d[0] == k), key=l, default=None)
    if day or off or n < 1 or top < 1 or not least(top) or not l(least(top)) > 0: return up
    for k in range(top):
        d = least(k)
        if d and l(d) > 1.05 * l(least(top)) and d[6 + k] * n > up[k]: up[k] = d[6 + k] * n
    return up


def story(d, gc, clock=False):
    class K(real(d, gc, clock)):
        """tale: for the i-th frame that is looked at, 1 / its light and the kinds of the burst -> its own light against its exposure, contrast, shares over the white of each kind; None: 528's"""
        tale = None
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Dark483;' and name == 'measure' and s.tale:
                a = super().invoke(kind, cls, sig, name, params, ret, v); p = [b2d(x) if isinstance(x, int) else x for x in v[0].f['part'].a]; x = [b2d(x) if isinstance(x, int) else x for x in a.a]
                q, con, sh = s.tale(s.seen_, x[4], p); s.seen_ += 1; a.a = [D_(y) for y in [x[0], x[1], 100. / x[4] * q, con, x[4], x[5]] + list(sh)]; return a
            if cls == 'LX96Light521;' and name == 'on': s.wants_.append(v[-1]); return 1
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def __init__(s, *a, **k): s.seen_, s.wants_ = 0, []; super().__init__(*a, **k)
    return K


if __name__ == '__main__':
    d5 = sys.argv[1:3]; gc = [sys.argv[3]] + sys.argv[5:] + [sys.argv[4]]; A, B = (story(d, gc) for d in d5); AT, BT = (real(d, gc) for d in d5)
    # ---- 1. text
    read = lambda d: {str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')}; a, b = map(read, d5); ch = sorted(k for k in a if a[k] != b[k])
    ok('classes5: X96Base529 is new, three others differ', set(b) - set(a) == {'X96Base529.smali'} and not set(a) - set(b) and ch == ['X96Dark483.smali', 'X96Light521.smali', 'acquire.smali'], ch)
    d = {k: [l for l in difflib.unified_diff([x.strip() for x in a[k].split('\n') if x.strip()], [x.strip() for x in b[k].split('\n') if x.strip()], n=0, lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---')] for k in ch}
    n_ = [l for k in ch for l in d[k] if l[0] == '-' and 'X96_528 rooms under lamps' not in l]; c_ = sorted(l.split('->')[1].split('(')[0] for k in ch for l in d[k] if N_ in l); ok('nothing taken out but the start line; put in: three calls', n_ == [] and c_ == ['base', 'shares', 'soft'], (n_, c_))
    # ---- 2. the rules alone
    q = B(lens='5', mode='3'); rnd = random.Random(529)
    def arr(x): a = Arr('D', len(x)); a.a = [D_(y) for y in x]; return a
    def J(info): return q.lst([arr(d) if d else None for d in info])
    def burst():
        z = rnd.choice((2, 3, 4)); jump = rnd.choice((1, 1.02, rnd.uniform(.8, 1.4), rnd.uniform(1.05, 1.4))); at = rnd.randrange(z * 2 + 1) if rnd.random() < .5 else 2 * z - 1; o = []; s0 = rnd.choice((0, 1e-4, 4e-4, 3e-3))
        for i in range(2 * z):
            k = z - 1 - i // 2; f = 2. ** k; l = rnd.uniform(5, 200) if i == 0 else l0; l0 = l; w = l * (jump if i >= at else 1) * rnd.uniform(.98, 1.02); c = 300 * (w / l) ** 2 * rnd.choice((1, 1, 1, rnd.uniform(.3, 1))); s = s0 * (w / l) ** 8 * rnd.uniform(.9, 1.1)
            o.append([rnd.choice((k, k, k, k, k, k, -1)), 1e10, w / f, c, f, rnd.choice((10, 200))] + [s / (4 ** j) for j in range(z)] if rnd.random() > .03 else None)
        return o, z
    g = []; n1 = n2 = 0
    for _ in range(6000):
        info, z = burst(); b_ = rnd.choice((rnd.randrange(-1, len(info)), len(info) - 1, len(info) - 2)); day = rnd.random() < .1; sb = Obj('Ljava/lang/StringBuilder;', d=''); c = q.call(N_ + '->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I', sb, J(info), b_, int(day)); w = rule(info, b_, day, 0); n1 += w != b_
        if c != w or ('X96_529' in sb.f['d']) != (w != b_): g.append((c, w, b_, info))
        up = [rnd.choice((0, 2e-4, 2e-3)) * rnd.random() for _ in range(z)]; top, n = rnd.randrange(z), rnd.randrange(3); u = arr(up); q.call(N_ + '->shares(Ljava/util/ArrayList;[DIIZ)V', J(info), u, n, top, int(day)); x = [b2d(v) for v in u.a]; w = rule2(info, up, n, top, day, 0); n2 += w != up
        if any(abs(i - j) > 1e-12 for i, j in zip(x, w)): g.append((x, w, up, n, top, info))
    ok('6000 made-up bursts: which frame, and the shares, as the rules in Python say; another frame in %d, other shares in %d' % (n1, n2), not g and n1 > 150 and n2 > 150 and not q.crash, g[:2])
    p_ = B(lens='5', mode='3', files=(OFF,)); g = [1 for _ in range(300) for i in [burst()[0]] if p_.call(N_ + '->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I', Obj('Ljava/lang/StringBuilder;', d=''), J(i), 3, 0) != 3]; ok('switched off: always the one that was chosen', not g)
    s_ = [q.call(N_ + '->soft(I)I', i) for i in range(8)]; ok('the light step: in the evening and indoors 8 is added, by day and when it is off nothing', s_ == [0, 1, 2, 3, 12, 13, 14, 15] and [p_.call(N_ + '->soft(I)I', i) for i in range(8)] == list(range(8)), s_)
    q.lines.clear(); q.call(N_ + '->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I', None, J([[0, 1, 80, 300, 1, 10, .0004], [0, 1, 100, 400, 1, 10, .003]]), 1, 0); ok('something unexpected in the list: 528, one line', len(q.lines) == 1 and 'X96_529 photo as in 528' in q.lines[0], q.lines)
    # ---- 3. whole photos under lamps. His burst of 1 Jan 06:37: what the log and GCam's report say about it (the share of full places of the 5th and 6th frame: middle quarter of the picture / 4)
    LOG = [(.82, 805), (.82, 893), (.82, 810), (.83, 792), (.83, 779), (1.00, 1053)]
    def his(i, f, p):
        q_, c = LOG[i % 6]; k = round(f); return q_, c, [(.00054 if i % 6 == 4 else .0027) if k == 1 and round(x) == 1 else .00053 if round(x) == 1 else .00001 if round(x) == 2 else 0 for x in p]
    late = lambda i, f, p: (1. if round(f) == 1 else .82, 900, [(.0027 if round(f) == 1 else .00053) if round(x) == 1 else .00001 if round(x) == 2 else 0 for x in p])
    blur = lambda i, f, p: his(i, f, p)[:1] + (300 if i % 6 == 4 else his(i, f, p)[1],) + his(i, f, p)[2:]
    calm = lambda i, f, p: (1., 900 + i, [.00053 if round(x) == 1 else .00001 if round(x) == 2 else 0 for x in p])
    VF = dict(vf=(30000000, 1209), plan=[(25600000, 629)] * 2, white=322.3, room=362.1)
    def gr1(K, tale, files=(), rb=.53, he=0, lens='5', far=1 / 3.4, mode='3'):
        p = K(lens=lens, mode=mode, files=files); p.rb, p.far, p.shares, p.blown, p.tale = rb, far, None, 1500, tale; p.did = []; k = dict(VF); k['plan'] = k['plan'][:1] + k['plan'][1:] * (19 if he else 1); p.click(k['vf']); r = p.press(he, k.pop('plan'), k.pop('vf'), k.pop('white'), k.pop('room')); return p, r, [round(max(p.tet) / x, 1) for x in p.tet]
    line = lambda p, w: [i for i in p.lines if w in i and 'exact 308' not in i]; num = lambda p: [i.split('reference: number ')[1].split(' of')[0] for i in line(p, 'reference: number')]
    p, x, e = gr1(A, his); q, y, f = gr1(B, his); s = line(q, 'X96_483 '); print('       ', *[i[:520] for i in s if 'reference' in i], sep='\n        ')
    ok('his burst: 528 took number %s, 529 number %s; both 1/%.1f of the light, 469 off, as many frames' % (num(p), num(q), f[1]), num(p) == ['6'] and num(q) == ['5'] and e == f and f[1] == 1 and p.hl == q.hl == 8 and x['frames'] == y['frames'] > 10 and not q.crash and not line(q, 'photo as in 528'), (e, f, p.hl, q.hl, q.crash, line(q, 'X96_529')))
    p, x, e = gr1(A, late); q, y, f = gr1(B, late); ok('the jump between the dark and the regular frames, 0.27 %% burnt in them: 528 1/%.1f, 529 1/%.1f of the light; %s' % (e[1], f[1], line(q, 'X96_529')), e[1] == 1 and abs(f[1] - 2) < .2 and q.hl == 0x28 and not q.crash and x['frames'] == y['frames'], (e, f, q.hl, q.crash))
    p, x, e = gr1(A, blur); q, y, f = gr1(B, blur); ok('the 5th frame blurred: number %s as in 528' % num(q), num(p) == num(q) == ['6'] and not q.crash, (num(p), num(q)))
    def same528(n, tale, **k): g = []; [g.append((lambda u, v: same(u[1], v[1]) and u[2] == v[2] and u[0].st == v[0].st and u[0].hl == v[0].hl and u[0].did == v[0].did and line(u[0], 'X96_483') == line(v[0], 'X96_483') and not v[0].crash)(gr1(A, tale, he=h, **k), gr1(B, tale, he=h, **k))) for h in (0, 1)]; ok('%s: frame for frame as in 528, the same log' % n, all(g), g)
    same528('the same light in all frames', calm); same528('his burst, switched off', his, files=(OFF,));
    for o, n in ((GL, n) for GL, n in ((lambda p: {1: .00025}.get(round(p), .00001 if p < 3 else 0), 'glitter'), (lambda p: .00026 / p ** .45, 'a lamp'), (lambda p: .003 if p < 1.2 else 0, 'a big bright thing'))): same528('same light, ' + n, (lambda o: lambda i, f, p: (1., 900 + i, [o(x) for x in p]))(o))
    # ---- 4. what the light step is asked at the press
    def asked(K, light, rb, far, files=(), mode='3', lens='5'): p = K(lens=lens, mode=mode, files=files); p.photo(); p.rb, p.far = rb, far; p.t += 6000; p.wants_.clear(); p.click((max(1, light // 400), 400)); return p.wants_, p.crash
    for n, a_ in (('under lamps', (26000000000, .53, .3)), ('by day', (20000000, 1.1, .1))):
        for m in '123': u, v, w = asked(A, *a_, mode=m), asked(B, *a_, mode=m), asked(B, *a_, mode=m, files=(OFF,)); ok('%s, mode %s: 528 asks for %s, 529 for %s, off %s' % (n, m, u[0], v[0], w[0]), u[0] and [i | 8 if i & 4 else i for i in u[0]] == v[0] and w == u and not v[1], (u, v, w))
    # ---- 5. whole photos of every mode as in 528
    def shot(K, lens, he, mode, light, when, rb, far): p = K(lens=lens, mode=mode); p.rb, p.far = rb, far; p.clock_ = ms(when); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); p.click(k.get('vf', (66666667, 905))); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash, p.hl, p.did
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(AT, l, he, m, t, w, rb, far), shot(BT, l, he, m, t, w, rb, far)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447)) for w, rb, far in (('2027-01-01 10:44', 1.2, .1), ('2027-01-01 19:00', .55, .3))]; ok('%s, 35, 85 and 14 mm, dark, HDR+E, bright; by day and under lamps: frame for frame as in 528' % name, all(g), g)
    print('all right' if not W.V.bad else '%d WRONG' % W.V.bad); sys.exit(W.V.bad)
