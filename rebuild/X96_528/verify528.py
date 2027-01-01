"""Host check for X96_528 on the phone model of ../X96_516/verify516.py and ../X96_527/verify527.py: the compiled classes of the finished APK.
X96Calm528 alone: how much of the calm look by colour of the light and distance, his photos of 29 to 31 Dec; when it is not asked. Whole GR1 photos under lamps: a lamp, glitter, nothing; which frame is the reference, 469's switch, what the
native part is told, the log. SR, GR3 and GR1 by day, outdoors and with a lamp: frame for frame as in 527. What the detail step gets. (What the native code does with it: test/native528.py, test/fine528.py.)
python3 verify528.py SMALI5_527 SMALI5_528 SMALI2_526 SMALI4 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; SMALI2, SMALI4: classes2 and classes4 of 527; GCAM_SMALI: classes, classes3)"""
import math, random, struct, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_527')]
import verify527 as E
from verify527 import *
ok = W.V.ok; OFF = 'x96_calm528_off.txt'; C_ = 'LX96Calm528;'; f2i = lambda x: struct.unpack('<i', struct.pack('<f', x))[0]; i2f = lambda x: struct.unpack('<f', struct.pack('<i', x))[0]; D_ = lambda x: d2b(float(x))
much = lambda rb, m: 0 if rb <= 0 or not m else math.floor(100 * part((.92 - rb) / .12) * part((1 / m - 1 / 11) / (1 / 7 - 1 / 11)) + .5)                   # the rule once more, m: metres


def real(d, gc, clock=True):
    class K(clocked(M.phone(d, gc)) if clock else M.phone(d, gc)):
        """the press comes as GCam does it (acquire.apply("acquire")); far: 1 / distance; shares: of the picture over the white of a frame with 1/p of the light; hl: 469's byte in GCam's code. clock False: the model's own time, GCam's plan is only taken
        for a photo when it is as old as that says"""
        far, af, shares, hl, fifty_, crooked = 1 / 3.5, 4, None, 8, 1, None
        def __init__(s, *a, **k): super().__init__(*a, **k); s.st = getattr(s, 'st', None) or [0] * 32; s.did = []
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Glow497;' and name in ('press', 'lit', 'look'): return s.call(cls + '->' + sig, *v)
            if cls == 'Ljava/lang/Math;' and name == 'round' and params == ['D']: return math.floor(b2d(v[0]) + .5)
            if cls == 'Lacquire;' and name == 'on': return s.fifty_
            if cls == 'Ljava/util/TimeZone;' and not clock: raise JThrow('Ljava/lang/IllegalStateException;', 'no zone')
            if cls == 'Lacquire;' and name == 'pres469': return s.call(cls + '->' + sig, *v)
            if cls == 'Lacquire;' and name == 'mem469':
                if v[-1]: s.hl = v[-1].a[0] & 255; s.did.append(s.hl); return ''
                return s.call([k for k in s.m if k.startswith('Lacquire;->code469(')][0], int(s.hl == 0x28))
            if cls == 'LX96Dark483;' and name == 'measure' and s.shares is not None: a = super().invoke(kind, cls, sig, name, params, ret, v); p = [b2d(x) if isinstance(x, int) else x for x in v[0].f['part'].a]; a.a = a.a[:6] + [D_(s.shares(x)) for x in p]; return a
            if cls == 'Ljava/lang/String;' and name == 'format' and len(v) == 2: return v[0] % tuple(getattr(q, 'v', q) if not (getattr(q, 'cls', '') == 'Ljava/lang/Float;' and isinstance(q.v, int)) else i2f(q.v) for q in v[1].a)          # without a language
            if s.crooked and cls == 'LX96Sky505;' and name == 'ratio': raise JThrow('Ljava/lang/IllegalStateException;', s.crooked)
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def frame(s, vf): o = super().frame(vf); o.f['keys'].update({'LENS_FOCUS_DISTANCE': None if s.far is None else Box('Float', s.far), 'CONTROL_AF_STATE': Box('Integer', s.af)}); return o
        def click(s, vf): s.static['Lmod/what_now;->GetMode:I'] = s.mode_; s.view(vf); s.call(AP, Obj('Lacquire;'), 'acquire', None)
        calm = lambda s: (s.static.get(C_ + '->lamp:I', 0), i2f(s.st[25]))
    return K


if __name__ == '__main__':
    d5 = sys.argv[1:3]; gc = [sys.argv[3]] + sys.argv[5:] + [sys.argv[4]]; A, B = (real(d, gc) for d in d5); A3, B3 = (real(d, gc, False) for d in d5)
    # ---- 1. text
    read = lambda d: {str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')}; a, b = map(read, d5); ch = sorted(k for k in a if a[k] != b[k])
    ok('classes5: X96Calm528 is new, five others differ', set(b) - set(a) == {'X96Calm528.smali'} and not set(a) - set(b) and ch == ['X96Corner502.smali', 'X96Dark483.smali', 'X96Fine507.smali', 'X96Soft496.smali', 'acquire.smali'], ch)
    import difflib
    d = {k: [l for l in difflib.unified_diff([x.strip() for x in a[k].split('\n') if x.strip()], [x.strip() for x in b[k].split('\n') if x.strip()], n=0, lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---')] for k in ch}; bare = lambda l: l[1:].startswith((':', 'goto', 'if-', 'move-result'))
    ok('nothing taken out of them but the start line and "private" at X96Corner502.lens', [l for k in ch for l in d[k] if l[0] == '-' and not bare(l) and 'X96_527 rooms by day' not in l] == ['-.method private static lens()Ljava/lang/String;'], [l for k in ch for l in d[k] if l[0] == '-'])
    ok('what is put in: one call each at the press, at the end of a photo, for the detail step (two), in choose and few; one look at "free" in pres469', sorted(l[1:].split('->')[1].split('(')[0].split(':')[0] for k in ch for l in d[k] if l[0] == '+' and C_ in l) == ['back', 'few', 'free', 'glitter', 'lens', 'press', 'tell'], [l for k in ch for l in d[k] if C_ in l])
    # ---- 2. how much
    q = B(lens='5', mode='3'); m_ = lambda rb, x: q.call(C_ + '->much(DD)I', D_(rb), D_(x)); rnd = random.Random(528); g = [(rb, x) for rb, x in ((rnd.uniform(-.2, 1.6), rnd.choice((-1, 0, .0007, rnd.uniform(.03, 2.)))) for _ in range(3000)) if m_(rb, x) != much(rb, 1 / x if x > 0 else 0)]; ok('3000 colours and distances: as the rule in Python says', not g, g[:3])
    LAMP = ((23.0, '31 Dec 23:01 gnome', '5', 2.6e10, .53, 3.5, 100), (0, '29 Dec 19:48 gnome', '5', 1.98e10, .59, 3.3, 100), (0, '30 Dec 22:09 wall lamp', '5', 1.38e10, .56, 4.2, 100), (0, '30 Dec 17:13 shop', '5', 2.58e9, .67, 4.9, 100), (0, '30 Dec 22:08 living room', '3', 3.08e9, .55, 5.9, 100), (0, '30 Dec 17:52 living room', '3', 3.66e9, .54, 7.6, 78),
            (0, '30 Dec 17:04 street', '5', 7.31e10, .88, 11., 0), (0, '30 Dec 17:13 street', '5', 9.54e10, .79, 14.3, 0), (0, '30 Dec 17:16 street', '3', 5.32e10, .61, 19.1, 0), (0, '31 Dec 10:44 living room by day', '3', 9.41e9, 1.31, 12.1, 0), (0, '31 Dec 10:39 snowman by day', '5', 2.33e10, 1.04, .9, 0), (0, '29 Dec 16:28 sunset', '3', 2.15e9, 1.21, 1400., 0))
    def pressed(K, lens, light, rb, m, mode='3', files=(), set_=None, clicks=1):
        p = K(lens=lens, mode=mode, files=files); p.photo(); p.rb, p.far = rb, 1 / m if m else None; set_ and set_(p); p.st = [0] * 32; p.t += 6000; l = int(light)
        for _ in range(clicks): p.lines.clear(); p.click((max(1, l // 400), 400))
        return p
    for _, n, l, x, rb, m, w in LAMP: p = pressed(B, l, x, rb, m); s = [i for i in p.lines if 'X96_528' in i and 'X96_527 rooms' not in i]; ok('%s: %d %%' % (n, w), abs(p.calm()[0] - w) <= 1 and abs(p.calm()[1] - p.calm()[0] / 100) < 1e-6 and (len(s) == 1 and OFF in s[0] if w else not s) and not p.crash, (p.calm(), s))
    print('      ', s and s[0] or [i for i in pressed(B, '5', 2.6e10, .53, 3.5).lines if 'X96_528 a room' in i][0])
    G = ('5', 2.6e10, .53, 3.5)
    for n, k in (('switched off', dict(files=(OFF,))), ('shutter by hand', dict(set_=lambda p: p.p.update({'X96MANUALNS': 'x'}))), ('portrait mode', dict(set_=lambda p: setattr(p, 'mode_', 5))), ('12 MP', dict(set_=lambda p: setattr(p, 'fifty_', 0))), ('distance not known', dict(set_=lambda p: setattr(p, 'far', None) or p.static.__setitem__('LX96Sky505;->focus:[D', None))), ('an error on the way', dict(set_=lambda p: setattr(p, 'crooked', 'no colour')))):
        p = pressed(B, *G, **k); ok('%s: nothing of it' % n, p.calm() == (0, 0) and not p.crash and not [i for i in p.lines if 'X96_528 a room' in i], (p.calm(), [i for i in p.lines if 'X96_528' in i]))
    ok("   and GCam's library is not touched for that by day", not any(pressed(B, '5', 2.33e10, 1.04, .9, mode=m).static.get('LX96Dark483;->hook:I') for m in '12'))
    p = pressed(B, *G); p.rb, p.far = 1.3, 1 / 3; p.t += 4000; p.click((20000000, 1000)); ok('lamps, then a photo by day: taken back', p.calm() == (0, 0)); p.click((20000000, 1000)); ok('   and not written again', p.calm() == (0, 0))
    p = pressed(B, *G, set_=lambda p: setattr(p, 'there', -1)); ok("another GCam library: the detail step alone", p.calm() == (100, 0) and not p.crash, p.calm())
    # ---- 3. GR1 under lamps, whole photos: GCam's plan of 31 Dec 23:01 (1/31 s, ISO 508; white 320.5 ms, room 559.9; the viewfinder 543)
    PLAN_ = dict(vf=(30000000, 905), plan=[(31545804, 508)] * 2, white=320.5, room=689.3); OWN = dict(PLAN_, plan=[(15772902, 170), (31545804, 508)])
    def gr1(K, over, files=(), lens='5', he=0, rb=.53, far=1 / 3.5, own=False, set_=None, blown=1416, mode='3'):
        p = K(lens=lens, mode=mode, files=files); p.rb, p.far, p.shares, p.blown = rb, far, over, blown; set_ and set_(p); k = dict(OWN if own else PLAN_); k['plan'] = k['plan'][:1] + k['plan'][1:] * (19 if he else 1); p.did = []; p.click(k['vf']); r = p.press(he, k.pop('plan'), k.pop('vf'), k.pop('white'), k.pop('room')); t = p.tet; full = max(t); return p, r, [round(full / x, 1) for x in t]
    GLITTER = lambda p: {1: .00025}.get(round(p), .00001 if p < 3 else 0); LAMP_ = lambda p: .00026 / p ** .45; WALL = lambda p: .0014 if p < 1.2 else .00015; NONE = lambda p: .00001 if p < 1.2 else 0; BIG = lambda p: .003 if p < 1.2 else 0
    line = lambda p, w: [i for i in p.lines if w in i and 'exact 308' not in i]
    for own in False, True:
        for he in 0, 1:
            t = ("%s%s" % ('GCam plans a dark frame itself' if own else 'GCam plans none', ', HDR+E' if he else ''))
            for n, o, ref, free in (('glitter and bright hair, 0.025 %', GLITTER, 1, 1), ('a lamp, 0.026 %', LAMP_, 2, 0), ('light of a lamp on the wall, 0.14 %', WALL, 2, 0), ('nothing over white', NONE, 1, 1), ('a big bright thing, 0.3 %, less than twice over', BIG, 2, 0)):
                (p, x, e), (q, y, f) = gr1(A3, o, own=own, he=he), gr1(B3, o, own=own, he=he); at = 1; good = y['frames'] == x['frames'] > 10 and abs(f[at] - ref) < .15 and q.static[C_ + '->free:Z'] == free and not q.crash and sorted(e) == sorted(f)
                good &= (p.st[:3] == q.st[:3] and p.st[28:30] == q.st[28:30] and e == f and p.hl == q.hl and p.did == q.did) if not free else i2f(q.st[28]) == 0 and q.hl == 8; good &= abs(e[at] - (2 if o is GLITTER else ref)) < .15 and p.hl == (0x28 if own or e[at] > 1.2 else 8)
                ok('%s; %s: reference 1/%.1f of the light (527: 1/%.1f), 469 %s (527: %s)' % (t, n, f[at], e[at], 'on' if q.hl == 0x28 else 'off', 'on' if p.hl == 0x28 else 'off'), good, (e[:8], f[:8], p.hl, q.hl, q.crash))
    q, y, f = gr1(B3, GLITTER, own=True); s = line(q, 'X96_483 5 frames') + line(q, 'X96_483 6 frames'); ok('   the log', len(s) == 1 and '; X96_528 no lamp in it, glitter at most; reference: number' in s[0] and '1/1.0 of the light' in s[0], line(q, 'X96_483')); print('      ', s[0][:330] if s else '')
    def as527(n, over, **k): g = []; [g.append((lambda u, v: same(u[1], v[1]) and u[2] == v[2] and u[0].st[:5] == v[0].st[:5] and u[0].st[28:] == v[0].st[28:] and v[0].st[25] == 0 and u[0].hl == v[0].hl and u[0].did == v[0].did and line(u[0], 'X96_483') == line(v[0], 'X96_483'))(gr1(A3, over, own=o, he=h, **k), gr1(B3, over, own=o, he=h, **k))) for o in (False, True) for h in (0, 1)]; ok('%s: frame for frame as in 527, also the log' % n, all(g), g)
    as527('glitter by day', GLITTER, rb=1.05); as527('glitter in the street at night', GLITTER, far=1 / 15); as527('switched off', GLITTER, files=(OFF,)); as527('glitter, light half way to day (red / blue 0.87)', GLITTER, rb=.93)
    q, y, f = gr1(B3, GLITTER, own=True, set_=lambda p: p.p.update({'X96PH469': 'x'})); ok("469 not to be had in this library: nothing asked", q.hl == 8 and not q.crash)
    p, x, e = gr1(A3, GLITTER, own=True, blown=300); q, y, f = gr1(B3, GLITTER, own=True, blown=300); ok('hardly anything blown in the viewfinder (496): no dark frames of ours, 469 off now', same(x, y) and e == f and q.hl == 8 and p.hl == 0x28 and q.static[C_ + '->free:Z'] == 1, (p.hl, q.hl, e, f)); p, x, e = gr1(A3, GLITTER, own=True, blown=300, rb=1.05); q, y, f = gr1(B3, GLITTER, own=True, blown=300, rb=1.05); ok('   by day on as before', same(x, y) and e == f and q.hl == p.hl == 0x28, (p.hl, q.hl))
    #    one after the other: nothing of a photo stays for the next
    q, y, f = gr1(B3, GLITTER, own=True); z = [f[1]]; w = [q.hl]
    for o, rb in ((LAMP_, .53), (GLITTER, .53), (GLITTER, 1.05), (NONE, .53), (LAMP_, 1.05), (GLITTER, .53)): q.shares, q.rb = o, rb; q.t += 9000; k = dict(OWN); q.click(k['vf']); y = q.press(0, k.pop('plan'), k.pop('vf'), k.pop('white'), k.pop('room')); z.append(round(max(q.tet) / q.tet[1], 1)); w.append(q.hl)
    ok('seven photos: glitter, lamp, glitter, glitter by day, nothing, lamp by day, glitter: references 1/%s, 469 %s' % (z, ['on' if i == 0x28 else 'off' for i in w]), [round(i) for i in z] == [1, 2, 1, 2, 1, 2, 1] and w == [8, 0x28, 8, 0x28, 8, 0x28, 8] and not q.crash, (z, w, q.crash))
    # ---- 4. the detail step
    def step(lens, lamp): q.static[C_ + '->lamp:I'] = lamp; q.lines.clear(); r = q.call(C_ + '->lens(I)I', lens); return r, q.call(C_ + '->back(I)I', r), list(q.lines)
    ok('the 85 mm gets how much less, the others nothing; and its number back', [step(l, w)[:2] for l, w in ((1, 100), (1, 40), (1, 0), (0, 100), (-1, 100))] == [(1 | 100 << 8, 1), (1 | 40 << 8, 1), (1, 1), (0, 0), (-1, -1)], [step(l, w)[:2] for l, w in ((1, 100), (1, 40), (1, 0), (0, 100), (-1, 100))]); ok('   said: ' + step(1, 100)[2][0], step(1, 0)[2] == step(0, 100)[2] == [] and '100 %' in step(1, 100)[2][0])
    class F(B):
        """X96Fine507.go as it stands, its native part played"""
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Fine507;' and name in ('start', 'step', 'said', 'lib', 'both'): s.got.append((name,) + tuple(x if isinstance(x, int) else type(x).__name__ for x in v)); return {'start': 0, 'step': 930 * (100 - (s.lens_ >> 8)) // 100 if v[:1] == [1] or v[:1] == (1,) else 0, 'said': 39, 'lib': 1, 'both': 5}[name]
            if cls == 'LX96Light521;' and name == 'sun': return 0
            if cls == 'Ljava/nio/ByteBuffer;' and name == 'allocateDirect': return Obj('Ljava/nio/ByteBuffer;', n=v[0])
            if cls == 'Ljava/nio/ByteBuffer;' and name == 'capacity': return 39
            return super().invoke(kind, cls, sig, name, params, ret, v)
    for lamp in 0, 100:
        for w, lens in ((8160, 1), (8192, 0)):
            p = F(lens='5', mode='3'); p.got, p.lens_ = [], (lamp << 8 if lens else 0); p.p.update({'X96ID': '5', 'X96CAM': '5'}); p.static[C_ + '->lamp:I'] = lamp; p.lines.clear(); p.go('LX96Fine507;->go', 0x1000, w, 6144, 3, 3 * w, 1, 3); st = [x for x in p.got if x[0] == 'start']; s = line(p, 'mm detail')
            ok('X96Fine507.go, %s mm, lamp %d: native start gets lens %s; %s' % ('85' if lens else '14', lamp, st[0][7] if st else None, s[0] if s else p.lines), len(st) == 1 and st[0][7] == (lens | (lamp << 8 if lens else 0)) and len(s) == 1 and ('85 mm' if lens else '14 mm') in s[0] and (('strength 0 %' in s[0]) == bool(lamp and lens)) and not p.crash, (st, p.lines, p.crash))
    # ---- 5. the log at the end of a photo
    q.lines.clear(); q.st[30], q.st[31] = f2i(-1.27), f2i(1.357); q.call(C_ + '->tell()V'); s = list(q.lines); q.call(C_ + '->tell()V'); ok('told once: ' + (s[0] if s else ''), len(s) == 1 and len(q.lines) == 1 and '1.27 times darker, 1.36 times the white of the photo instead of 1.72' in s[0] and q.st[30] == 0, s); q.st[30] = f2i(1.7); q.lines.clear(); q.call(C_ + '->tell()V'); ok("   517's own number is left alone", q.lines == [] and i2f(q.st[30]) > 1.6)
    # ---- 6. whole photos of every mode as in 527
    def shot(K, lens, he, mode, light, when, rb, far): p = K(lens=lens, mode=mode); p.rb, p.far = rb, far; p.clock_ = ms(when); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); p.click(k.get('vf', (66666667, 905))); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash, p.hl, p.did
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t, w, rb, far), shot(B, l, he, m, t, w, rb, far)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447)) for w, rb, far in (('2026-12-31 10:44', 1.2, .1), ('2026-12-31 19:00', .55, .3))]; ok('%s, 35, 85 and 14 mm, dark, HDR+E, bright; by day and under lamps: frame for frame as in 527' % name, all(g), g)
    print('all right' if not W.V.bad else '%d WRONG' % W.V.bad); sys.exit(W.V.bad)
