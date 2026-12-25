"""Host check for X96_468: runs the built smali of classes5 on the phone model of X96_467 (smalivm.py, first part of verify467.py) and compares it with 467.
Usage: python3 verify468.py smali_468 smali_467         (java Asm d classes5.dex dir, see X96_467)
shots.txt: the 262 photos in 50 MP from the logs of 8-24 Dec (viewfinder, plan of GCam; numbers only)"""
import math, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; P467 = HERE.parent / 'X96_467'; sys.path.insert(0, str(P467)); sys.dont_write_bytecode = True
import smalivm
from smalivm import Obj, Box, b2f, f2b, b2d, d2b


class VM(smalivm.VM):
    """parses every folder once"""
    seen = {}
    def __init__(s, folder):
        if folder not in s.seen: super().__init__(folder); s.seen[folder] = (s.m, s.super, dict(s.static), s.fields)
        s.m, s.super, st, s.fields = s.seen[folder]; s.static, s.steps, s.count = dict(st), 0, {}
smalivm.VM = VM
SRC = (P467 / 'verify467.py').read_text()


def phone(folder):
    g = {'__file__': str(P467 / 'verify467.py'), '__name__': 'phone'}; a, sys.argv = sys.argv, ['', folder]
    exec(compile(SRC.split('\nbad = 0\n')[0], 'verify467.py', 'exec'), g); sys.argv = a

    class Dark(g['Phone']):
        """+ viewfinder and plan in front of the shot, frames as long as requested, java.lang.Math"""
        vf = plan = None; psz = 2
        def call(s, k, *a):
            if k.startswith('Lacquire;->fire150('):
                s.reqs = []
                if s.vf: s.see(*s.vf)
                if s.plan:
                    s.p.update({'X96PSZ': Box('Long', s.psz), 'X96PT': Box('Long', int(s.t)), 'X96PET': Box('Long', s.plan[0][0]), 'X96PISO': Box('Integer', s.plan[0][1])})
                    if len(s.plan) > 1: s.p['X96P2'] = Obj('Landroid/util/Pair;', first=Box('Long', s.plan[1][0]), second=Box('Integer', s.plan[1][1]))
            return super().call(k, *a)
        def see(s, et, iso): s.p.update({'X96VET': Box('Long', et), 'X96VISO': Box('Integer', iso)})
        def queue(s, kind, cb, req):
            if kind == 'F' and 'SENSOR_EXPOSURE_TIME' in req.f['keys']:
                r = tuple(req.f['keys'][x].v for x in ('SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY')); s.reqs.append(r); s.E = r[0] / 1e6
            return super().queue(kind, cb, req)
        def photo(s, vf, plan, psz=2): s.vf, s.plan, s.psz = vf, plan, psz; r = s.shot(); r['req'] = s.reqs; return r
        def offset(s, et, iso, slider=0.0):
            """EV of the next photo, as GCam gets it"""
            s.see(et, iso); r = s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), Obj('Lcom/google/googlex/gcam/AeShotParams;'), Box('Float', slider)); return round(r.v, 4)
        def android(s, c, name, params, ret, v, sig):
            if c == 'java/lang/Math':
                if name == 'log10': return d2b(math.log10(b2d(v[0])))
                if name == 'round': return math.floor((b2f if params[0] == 'F' else b2d)(v[0]) + .5)
                if name in ('min', 'max') and ret == 'F': return f2b({'min': min, 'max': max}[name](b2f(v[0]), b2f(v[1])))
                if name in ('min', 'max', 'abs') and ret in 'IJ': return {'min': min, 'max': max, 'abs': abs}[name](*v)
                raise NotImplementedError(name + sig)
            return super().android(c, name, params, ret, v, sig)
    Dark.G = g
    return Dark


D468, D467 = sys.argv[1:3]
N, O = phone(D468), phone(D467)
bad = 0
def check(name, got, want=True):
    global bad; ok = got == want; bad += not ok; print('%-104s %s%s' % (name, 'ok   ' if ok else 'WRONG ', '' if ok and want is True else got if ok else '%s\n%84sexpected %s' % (got, '', want)))
def ms(r): return '%.1f ms/%d' % (r[0] / 1e6, r[1])
def frames(r): return ' + '.join('%d x %s' % (n, ms(k)) for k, n in Counter(r).items())
def tet(r): return r[0] * r[1]
def one(P, he, cam, vf, plan, psz, man, **k):
    p = P('5' if cam == '9' else cam, he=he, **k); p.p['X96CAM'] = p.lens = cam; p.p['X96FIRST468'] = 'x'
    if man: p.p['X96MANUALNS'] = Box('Long', man)
    return p.photo(vf, plan, psz)


# ---------------------------------------------------------------- exposure
print('--- exposure of the frames: the photos from the logs again, 467 and 468')
rows = []
for l in (HERE / 'shots.txt').read_text().split('\n'):
    if l and l[0] != '#': x = l.split(); y = [int(z) for z in x[2:]]; rows.append((int(x[0]), x[1], (y[0], y[1]), list(zip(y[4::2], y[5::2])), y[2], y[3]))
same = other = 0; changed = []; off = 0
for he, cam, vf, plan, psz, man in rows:
    a, b = one(O, he, cam, vf, plan, psz, man), one(N, he, cam, vf, plan, psz, man); key = lambda r: (r['req'], r['order'], r['frames'], r['late'])
    if key(a) == key(b): same += 1
    else: changed.append((he, cam, vf, plan, psz, man, a, b))
    if cam == '3': off += key(a) == key(one(N, he, cam, vf, plan, psz, man, files=['x96_plan468_off.txt']))
print('    %d photos: %d the same, %d changed' % (len(rows), same, len(changed)))
check('changed: 35 mm only, and only where the plan was refused in the dark (viewfinder above ISO 3200 or planned frames above 50 ms)',
      all(c[1] == '3' and not c[5] and (c[2][1] > 3200 if c[0] else max(p[0] for p in c[3]) > 50e6) for c in changed))
check('x96_plan468_off.txt: all photos of the 35 mm as 467', off, sum(r[1] == '3' for r in rows))
for he, cam, vf, plan, psz, man, a, b in changed:
    reg = max(plan, key=tet); r = b['req']; long = Counter(r).most_common(1)[0][0]
    print('    %s viewfinder %-14s plan %-34s 467: %-26s 468: %s' % ('HDR+E ' if he else 'normal', ms(vf), ' , '.join(ms(p) for p in plan), frames(a['req']), frames(r)))
    check('   regular frames: light as planned (or the most the sensor gives), ISO <= 1600; short frame first; same number of frames',
          (.98 <= tet(long) / min(tet(reg), (200 if he else 100) * 1e6 * 1600) <= 1.0001, long[1] <= 1600, long[0] <= (200e6 if he else 100e6), len(plan) < 2 or r[0] == min(plan, key=tet), len(r) == len(a['req']), b['frames'] == a['frames']), (True,) * 6)

# the plan check alone, random viewfinders and plans, against the rules written down a second time
def rules(he, qs, vf, plan, psz):
    def valid(e, i): return e * i if 50 <= i <= 3200 and 1000 <= e <= 200000000 else 0
    def cap(e, i, lim):          # same light, ISO 1600 at most, shutter up to lim
        e2 = max(e, min(lim, e * i // 1600)); return (e2, e * i // e2) if i > 1600 and e2 > e else (e, i)
    T = vf[0] * vf[1]; pa = valid(*plan[0])
    if he:
        if psz < 3 or not pa: return None
        if len(plan) == 1:
            if (2 * pa <= 3 * T and T > 10 ** 9 and 5 * pa < T and qs < 2) or (2 * pa > 3 * T and plan[0][1] > 1600): return None
            e, i = cap(*plan[0], 200000000); return (e, min(i, 1600)), None
        pb = valid(*plan[1])
        if pa >= pb or plan[0][0] >= plan[1][0] or (5 * pb < T and qs < 2) or pb > 2 * T: return None
        e, i = cap(*plan[1], 200000000); return (e, min(i, 1600)), plan[0]
    if not pa or (len(plan) > 1 and not valid(*plan[1])): return None
    L, S = (plan[1], plan[0]) if len(plan) > 1 and valid(*plan[1]) > pa else (plan[0], None)
    if L[0] > 100000000 or tet(L) > 2 * T or (T > 10 ** 9 and 16 * tet(L) < T): return None
    e, i = cap(*L, 100000000)
    if i > 50:                   # 254 / 424: longer shutter instead of ISO, up to 1/30 s, above ISO 400 up to 1/15 s
        t = e * i; lim = min(t // 400, 66666667) if t // 400 > 33333333 else 33333333; e2 = min(t // 50, lim)
        if e2 > e: e, i = e2, t // e2
    return (e, min(i, 1600)), S
def plan_check(p, he, qs, vf, plan, psz):
    p.he_ = he; p.pref['quick_save'] = qs; p.lines.clear(); K = 'SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY'; C = 'Landroid/hardware/camera2/CaptureRequest'
    for k in 'X96P2', 'X96UREQ189', 'X96SHORT149', 'X96BRACKET157': p.p.pop(k, None)
    p.see(*vf); p.p.update({'X96PSZ': Box('Long', psz), 'X96PT': Box('Long', int(p.t)), 'X96PET': Box('Long', plan[0][0]), 'X96PISO': Box('Integer', plan[0][1])})
    if len(plan) > 1: p.p['X96P2'] = Obj('Landroid/util/Pair;', first=Box('Long', plan[1][0]), second=Box('Integer', plan[1][1]))
    b = Obj(C + '$Builder;', keys={K[0]: Box('Long', 77), K[1]: Box('Integer', 77)}, tg=[]); base = Obj(C + ';', keys=dict(b.f['keys']), dec=0)
    r = p.call('Lacquire;->bracket149(%s$Builder;%s;)%s;' % (C, C, C), b, base); s = p.p.get('X96SHORT149') or p.p.get('X96UREQ189'); f = lambda q: q and tuple(q.f['keys'][k].v for k in K)
    assert not any('exception' in x for x in p.lines); return None if r is base else (f(r), f(s))
import random
rnd = random.Random(468); n, o = N('3'), O('3'); st = Counter(); wrong = []
def f(lo, hi): return int(math.exp(rnd.uniform(math.log(lo), math.log(hi))))
for _ in range(12000):
    he, qs = rnd.randrange(2), rnd.choice((0, 1, 2, 3, 3, 3)); vf = (rnd.choice((1000000, 8000000, 20000000, 33333333, 50000000, 60000000, 80000000, 125000000)), rnd.choice((f(50, 7000), f(50, 7000), 4551)))
    plan = [(f(1e6, 4e8), f(50, 6000)) for _ in range(rnd.choice((1, 2, 2)))]; psz = rnd.choice((1, 2, 3, 12, 20))
    if rnd.random() < .9: plan.sort(key=tet)
    a, b, w = plan_check(o, he, qs, vf, plan, psz), plan_check(n, he, qs, vf, plan, psz), rules(he, qs, vf, plan, psz); L = max(plan, key=tet)
    if b != w or (a != b and not (vf[1] > 3200 or (L[1] > 1600 if he else L[0] > 50e6))): wrong.append((he, qs, vf, plan, psz, a, b, w))
    st['HDR+E ' if he else 'normal', 'plan' if w else 'viewfinder rule', 'as 467' if a == b else 'changed'] += 1
print('    ' + ', '.join('%s %s %s: %d' % (*k, st[k]) for k in sorted(st))); check('12000 random cases: as the rules say; other than 467 only above viewfinder ISO 3200, plan ET 50 ms (normal) or plan ISO 1600 (HDR+E)', wrong[:2], [])

# ---------------------------------------------------------------- EV
print('--- EV offset (light in the viewfinder = ns * ISO)')
def want(t, ev, slider=0, end=-1.3):
    a = math.log10(t / 1e11); b = a - slider * math.log10(2); return ev if a <= 0 and b <= 0 else min(ev, -.3 + (end + .3) * min(1, max(0, b / math.log10(2.2))))
VF = [(1000000, 50), (4000000, 50), (10000000, 100), (10000000, 250), (20000000, 340), (30000000, 752), (40000000, 1290), (30000000, 2232), (50000000, 1829), (50000000, 1999), (50000000, 2000), (50000000, 2001), (50000000, 2400), (50000000, 2700),
      (50000000, 3000), (60000000, 2766), (60000000, 3127), (60000000, 3457), (50000000, 4399), (49999990, 4551), (60000000, 4551), (80000000, 4551), (100000000, 6400)]
for he in 0, 1:
    o, p, m = O('3', he=he), N('3', he=he), N('3', he=he, files=['x96_dark468_more.txt']); a = [o.offset(*v) for v in VF]; b = [p.offset(*v) for v in VF]; c = [m.offset(*v) for v in VF]
    print('    %s  ' % ('HDR+E ' if he else 'normal') + '  '.join('%.3g: %.2f > %.2f (%.2f)' % (tet(v), x, y, z) for v, x, y, z in zip(VF, a, b, c) if tet(v) > 5e10))
    check('%s: up to 1e11 as 467, then down to -1.3 at 2.2e11, flat after that' % ('HDR+E ' if he else 'normal'), all(abs(y - want(tet(v), x)) < 2e-3 for v, x, y in zip(VF, a, b)))
    check('   with x96_dark468_more.txt the same line down to -1.85', all(abs(y - want(tet(v), x, 0, -1.85)) < 2e-3 for v, x, y in zip(VF, a, c)))
    q = N('3', he=he, files=['x96_dark468_off.txt']); check('   x96_dark468_off.txt = 467', [q.offset(*v) for v in VF] == a)
    sl = [x / 4 for x in range(-8, 9)]; o, q = O('3', he=he), N('3', he=he); check('   EV slider -2 to +2: as the rule says (slider taken out of the light)', all(abs(q.offset(*v, slider=x) - x - want(tet(v), o.offset(*v, slider=x) - x, x)) < 2e-3 for v in VF for x in sl))
    # a scene of light L: the slider moves the viewfinder with it, up to its limit of 50 ms at ISO 4551
    def total(P, L, x): t = min(L * 2 ** x, 2.2755e11); return P.offset(50000000, round(t / 5e7), slider=x)
    for L in 3e10, 8e10, 1e11, 1.3e11, 1.6e11, 2.2e11, 3e11, 5e11: z = [total(q, L, x) for x in sl]; w = [total(o, L, x) for x in sl]; print('       light %.2g, slider -1 / 0 / +1: 467 %.2f / %.2f / %.2f, 468 %.2f / %.2f / %.2f' % (L, w[4], w[8], w[12], z[4], z[8], z[12])); check('   slider up = brighter, down = darker, never dead (at least 0.2 EV per 0.25)', min(k - j for j, k in zip(z, z[1:])) >= .2)
    q, o2 = N('3', he=he, manual=100), O('3', he=he, manual=100); check('   manual shutter: as 467', [q.offset(*v) for v in VF] == [o2.offset(*v) for v in VF])
    for cam, res in ('5', 50), ('9', 50), ('4', 50), ('3', 12), ('5', 12), ('4', 12):
        x, y = O(cam, res=res, he=he), N(cam, res=res, he=he); r = [x.offset(*v) for v in VF] == [y.offset(*v) for v in VF]; check('   cam %s %s: as 467' % (cam, 'DCG' if res == 12 else '50 MP'), r)
p = N('3', he=1); p.offset(60000000, 4551); l = [x for x in p.lines if 'EV offset' in x]; print('    log:', l[-1]); check('HDR+E log line has the light value now', 'viewfinder TET=273060000000' in l[-1])

# ---------------------------------------------------------------- both together: his two photos
print('--- the living room of 24 Dec, both changes together (plan scaled with the new EV)')
for he, vf, plan, psz, ev0 in (1, (60000000, 4551), [(44885848, 963), (100000000, 1227)], 12, -.3), (0, (49999990, 4551), [(38260612, 991), (66666664, 1904)], 2, -.1207):
    a = one(O, he, '3', vf, plan, psz, 0); d = N('3', he=he).offset(*vf) - ev0; pl = [(e, round(i * 2 ** d)) for e, i in plan]; b = one(N, he, '3', vf, pl, psz, 0)
    print('    %s EV %.2f > %.2f; 467: %s, last frame after %d ms; 468: %s, last frame after %d ms' % ('HDR+E ' if he else 'normal', ev0, ev0 + d, frames(a['req']), a['last'], frames(b['req']), b['last']))
    r = Counter(b['req']).most_common(1)[0][0]; print('       light of a regular frame (ms x gain): %d > %d; Ray 1176, RawR 1813 in the same room' % (Counter(a['req']).most_common(1)[0][0][0] / 1e6 * min(1600, Counter(a['req']).most_common(1)[0][0][1]) / 50, tet(r) / 5e7))
    check('   plan used', any('ZSL_PLAN ET=' in x or 'X96_149 BRACKET' in x for x in b['log']))

# ---------------------------------------------------------------- burst
print('--- burst')
R17, OLD17 = 'F' * 17 + 'gg', 'F' * 9 + 'gg' + 'F' * 8
first = 'X96_468 first 50 MP photo'
for cam in '3', '5', '4', '9':
    d = 'D' if cam in '35' else ''; p = N(cam); a, b, c = p.shot(), p.shot(), p.shot(); check('cam %s: first photo after the app start 9 + 8, then in one piece' % cam, [(x['order'], x['frames'], x['late']) for x in (a, b, c)], [(d + OLD17, 17, 0), (R17, 17, 0), (R17, 17, 0)])
    check('   log line only at the first', [sum(first in y for y in x['log']) for x in (a, b, c)], [1, 0, 0]); check('   one message per photo, at the last frame', [[t for t, _ in x['toast']] == [x['last']] for x in (a, b, c)], [True] * 3)
    p.reopen(cam); q = O(cam); q.shot(); q.reopen(cam); check('   camera opened again (lens switch): as 467', p.shot()['order'], q.shot()['order'])
HE = (30000000, 860), [(12400000, 346), (36400000, 315)], 15
p, q = N('3', he=1), O('3', he=1); a = p.photo(*HE); p.he_ = 0; p.plan = None; b = p.shot(); check('first photo in HDR+ Enhanced: as 467, no log line; the next normal one in one piece', (a['order'] == q.photo(*HE)['order'], sum(first in y for y in a['log']), b['order'][-19:]), (True, 0, R17))
p, q = N('3', files=['x96_first468_off.txt']), O('3'); check('x96_first468_off.txt = 467', [p.shot()['order'] for _ in range(3)], [q.shot()['order'] for _ in range(3)])
p = N('5'); p.drop = {4}; a = p.shot(); p.drop = set(); b = p.shot(); check('first photo loses a frame: complete, later 9 at once', (a['frames'], b['order'][-19:]), (17, OLD17))

# ---------------------------------------------------------------- everything 467 checks
print('--- the 74 checks of 467 on this build (x96_first468_off.txt set, because they expect the whole burst on the first photo)')
def run467(folder, files):
    import io, contextlib
    src = SRC.replace("s.lens, s.files = lens, set(files)", "s.lens, s.files = lens, set(files) | %r" % set(files)); assert src != SRC or not files
    a, sys.argv = sys.argv, ['', folder]; f = io.StringIO(); rc = None
    try:
        with contextlib.redirect_stdout(f): exec(compile(src, 'verify467.py', 'exec'), {'__file__': str(P467 / 'verify467.py'), '__name__': 'x'})
    except SystemExit as e: rc = e.code
    sys.argv = a; t = f.getvalue(); return bool(rc), t.count(' ok   '), [l for l in t.split('\n') if 'WRONG' in l]
r = run467(D468, ['x96_first468_off.txt']); check('468', r, (False, 74, []))
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
