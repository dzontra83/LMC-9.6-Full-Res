"""Host check for X96_531: ../X96_530/verify530.py with its two differences, and two things that it did not see.
 - Who may use what: the phone model now throws Android's IllegalAccessError as the phone does (private methods of another class). With it the classes of 530 do at every photo what his log of 1 Jan 2027 08:27 says: an error, and 529.
 - His five bursts of 08:27:46 to 08:28:48 with the light, the contrast and the shares of his log.
python3 verify531.py SMALI5_529 SMALI5_530 SMALI5_531 SMALI2_526 SMALI4 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; SMALI2, SMALI4: classes2 and classes4 of 529; GCAM_SMALI: classes, classes3)"""
import difflib, random, re, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_529')]
import verify529 as Y
from verify529 import *
from verify529 import N_ as B529_
ok = W.V.ok; OFF = 'x96_bright530_off.txt'; N_ = 'LX96Bright530;'; lg = lambda d: d[2] * d[4]


def rule(info, b, day, room, free, off):
    if b < 0 or day or not room > 0 or not free or not info[b] or info[b][0] != 0 or not info[b][6] > 1e-4 or off: return b, 0
    B_ = info[b]; best, top = -1, 0
    for i, d in enumerate(info):
        if not d or d[0] != 1 or d[7] > 1e-4 or 3 * d[7] > B_[6] or not 1.3 <= d[4] / B_[4] <= 2.7: continue
        c = d[3] * (lg(B_) / lg(d)) ** 2
        if B_[3] > 3 * B_[5] and c < .6 * B_[3]: continue
        if best < 0 or c > top: best, top = i, c
    return (best, B_[1] / info[best][1]) if best >= 0 else (b, 0)
def rule2(p, lamp, off):                                                                          # what 496 is told; None: nothing to do
    if lamp <= 0 or off: return p
    if p >= 215:
        if lamp >= 100: return -1
        q = 239
    else:
        g = (215 - p) / (p - 152) if p > 152 else 9
        if g >= .35: return p
        q = max(p, min(239, math.floor((245 + 152 * g) / (1 + g) + .5)))
    return p + (q - p) * lamp // 100
lift = lambda p, v: v + min(.35, (245 - p) / (p - 152)) * (v - 152) if p > 152 and v >= 176 else v       # what 496 makes of a level up to p


def strict(K, folder):
    """a method that is private in these classes may only be called by its own class"""
    P, used = set(), {}
    for p in Path(folder).rglob('*.smali'):
        s = p.read_text(); c = re.search(r'^\.class[^\n]* (L[^;]+;)', s, re.M)[1]; P |= {c + '->' + m[1] for m in re.finditer(r'^\.method private [^\n(]*?([\w$<>-]+\([^\n]*)', s, re.M)}
        for a in re.finditer(r'invoke[^\n]*(L[\w/$]+;)->([\w$<>]+\([^\s]*)', s):
            if a[1] != c: used.setdefault(a[1] + '->' + a[2], set()).add(c)
    wrong = {m: c for m, c in used.items() if m in P}
    class Q(K):
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls + '->' + sig in wrong: raise JThrow('Ljava/lang/IllegalAccessError;', "Method '%s' is inaccessible to class %s" % (cls + '->' + sig, ', '.join(wrong[cls + '->' + sig])))      # (its own class does not call it where that matters here)
            return super().invoke(kind, cls, sig, name, params, ret, v)
    Q.wrong = wrong; return Q


if __name__ == '__main__':
    sick = sys.argv.pop(2); d5 = sys.argv[1:3]; gc = [sys.argv[3]] + sys.argv[5:] + [sys.argv[4]]; A, B, SICK = (strict(story(d, gc), d) for d in d5 + [sick]); AT, BT = (real(d, gc) for d in d5)
    # ---- 1. text
    read = lambda d: {str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')}; a, b = map(read, d5); ch = sorted(k for k in a if a[k] != b[k])
    ok('classes5: X96Bright530 is new, four others differ from 529', set(b) - set(a) == {'X96Bright530.smali'} and not set(a) - set(b) and ch == ['X96Base529.smali', 'X96Dark483.smali', 'X96Soft496.smali', 'acquire.smali'], ch)
    d = {k: [l for l in difflib.unified_diff([x.strip() for x in a[k].split('\n') if x.strip()], [x.strip() for x in b[k].split('\n') if x.strip()], n=0, lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---')] for k in ch}
    n_ = [l for k in ch for l in d[k] if l[0] == '-' and 'X96_529 the light changed during a burst' not in l and l != '-.method private static light([D)D']; c_ = sorted(l.split('->')[1].split('(')[0] for k in ch for l in d[k] if N_ in l); ok('nothing taken out but the start line; put in: three calls', n_ == [] and c_ == ['base', 'keep', 'stretch'], (n_, c_))
    # ---- 2. the rules alone
    q = B(lens='5', mode='3'); p_ = B(lens='5', mode='3', files=(OFF,)); rnd = random.Random(530); SB = lambda: Obj('Ljava/lang/StringBuilder;', d='')
    def arr(x): a = Arr('D', len(x)); a.a = [D_(y) for y in x]; return a
    def J(info): return q.lst([arr(d) if d else None for d in info])
    BASE = N_ + '->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZF)I'; fb = lambda x: struct.unpack('<i', struct.pack('<f', x))[0]; UP = lambda p: (lambda v: i2f(v) if isinstance(v, int) else v)(p.static.get(N_ + '->up:F', 0))
    g = []; n1 = 0
    for _ in range(6000):
        z = rnd.choice((2, 3, 4)); step = rnd.choice((2, 2, 2, 1.8, 2.9)); info = []; l0 = rnd.uniform(20, 200); s0 = rnd.choice((5e-5, 2.5e-4, 9e-4)); s1 = rnd.choice((0, 1e-5, 2e-5, 1e-4)) if rnd.random() < .5 else 0
        for i in range(2 * z): k = z - 1 - i // 2; f = step ** k; w = rnd.uniform(.9, 1.1); info.append([rnd.choice((k,) * 9 + (-1,)), 2e10 / f, l0 * w / f, 300 * w * w * rnd.uniform(.95, 1.05) * rnd.choice((1, 1, 1, rnd.uniform(.3, 1))), f, rnd.choice((10, 200)), s0 * rnd.uniform(.8, 1.2)] + [s1] * (z - 1) if rnd.random() > .03 else None)
        b_ = rnd.choice((len(info) - 1, len(info) - 2, rnd.randrange(-1, len(info)))); day = rnd.random() < .05; room = rnd.choice((0., 346.9, 346.9, 346.9)); free = rnd.random() < .9; q.static[C_ + '->free:Z'] = int(free); sb = SB(); c = q.call(BASE, sb, J(info), b_, int(day), fb(room)); w = rule(info, b_, day, room, free, 0); n1 += w[1] > 0
        if c != w[0] or abs(UP(q) - w[1]) > 1e-5 * w[1] or ('X96_530' in sb.f['d']) != (w[1] > 0): g.append((c, UP(q), w, b_, info))
    ok('6000 made-up bursts: which frame and how many times the light, as the rule in Python says; a darker frame in %d' % n1, not g and n1 > 1000 and not q.crash, g[:2])
    p_.static[C_ + '->free:Z'] = 1; ok('switched off: always the one that was chosen', p_.call(BASE, SB(), J([[1, 1e10, 50, 300, 2, 10, 3e-4, 0], [0, 2e10, 100, 300, 1, 10, 3e-4, 0]]), 1, 0, fb(300.)) == 1 and UP(p_) == 0)
    q.static[C_ + '->free:Z'] = 1; q.lines.clear(); r = q.call(BASE, None, J([[1, 1e10, 50, 300, 2, 10, 3e-4, 0], [0, 2e10, 100, 300, 1, 10, 3e-4, 0]]), 1, 0, fb(300.)); ok('something unexpected: 529, one line, nothing told to the plan', r == 1 and UP(q) == 0 and len(q.lines) == 1 and 'X96_530 photo as in 529' in q.lines[0], (r, UP(q), q.lines))
    g = []
    for lamp in (0, 1, 40, 78, 99, 100):
        for p in range(152, 240):
            for o, k in ((q, 0), (p_, 1)):
                o.static[C_ + '->lamp:I'] = lamp; o.lines.clear(); r = o.call(N_ + '->stretch(I)I', p); w = rule2(p, lamp, k)
                if r != w or o.crash or [('not lifted' in i, '%d of 255' % p in i) for i in o.lines if 'X96_530' in i] != ([(w < 0, True)] if lamp and not k and (p >= 215 or w != p or 152 < p and (215 - p) / (p - 152) < .35) else []): g.append((lamp, p, k, r, w, o.lines))
    ok('the highlights, every level with six strengths of lamp light, on and off: as the rule in Python says', not g, g[:3]); q.static[C_ + '->lamp:I'] = 100
    top = [(p, lift(p, p), lift(rule2(p, 100, 0), p) if rule2(p, 100, 0) > 0 else p) for p in range(176, 240)]; ok('   level of the brightest 0.1 %%, 529 and 530: %s' % ' '.join('%d:%.0f/%.0f' % t for t in top[::6]), all(y <= 219.5 or y == p for p, x, y in top) and all(y <= x + 1e-6 for p, x, y in top) and all(b[2] >= a[2] - 4.5 for a, b in zip(top, top[1:])), top)
    # ---- 3. whole photos under lamps
    NEW = [(1.02, 758), (1.01, 768), (1.02, 802), (1.01, 760), (1.00, 681), (.98, 683)]; OLD = [(.82, 805), (.82, 893), (.82, 810), (.83, 792), (.83, 779), (1.00, 1053)]
    def today(i, f, p): q_, c = NEW[i % 6]; return q_, c, [.00025 if round(x) == 1 else .00001 for x in p]
    def morning(i, f, p): q_, c = OLD[i % 6]; k = round(f); return q_, c, [(.00054 if i % 6 == 4 else .0027) if k == 1 and round(x) == 1 else .00053 if round(x) == 1 else .00001 if round(x) == 2 else 0 for x in p]
    def still(o): return lambda i, f, p: (1., 900 + i, [o(x) for x in p])
    def soft_(i, f, p): return (1., 300 if round(f) == 2 else 900 + i, [.00025 if round(x) == 1 else .00001 for x in p])
    VF = dict(vf=(30000000, 1221), plan=[(25077304, 621)] * 2, white=311.8, room=427.1)
    def gr1(K, tale, files=(), rb=.54, he=0, lens='5', far=1 / 3.4, mode='3', own=False, set_=None, room=427.1, t=None):
        p = t or K(lens=lens, mode=mode, files=files); p.rb, p.far, p.shares, p.blown, p.tale = rb, far, None, 1519, tale; set_ and set_(p); p.did = []; p.seen_ = 0; k = dict(VF, room=room); k['plan'] = ([(12500000, 155)] if own else k['plan'][:1]) + k['plan'][1:] * (19 if he else 1); p.click(k['vf']); r = p.press(he, k.pop('plan'), k.pop('vf'), k.pop('white'), k.pop('room')); return p, r, [round(max(p.tet) / x, 1) for x in p.tet]
    line = lambda p, w: [i for i in p.lines if w in i and 'exact 308' not in i]; num = lambda p: [i.split('reference: number ')[1].split(' of')[0] for i in line(p, 'reference: number')]
    told = lambda p: (round(i2f(p.st[0]), 2), round(i2f(p.st[1]), 2), round(i2f(p.st[2]), 2), round(i2f(p.st[28]), 4), round(i2f(p.st[29]), 2))
    for own in (False, True):
        for he in (0, 1):
            for n, tale, u, v in (("today's burst", today, None, '3'), ("the burst of 06:37, 529 takes the 5th", morning, '5', '3')):
                p, x, e = gr1(A, tale, own=own, he=he); q, y, f = gr1(B, tale, own=own, he=he); t = told(q); tet = sorted(set(q.tet))[-1]
                ok('%s%s%s: 529 took number %s, 1/%.1f; 530 number %s, 1/%.1f of the light; 469 off; told %s' % (n, ', GCam plans a dark frame too' if own else '', ', HDR+E' if he else '', num(p), e[1], num(q), f[1], t), e[1] == 1 and f[1] == 2 and (u is None or not own or num(p) == [u]) and num(q) != num(p) and (not own or num(q) in (['3'], ['4'])) and p.hl == q.hl == 8 and x['frames'] == y['frames'] > 10 and sorted(e) == sorted(f) and not q.crash and abs(t[3] + 2) < .01 and t[2] == 0 and 0 < t[0] < t[1], (e, f, p.hl, q.hl, t, q.crash, line(q, 'X96_530')))
    print('      ', line(q, 'X96_483 ')[-1][:620])
    def keep(up, floor): q.static[N_ + '->up:F'] = fb(up); q.static['LX96Tap500;->floor:F'] = fb(floor); q.st = [0] * 32; q.call(N_ + '->keep()V'); return told(q)[2:4], UP(q)
    q = B(lens='5', mode='3'); z = keep(2., 312.), keep(2., 0.), keep(0., 312.); ok('faces in the picture: their limit for the room is handed over; nothing is when no frame was taken, and nothing stays', z == (((312., -2.), 0), ((0., -2.), 0), ((0., 0.), 0)), z)
    def same529(n, tale, **k): g = []; [g.append((lambda u, v: same(u[1], v[1]) and u[2] == v[2] and u[0].st == v[0].st and u[0].hl == v[0].hl and u[0].did == v[0].did and line(u[0], 'X96_483') == line(v[0], 'X96_483') and not v[0].crash and not line(v[0], 'X96_530'))(gr1(A, tale, own=o, he=h, **k), gr1(B, tale, own=o, he=h, **k))) for o in (False, True) for h in (0, 1)]; ok('%s: frame for frame as in 529, the same log' % n, all(g), g)
    same529("today's burst, switched off", today, files=(OFF,)); same529('switched off with 528', today, files=('x96_calm528_off.txt',)); same529('the street at night, 15 m', today, far=1 / 15); same529('hardly anything over white (0.005 %)', still(lambda p: 5e-5 if round(p) == 1 else 0)); same529('a lamp', still(lambda p: .00026 / p ** .45)); same529('a big bright thing, 0.3 %', still(lambda p: .003 if p < 1.2 else 0)); same529('the 1/2 frames blurred', soft_)
    q = None; z = []
    for tale, rb in ((today, .54), (still(lambda p: .00026 / p ** .45), .54), (today, .54), (still(lambda p: 0), .54), (today, 1.05), (today, .54)):
        q, y, f = gr1(B, tale, rb=rb, t=q); z.append((f[1], told(q)[3])); q.t += 9000
    ok('six photos, one after the other: bright hair, a lamp, bright hair, nothing, by day, bright hair: references 1/%s, handed over %s' % ([i[0] for i in z], [i[1] for i in z]), [i[1] < 0 for i in z] == [True, False, True, False, False, True] and not q.crash, z)
    # ---- 3b. his log of 08:27 to 08:28: what 530 did there, and what 531 does with the same bursts. GCam plans a dark frame too; light and contrast of the frames; over white of 1/1 and 1/2; the frame 530 took
    HIS = (('08:27:46', True, ((.98, 842), (.99, 874), (1., 889), (1., 850), (1., 845), (1., 859)), (.031, .001), '6'), ('08:27:54', False, ((.98, 832), (.98, 854), (.98, 878), (.98, 928), (1., 815), (1., 808), (1., 732), (1., 761)), (.022, .001), '8'),
           ('08:28:04', True, ((.98, 826), (.98, 840), (1., 709), (1., 740), (1., 686), (1., 673)), (.024, .002), '5'), ('08:28:13', True, ((.98, 828), (.99, 767), (.99, 743), (.99, 786), (1., 764), (1., 748)), (.050, .001), '5'), ('08:28:48', False, ((.98, 721), (.99, 748), (.99, 842), (.98, 834), (1., 765), (1., 771), (1., 678), (1., 734)), (.031, .002), '8'))
    for when, own, L_, (w1, w2), took in HIS:
        tale = lambda i, f, p, L_=L_, w1=w1, w2=w2: (*L_[i % len(L_)], [w1 / 100 if round(x) == 1 else w2 / 100 if round(x) == 2 else .00001 for x in p]); (s_, x, e), (q, y, f) = (gr1(K, tale, own=own) for K in (SICK, B))
        ok('%s: 530 number %s, 1/%.1f, %s; 531 number %s, 1/%.1f of the light, as bright as on number %s' % (when, num(s_), e[1], 'an error' if line(s_, 'photo as in 529') else 'no error', num(q), f[1], took), num(s_) == [took] and e[1] == 1 and len(line(s_, 'X96_530 photo as in 529: java.lang.IllegalAccessError')) == 1 and f[1] == 2 and abs(told(q)[3] + 2) < .01 and not line(q, 'photo as in') and 'as bright as on number %s ' % took in line(q, 'X96_483 ')[-1] and not q.crash, (num(s_), e, line(s_, 'X96_530'), num(q), f, told(q), line(q, 'X96_530')))
    ok('private methods called from outside: in 530 %s, in 531 none' % sorted(SICK.wrong), len(SICK.wrong) == 1 and not A.wrong and not B.wrong, B.wrong)
    # ---- 4. the highlight step as it stands
    class S_(B):
        level, held_ = 215, 0
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LTemporalBinning$N;' and name == 'y': s.got.append(('old', v[-1])); return 0
            if cls == 'LTemporalBinning$N;' and name == 'h': return s.level * 1000
            if cls == 'LX96Soft496;' and name == 'top': s.got.append(('top', v[-1])); return 230
            if cls == 'LX96Soft496;' and name == 'on': return 1
            if cls == 'LX96Light521;' and name == 'held': return s.held_
            if name == 'tell' and cls in ('LX96Light521;', 'LX96Learn524;', 'LX96Res525;', 'LX96Near526;', 'LX96Calm528;'): return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
    def finish(level, lamp, held=0, files=()): p = S_(lens='5', mode='3', files=files); p.got = []; p.level, p.held_ = level, held; p.static[C_ + '->lamp:I'] = lamp; p.lines.clear(); r = p.call('LX96Soft496;->y(JIIIIIII)I', 0x1000, 8160, 6144, 3, 24480, 1, 0, 0); return [g for g in p.got if g[0] == 'top'], r, p.crash, line(p, 'X96_530') + line(p, 'X96_496')
    for n, k, w in (("his photo of 07:54, 215", (215, 100), []), ('529 for it', (215, 100, 0, (OFF,)), [('top', 215)]), ('205', (205, 100), [('top', rule2(205, 100, 0))]), ('198, dim', (198, 100), [('top', 198)]), ('by day', (215, 0), [('top', 215)]), ('240, nothing to do before either', (240, 100), []), ('held by the light step', (215, 100, 1), [])):
        g = finish(*k); ok('the highlight step, %s: %s' % (n, g[0] or 'left out'), g[0] == w and not g[2], g)
    # ---- 5. whole photos of every mode as in 529
    def shot(K, lens, he, mode, light, when, rb, far): p = K(lens=lens, mode=mode); p.rb, p.far = rb, far; p.clock_ = ms(when); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); p.click(k.get('vf', (66666667, 905))); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash, p.hl, p.did
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(AT, l, he, m, t, w, rb, far), shot(BT, l, he, m, t, w, rb, far)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447)) for w, rb, far in (('2027-01-01 10:44', 1.2, .1), ('2027-01-01 19:00', .55, .3))]; ok('%s, 35, 85 and 14 mm, dark, HDR+E, bright; by day and under lamps: frame for frame as in 529' % name, all(g), g)
    print('all right' if not W.V.bad else '%d WRONG' % W.V.bad); sys.exit(W.V.bad)
