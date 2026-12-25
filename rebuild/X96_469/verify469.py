"""Host check for X96_469: runs the built smali of classes5 on the phone model of X96_467 / 468 and compares it with 468.
Usage: python3 verify469.py smali_469 smali_468 smali_467         (java Asm d classes5.dex dir, see X96_467)
shots.txt: the 272 photos in 50 MP from the logs of 8-24 Dec (viewfinder, plan of GCam; numbers only)"""
import contextlib, io, math, random, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; P468 = HERE.parent / 'X96_468'; sys.dont_write_bytecode = True
D469, D468, D467 = sys.argv[1:4]; V468 = (P468 / 'verify468.py').read_text()
def load(argv, src, name='v468'):
    g = {'__file__': str(P468 / 'verify468.py'), '__name__': name}; a, sys.argv = sys.argv, ['', *argv]
    try: exec(compile(src, 'verify468.py', 'exec'), g)
    finally: sys.argv = a
    return g
G = load([D469, D468], V468.split('\n# ----')[0]); check, one, ms, frames, tet = (G[k] for k in ('check', 'one', 'ms', 'frames', 'tet'))
from smalivm import Obj, Box, Arr, JThrow, b2f, f2b, b2d, d2b
OFF = {'light': 'x96_light469_off.txt', 'plan': 'x96_teleplan469_off.txt', 'ev': 'x96_teleev469_off.txt', 'face': 'x96_face469_off.txt', 'uw': 'x96_uwfirst469_off.txt'}
MORE = 'x96_light469_more.txt'
STOCK, CHANGED = bytes.fromhex('E12340BD2020201E084C211E772A40F9'), bytes.fromhex('E12340BD2020201E284C211E772A40F9')
BASE = 0x7782c8b000; SPOT = BASE + 0x5a86fe4
MAPS = ['7782000000-7782c8a000 r-xp 00000000 fe:2d 1111  /system/lib64/libc.so', '7782c8b000-7788c46000 r-xp 00000000 fe:2d 2222  /data/data/org.codeaurora.snapcam/files/libgcastartup.so',
        '7788c47000-7788de4000 rw-p 05fbc000 fe:2d 2222  /data/data/org.codeaurora.snapcam/files/libgcastartup.so']


def more(P):
    class X(P):
        """+ java.lang.Math, GCam's library in memory with com.RamPatcher, frame data with faces"""
        def __init__(s, *a, **k): s.maps, s.mem469, s.writes, s.broken = list(MAPS), bytearray(STOCK), [], None; super().__init__(*a, **k)
        def android(s, c, name, params, ret, v, sig):
            o = v[0] if v else None
            if c == 'java/lang/Math' and params and params[0] in 'DIJ':
                if name in ('min', 'max'): f = {'min': min, 'max': max}[name]; return d2b(f(b2d(v[0]), b2d(v[1]))) if ret == 'D' else f(v[0], v[1])
                if name == 'sqrt': return d2b(math.sqrt(b2d(v[0])))
                if name == 'pow': return d2b(math.pow(b2d(v[0]), b2d(v[1])))
            if c == 'java/io/FileReader' and v[1] == '/proc/self/maps': o.f.update(n=v[1], l=s.maps); return
            if c == 'pro' and name == 'a': return o.f['d'].get(v[1].f['msg'])
            if c == 'pro': return o.f[name]
            if c == 'java/util/Arrays': n = v[1] if name == 'copyOf' else 0; x = Arr('F', n); x.a[:len(v[0].a)] = v[0].a[:n]; return x if n else str(v[0].a)
            if name == 'entrySet': return Obj('Lset;', it=[Obj('Lentry;', k=k, v=x) for k, x in o.f['d'].items()])
            if c == 'java/util/Set': return o
            if c == 'java/util/Map$Entry': return o.f['k' if name == 'getKey' else 'v']
            return super().android(c, name, params, ret, v, sig)
        def reflect(s, c, n, o, a):
            if c.endswith('Unsafe;') and n == 'allocateInstance': return Obj('Lcom/RamPatcher;')
            if n in ('readRegion', 'setBytes'):
                if s.broken: raise JThrow('Ljava/lang/IllegalStateException;', s.broken)
                off = a[0].v - (SPOT - 8)
                if n == 'readRegion':
                    k = a[1].v
                    if off - k < 0 or off + k > 16: return 'region:%d addr:%d found:' % (k, a[0].v) + '00' * 2 * k
                    return 'region:%d addr:%d found:' % (k, a[0].v) + ''.join('%02X' % x if x > 15 else '%X0' % x for x in s.mem469[off - k:off + k])
                s.writes.append((a[0].v, bytes(x & 255 for x in a[1].a)))
                if s.maps and 0 <= off < 16: s.mem469[off:off + len(a[1].a)] = bytes(x & 255 for x in a[1].a)
                return
            return super().reflect(c, n, o, a)
    return X
N, O = more(G['N']), more(G['O'])
def base(P):
    """468 with the plan accepted up to 100 ms on the 85 / 200 mm as well: what the new ISO rule starts from"""
    class B(P):
        def __init__(s, *a, **k): super().__init__(*a, **k); s.over['Lacquire;->etmax468()J'] = lambda: 100000000 if s.p.get('X96ID') in ('3', '5') else 50000000
    return B
B = base(O)

# ---------------------------------------------------------------- the rule for lamps, written down a second time
def valid(e, i): return e * i if 50 <= i <= 3200 and 1000 <= e <= 200000000 else 0
def darker(frame, vf, plan, qs=3, all_the_way=False):
    """frame = regular frame as 468 takes it -> as 469 should"""
    T = vf[0] * vf[1]; e, i = frame
    if qs != 3 or T <= 5e9 or len(plan) != 2 or not valid(*plan[0]) or not valid(*plan[1]): return frame
    dark, reg = sorted(map(tet, plan))
    if dark == reg or e * i > reg * 1.125: return frame
    share = max(dark / reg, .2) if all_the_way else max(math.sqrt(dark / reg), .4)
    share **= min(1, math.log(T / 5e9, 3)); goal = share * reg
    if e * i <= goal: return frame
    j = min(max(int(goal / e + 1e-9), 100), i); return (e if e * j <= goal else int(max(goal / j, .6 * e))), j
def close(a, b): return abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1 and (a[0] == b[0] or a[1] == b[1])

print('--- exposure of the frames: the photos from the logs again, 468 and 469')
rows = []
for l in (HERE / 'shots.txt').read_text().split('\n'):
    if l and l[0] != '#': x = l.split(); y = [int(z) for z in x[2:]]; rows.append((int(x[0]), x[1], (y[0], y[1]), list(zip(y[4::2], y[5::2])), y[2], y[3]))
nouw = [OFF['uw']]; same = 0; changed = []; wrong = []; offs = []; rest = []
for he, cam, vf, plan, psz, man in rows:
    a, m, b, z = (one(P, he, cam, vf, plan, psz, man, files=f) for P, f in ((O, []), (B, []), (N, nouw), (N, list(OFF.values()))))
    key = lambda r: (r['req'], r['order'], r['frames'], r['late'])
    if key(a) != key(z): offs.append((he, cam, vf, plan))
    ca, cb = Counter(m['req']).most_common(1)[0][0], Counter(b['req']).most_common(1)[0][0]; w = ca if man else darker(ca, vf, plan)
    if not close(cb, w) or [r for r in m['req'] if r != ca] != [r for r in b['req'] if r != cb] or (m['order'], m['frames'], m['late']) != (b['order'], b['frames'], b['late']): wrong.append((he, cam, vf, plan, ca, cb, w))
    if key(a) == key(b): same += 1
    else: changed.append((he, cam, vf, plan, a, m, b, ca, cb))
print('    %d photos: %d the same, %d changed' % (len(rows), same, len(changed)))
check('all as the rule says; dark frame, number and order of the frames as before', wrong[:2], [])
check('all five off files: every photo as 468', offs[:2], [])
check('nothing changes below a viewfinder light of 5e9 (daylight)', all(tet(c[2]) > 5e9 for c in changed))
check('or without a dark frame in the plan (except the longer plan on 85 / 200 mm)', [c[:4] for c in changed if len(c[3]) < 2 and not (c[1] in '59' and not c[0] and max(p[0] for p in c[3]) > 50e6)], [])
print('    share of the light (469 / 468 plan): ' + ', '.join('%.2f: %d' % (k / 20, n) for k, n in sorted(Counter(round(tet(c[8]) / tet(c[7]) * 20) for c in changed).items())))
for he, cam, vf, plan, a, m, b, ca, cb in changed[-9:]:
    r = Counter(a['req']).most_common(1)[0][0]
    print('    %s cam %s viewfinder %-13s plan %-30s 468: %-13s 469: %-13s light %.2f of the plan, %.2f of 468' % ('HDR+E ' if he else 'normal', cam, ms(vf), ' , '.join(ms(p) for p in plan), ms(r), ms(cb), tet(cb) / max(map(tet, plan)), tet(cb) / tet(r)))
for he, cam, vf, plan, want in ((0, '5', (29999981, 1328), [(19811378, 335), (50281932, 355)], (50281932, 216)), (1, '5', (49999957, 2006), [(35677736, 468), (93021656, 400)], (93021656, 267)), (1, '4', (29999994, 1057), [(13564529, 389), (39975016, 852)], (39975016, 340)),
                                (0, '4', (29999994, 1034), [(12959161, 398), (34306844, 931)], (34306844, 374)), (0, '3', (29999993, 982), [(14307130, 343), (37739704, 950)], (66666667, 215))):
    r = one(N, he, cam, vf, plan, 20 if he else 2, 0, files=nouw)['req']; check('   %s cam %s by hand' % ('HDR+E' if he else 'normal', cam), Counter(r).most_common(1)[0][0], want)

# ---------------------------------------------------------------- random viewfinders and plans, the decision alone
def decide(p, he, qs, vf, plan, psz, first=False, man=0):
    p.he_ = he; p.pref['quick_save'] = qs; p.lines.clear(); K = 'SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY'; C = 'Landroid/hardware/camera2/CaptureRequest'
    for k in 'X96P2', 'X96UREQ189', 'X96SHORT149', 'X96BRACKET157', 'X96RISO', 'X96ZISO', 'X96ZET', 'X96FS368', 'X96MANUALNS': p.p.pop(k, None)
    if not first: p.p['X96FS368'] = 'x'
    if man: p.p['X96MANUALNS'] = Box('Long', man)
    p.p['X96HL469'] = 'left over'
    p.see(*vf); p.p.update({'X96PSZ': Box('Long', psz), 'X96PT': Box('Long', int(p.t)), 'X96PET': Box('Long', plan[0][0]), 'X96PISO': Box('Integer', plan[0][1])})
    if len(plan) > 1: p.p['X96P2'] = Obj('Landroid/util/Pair;', first=Box('Long', plan[1][0]), second=Box('Integer', plan[1][1]))
    b = Obj(C + '$Builder;', keys={K[0]: Box('Long', 77), K[1]: Box('Integer', 77)}, tg=[]); like = Obj(C + ';', keys=dict(b.f['keys']), dec=0)
    r = p.call('Lacquire;->bracket149(%s$Builder;%s;)%s;' % (C, C, C), b, like); s = p.p.get('X96SHORT149') or p.p.get('X96UREQ189'); f = lambda q: q and tuple(q.f['keys'][k].v for k in K); v = lambda k: getattr(p.p.get(k), 'v', None)
    assert not any('exception' in x for x in p.lines); hit = p.p.get('X96HL469') is not None
    return dict(plan=r is not like, reg=None if r is like else f(r), short=f(s), riso=v('X96RISO'), z=(v('X96ZET'), v('X96ZISO')), hit=hit, T=v('X96T469'), line=[x for x in p.lines if 'X96_469' in x])
rnd = random.Random(469)
def f(lo, hi): return int(math.exp(rnd.uniform(math.log(lo), math.log(hi))))
def case():
    vf = (rnd.choice((1000000, 8000000, 20000000, 33333333, 50000000, 60000000, 80000000)), f(50, 7000)); T = tet(vf)
    if rnd.random() < .7:      # as GCam plans: regular group near the viewfinder, dark one 1.2 to 8 times below
        r = T * rnd.uniform(.12, 1.6); e = f(max(1e6, r / 6000), min(3e8, max(2e6, r / 50))); L = (e, max(1, int(r / e))); d = tet(L) / rnd.uniform(1.05, 8); e2 = max(1000, int(e * rnd.uniform(.2, 1))); plan = [(e2, max(1, int(d / e2))), L]
    else: plan = [(f(1e6, 4e8), f(50, 6000)) for _ in range(rnd.choice((1, 2, 2)))]
    if rnd.random() < .15: plan = plan[1:] or plan
    return rnd.randrange(2), rnd.choice((0, 1, 2, 3, 3, 3, 3)), vf, plan, rnd.choice((1, 2, 3, 12, 20))
st, wrong = Counter(), []
for cam in '3', '4', '5':
    for files in [], [MORE]:
        n, o = N(cam, files=files), B(cam)
        for _ in range(4000):
            he, qs, vf, plan, psz = c = case(); a, b = decide(o, *c), decide(n, *c); w = dict(a, T=tet(vf), hit=False, line=[])
            if a['plan']:
                w['reg'] = darker(a['reg'], vf, plan, qs, bool(files)); w['hit'] = w['reg'] != a['reg']
            ok = (b['reg'] == w['reg'] or (b['reg'] and w['reg'] and close(b['reg'], w['reg']))) and all(b[k] == w[k] for k in ('plan', 'short', 'riso', 'hit', 'T')) and b['z'] == (b['reg'] if a['z'] == a['reg'] else a['z']) and len(b['line']) == b['hit']
            if not ok: wrong.append((cam, c, a, b, w))
            if b['hit'] and not (b['reg'][1] <= a['reg'][1] and .59 * a['reg'][0] <= b['reg'][0] <= a['reg'][0] and (b['reg'][1] >= 100 or b['reg'][1] == a['reg'][1]) and tet(b['reg']) >= .19 * tet(max(plan, key=tet)) * (1 if files else 2)): wrong.append(('limits', cam, c, a, b, w))
            st['darker' if b['hit'] else 'as planned' if b['plan'] else 'viewfinder rule'] += 1
print('    ' + ', '.join('%s %d' % k for k in sorted(st.items()))); check('24000 random cases, with and without the "more" file: as the rule says; ISO never up, never below 100, shutter at least 0.6, light at least 0.4 (0.2) of the plan', wrong[:1], [])
wrong = []
for cam in '3', '4', '5':
    n, o, t = N(cam, files=[OFF['light']]), B(cam), O(cam); q = N(cam, files=[OFF['light'], OFF['plan']]); x = N(cam); x.p['X96PH469'] = 'x'
    for _ in range(1500):
        c = case(); a = decide(o, *c); k = lambda r: {y: r[y] for y in ('plan', 'reg', 'short', 'riso', 'z')}
        if k(decide(n, *c)) != k(a) or k(decide(x, *c)) != k(a) or k(decide(q, *c)) != k(decide(t, *c)): wrong.append((cam, c))
        m = f(1e5, 1e9)
        if k(decide(q, *c, man=m)) != k(decide(N(cam), *c, man=m)): wrong.append((cam, c, 'manual'))
check('off file, library that cannot be changed, manual shutter: as planned', wrong[:2], [])

# ---------------------------------------------------------------- 14 mm, first photo
print('--- 14 mm: first normal photo of a session at most 1/50 s')
wrong = []; st = Counter()
n, o, q = N('4', files=[OFF['light']]), O('4'), N('4', files=[OFF['light'], OFF['uw']])
for _ in range(3000):
    c = case(); a, b, z, l = decide(o, *c, first=True), decide(n, *c, first=True), decide(q, *c, first=True), decide(n, *c); k = lambda r: (r['plan'], r['reg'], r['short'])
    if k(z) != k(a) or k(l) != k(decide(o, *c)): wrong.append(('off / later', c))
    if c[0] or not a['plan'] or a['reg'][0] <= 20000000: ok = k(a) == k(b)
    else:          # own shutter of the plan, longer where its ISO is above 1600 (209)
        P = max(c[3], key=lambda p: tet(p) if valid(*p) else 0); own = max(P[0], min(100000000, tet(P) // 1600)) if P[1] > 1600 else P[0]
        ok = b['reg'][0] == max(own, min(20000000, a['reg'][0])) and tet(a['reg']) * .97 <= tet(b['reg']) <= tet(a['reg']) * 1.03
    st['shorter' if k(a) != k(b) else 'same'] += 1
    if not ok: wrong.append((c, a, b))
print('    ' + ', '.join('%s %d' % k for k in sorted(st.items()))); check('only the first one, only normal mode, only above 20 ms and never below GCam\'s own shutter; same light; off file as 468', wrong[:2], [])
for cam in '3', '5': check('   cam %s: as 468' % cam, all((lambda c: (lambda x, y: (x['reg'], x['short']) == (y['reg'], y['short']))(decide(N(cam, files=[OFF['light']]), *c, first=True), decide(B(cam), *c, first=True)))(case()) for _ in range(300)))

# ---------------------------------------------------------------- the byte in GCam's library
print('--- the byte in the library')
def state(p): return p.p.get('X96PH469'), bytes(p.mem469) == CHANGED if bytes(p.mem469) in (STOCK, CHANGED) else None
LAMP, PLAIN, DAY = ((29999993, 982), [(14307130, 343), (37739704, 950)]), ((29999993, 982), [(37739704, 950)]), ((8000000, 60), [(2000000, 50), (6000000, 50)])
def opened(p): p.call('Lacquire;->pres469(I)V', 0)
p = N('3'); r = []
for s in PLAIN, LAMP, LAMP, DAY, LAMP: p.photo(*s); r.append(state(p))
check('photo without lamp, with, with, daylight, with', r, [(None, False), ('1', True), ('1', True), ('0', False), ('1', True)]); check('   written only when it has to change, one byte, at the right place', p.writes, [(SPOT, b'\x28'), (SPOT, b'\x08'), (SPOT, b'\x28')])
opened(p); a = state(p); p.over['Lacquire;->on()Z'] = lambda: 0; opened(p); check('camera opens again in GR1: stays; for DCG: back to GCam\'s own', (a, state(p)), (('1', True), ('0', False)))
p = N('3'); p.photo(*LAMP); p.pref['quick_save'] = 2; opened(p); check('camera opens in GR3: back', state(p), ('0', False)); p.photo(*LAMP); check('   photo in GR3: stays', state(p), ('0', False))
for what, set_ in (('other library (other bytes there)', lambda p: p.mem469.__setitem__(slice(0, 16), bytes(range(16)))), ('no library found', lambda p: p.maps.clear()), ('memory access fails', lambda p: setattr(p, 'broken', 'no'))):
    p = N('3'); set_(p); m0 = bytes(p.mem469); r = [Counter(p.photo(*LAMP)['req']).most_common(1)[0][0] for _ in range(3)]; q = B('3')
    check('%s: nothing written, from the 2nd photo on exposed as planned' % what, (state(p)[0], p.writes, bytes(p.mem469) == m0, r[1:]), ('x', [], True, [Counter(q.photo(*LAMP)['req']).most_common(1)[0][0]] * 2)); print('       log:', [x for x in p.lines if 'stay as they were' in x][0][:150])
p = N('3', files=[OFF['light']]); p.photo(*LAMP); check('off file: never touched', (state(p), p.writes), ((None, False), []))
p = N('3', log='0'); p.photo(*LAMP); p.photo(*DAY); check('log off: works the same', (state(p), len(p.writes), p.lines), (('0', False), 2, []))

# ---------------------------------------------------------------- EV
print('--- EV offset')
VF = [(1000000, 50), (10000000, 100), (20000000, 95), (20000000, 249), (20000000, 250), (20000000, 260), (30000000, 200), (30000000, 300), (30000000, 333), (30000000, 334), (30000000, 400), (30000000, 1328), (50000000, 2006), (80000000, 3000), (80000000, 6000), (100000000, 6400)]; sl = [x / 2 for x in range(-4, 5)]
for cam in '3', '4', '5', '9':
    for he in 0, 1:
        for res in 50, 12:
            i = '5' if cam == '9' else cam; a, b, z = (P(i, he=he, res=res, files=f) for P, f in ((O, []), (N, []), (N, [OFF['ev']])))
            for p in a, b, z: p.p['X96CAM'] = cam
            x, y, k = ([p.offset(*v, slider=s) for v in VF for s in sl] for p in (a, b, z))
            if i == '5' and he and res == 50:
                q = O('5'); w = [s + (q.offset(*v, slider=s) - s) * min(1, max(0, tet(v) - 5e9) / 5e9) for v in VF for s in sl]; check('cam %s HDR+E 50 MP: daylight as 468, from 1e10 on as in normal mode, in between a share of it; off file: as 468' % cam, (max(abs(m - n) for m, n in zip(y, w)) < 2e-4, k == x, all(m == n for v, m, n in zip([v for v in VF for s in sl], x, y) if tet(v) <= 5e9)), (True, True, True)); print('       ' + '  '.join('%.2g: %.2f > %.2f' % (tet(v), x[n * len(sl) + 4], y[n * len(sl) + 4]) for n, v in enumerate(VF)))
                check('   manual shutter, and with x96_teleev231_off.txt: as 468', [[p.offset(*v) for v in VF] for p in (N('5', he=1, manual=100), N('5', he=1, files=['x96_teleev231_off.txt']))] == [[p.offset(*v) for v in VF] for p in (O('5', he=1, manual=100), O('5', he=1, files=['x96_teleev231_off.txt']))])
            elif (x, x) != (y, k): check('cam %s he %d res %d as 468' % (cam, he, res), False)
check('all other lenses and modes: as 468', True)

# ---------------------------------------------------------------- faces
print('--- faces')
Fa = 'Landroid/hardware/camera2/params/Face;'
def frame(n, sub=None):
    o = Obj('Lpsk;', d={'STATISTICS_FACES': p0.arr(Fa, [Obj(Fa, msg='face %d' % k) for k in range(n)]) if n is not None else None, 'SENSOR_TIMESTAMP': Box('Long', 5)}, b='5', d_=1, i=Obj('Ljava/util/Map;', d=sub or {}), h='h', g='g', f='f', j='j', e=7, dy='dy'); o.impl = ('Lpro;',); return o
p0 = N('3')
def give(p, o, T): p.p['X96T469'] = Box('Long', int(T)); return p.call('Lacquire;->face469(Lpro;)Lpro;', o)
def key(n): return p0.sget('Landroid/hardware/camera2/CaptureResult;->%s:Landroid/hardware/camera2/CaptureResult$Key;' % n)
def faces(p, o): x = p.invoke('interface', 'Lpro;', 'a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;', 'a', ['L'], 'Ljava/lang/Object;', [o, key('STATISTICS_FACES')]); return x and len(x.a)
r = []
for he, qs, on, T, files, n in ((1, 3, 1, 1e11, [], 1), (1, 3, 1, 1.5e10, [], 3), (1, 3, 1, 1.49e10, [], 1), (0, 3, 1, 1e11, [], 1), (1, 2, 1, 1e11, [], 1), (1, 3, 0, 1e11, [], 1), (1, 3, 1, 1e11, [OFF['face']], 1), (1, 3, 1, 1e11, [], 0), (1, 3, 1, 1e11, [], None)):
    p = N('5', he=he, res=50 if on else 12, files=files); p.pref['quick_save'] = qs; o = frame(n); x = give(p, o, T); r.append((x is not o, faces(p, x), sum('faces left out' in l for l in p.lines)))
check('HDR+E GR1 in dim light: no faces; exactly at 1.5e10 too; brighter, normal, GR3, DCG, off file, no face, no face data: untouched', r, [(True, 0, 1), (True, 0, 1)] + [(False, 1, 0)] * 5 + [(False, 0, 0), (False, None, 0)])
p = N('5', he=1); T = Box('Long', 10 ** 11); o = frame(1); inner = frame(2); o2 = frame(1, {'5': inner}); x = give(p, o, 1e11); y = give(p, o2, 1e11)
I = lambda q, m, r_: p.invoke('interface', 'Lpro;', m + '()' + r_, m, [], r_, [q])
check('everything else comes from the frame itself', [p.invoke('interface', 'Lpro;', 'a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;', 'a', ['L'], 'Ljava/lang/Object;', [x, key('SENSOR_TIMESTAMP')]), I(x, 'b', 'Ljava/lang/String;'), I(x, 'h', 'Ljava/util/Map;'), I(x, 'g', 'Ljava/util/List;'), I(x, 'f', 'Lprj;'), I(x, 'j', 'Lpic;'), I(x, 'e', 'J'), I(x, 'i', 'Ljava/util/Map;') is o.f['i']], [Box('Long', 5), '5', 'h', 'g', 'f', 'j', 7, True])
m = I(y, 'i', 'Ljava/util/Map;').f['d']; check('data of the single lens inside: also without faces', (list(m), m['5'].cls, faces(p, m['5']), m['5'].f['orig'] is inner), (['5'], 'LX96Faces;', 0, True))
p.lines.clear(); T1, T2 = Box('Long', 10 ** 11), Box('Long', 10 ** 11)
for t in T1, T1, T1, T2, T2: p.p['X96T469'] = t; p.call('Lacquire;->face469(Lpro;)Lpro;', o)
check('one log line per photo', sum('faces left out' in l for l in p.lines), 2)
w = p.new('LX96Meta153;'); w.f.update(orig=o, result=None); p.p['X96T469'] = T1; check('frame of a normal shot in our own wrapper: untouched', p.call('Lacquire;->face469(Lpro;)Lpro;', w) is w)

# ---------------------------------------------------------------- noise of HDR+ Enhanced frames
print('--- noise by the ISO the frame really had (HDR+ Enhanced)')
def noise(p, raw):
    p.static['Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I'] = 400; p.call('Lacquire;->gain161(Lpro;[FLandroid/util/Pair;)V', frame(0), p.arr('F', [f2b(8.0), f2b(1.0)]), Obj('Landroid/util/Pair;', first=Box('Long', 93021656), second=raw)); return p.static['Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I']
p = N('5', he=1); a = noise(p, Box('Integer', 267)); p.photo((49999957, 2006), [(35677736, 468), (93021656, 400)], 20); b = noise(p, Box('Integer', 267)); c = noise(p, None); p.photo((49999957, 2006), [(93021656, 400)], 20); d = noise(p, Box('Integer', 267))
check('only for photos taken darker; no ISO known: left alone', (a, b, c, d), (400, 267, 400, 400)); check('   the log line of that step is still there', any('GAIN_OUTPUT' in x for x in p.lines))

print('--- one frame of HDR+ Enhanced through the whole chain: into GCam, light, noise')
def chain(P, he):
    p = P('5', he=he); p.photo((49999957, 2006), [(35677736, 468), (93021656, 400)], 20 if he else 2); p.lines.clear(); C = 'Ljava/util/concurrent/ConcurrentHashMap;'; A = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
    o = frame(1); o.f['d'].update(SENSOR_EXPOSURE_TIME=Box('Long', 79999940), SENSOR_SENSITIVITY=Box('Integer', 400)); q = p.call(A, p.new('Lacquire;'), o, Obj('Lprw;', ts=5)); q.impl = ('Lpro;',)
    c = p.new('LX96C;'); c.f.update(mapping=Obj(C, d={Box('Long', 5): Box('Long', 9)}), meta=Obj(C, d={Box('Long', 9): Obj('Landroid/util/Pair;', first=Box('Long', 93021656), second=Box('Integer', 267))})); p.p['X96CB148'] = c
    I = 'Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I'; p.static[I] = 400; x = p.call(A, p.new('Lacquire;'), q, p.arr('F', [f2b(8.0), f2b(1.0)])); return faces(p, q), round(b2f(x.a[0]), 3), p.static[I]
check('468 / 469: faces, gain 8 x (93.02 ms x 267) / (80 ms x 400) = 6.209, ISO for the noise', (chain(O, 1), chain(N, 1)), ((1, 6.209, 400), (0, 6.209, 267)))

# ---------------------------------------------------------------- all checks of 467 and 468 with the five changes off
print('--- the checks of 468 (and in them those of 467) on this build, five off files set')
old = 's.lens, s.files = lens, set(files)'; src = V468.replace("SRC = (P467 / 'verify467.py').read_text()", "SRC = (P467 / 'verify467.py').read_text().replace(%r, %r)" % (old, old + ' | %r' % set(OFF.values()))); assert src != V468
out = io.StringIO(); rc = None
try:
    with contextlib.redirect_stdout(out): load([D469, D467], src, '__main__')
except SystemExit as e: rc = e.code
t = out.getvalue(); check('468: %d checks' % t.count(' ok   '), (rc, [l for l in t.split('\n') if 'WRONG' in l][:3], 'all ok' in t), (False, [], True))
print('FAILED %d' % G['bad'] if G['bad'] else 'all ok'); sys.exit(bool(G['bad']))
