"""Host check for X96_527 on the phone model of ../X96_515/verify515.py and ../X96_516/verify516.py: the compiled classes of the finished APK.
X96Day527 alone: height of the sun against NOAA's formulas and the calendar, every time zone, the light outside, all against the same thing written down in Python. X96Corner502.plan: what GCam is told in 526 and 527, his photos and 127 looked at
scenes at the hour they were taken, dusk, lamps, clocks and places of other kinds, off files. Whole photos frame for frame as in 526.
python3 verify527.py SMALI5_526 SMALI5_527 SMALI2_526 SMALI4 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; SMALI2, SMALI4: classes2 and classes4 of 526; GCAM_SMALI: classes, classes3)"""
import datetime, math, random, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(ME / 'test'), str(R / 'X96_515'), str(R / 'X96_516')]
import verify515 as D
from verify515 import *
import verify516 as M
from smalivm import b2d, d2b, b2f, f2b
from zones527 import table, text
ok = W.V.ok; OFF = 'x96_day527_off.txt'; S_ = 'LX96Day527;'; HOME = 'Europe/Belgrade'
CET = datetime.timezone(datetime.timedelta(hours=1)); ms = lambda s, tz=CET: int(datetime.datetime.strptime(s, '%Y-%m-%d %H:%M').replace(tzinfo=tz).timestamp() * 1000)


# ---- the same rule in Python, and the height of the sun by NOAA's formulas (another way than the one in the app)
def noaa(t, lat, lon):
    c = (t / 86400000 + 2440587.5 - 2451545) / 36525; r, d = math.radians, math.degrees; L = (280.46646 + c * (36000.76983 + .0003032 * c)) % 360; m = 357.52911 + c * (35999.05029 - .0001537 * c); e = .016708634 - c * (.000042037 + .0000001267 * c)
    q = math.sin(r(m)) * (1.914602 - c * (.004817 + .000014 * c)) + math.sin(r(2 * m)) * (.019993 - .000101 * c) + math.sin(r(3 * m)) * .000289; o = 125.04 - 1934.136 * c; a = L + q - .00569 - .00478 * math.sin(r(o))
    ob = 23 + (26 + (21.448 - c * (46.815 + c * (.00059 - c * .001813))) / 60) / 60 + .00256 * math.cos(r(o)); dec = math.asin(math.sin(r(ob)) * math.sin(r(a))); y = math.tan(r(ob / 2)) ** 2
    eq = 4 * d(y * math.sin(2 * r(L)) - 2 * e * math.sin(r(m)) + 4 * e * y * math.sin(r(m)) * math.cos(2 * r(L)) - .5 * y * y * math.sin(4 * r(L)) - 1.25 * e * e * math.sin(2 * r(m)))
    h = ((t / 60000) % 1440 + eq + 4 * lon) / 4 - 180; return d(math.asin(math.sin(r(lat)) * math.sin(dec) + math.cos(r(lat)) * math.cos(dec) * math.cos(r(h))))
def seidelmann(h):
    x = h / 90; k = (3.74, 3.97, -4.07, 1.47) if h >= 20 else (3.05, 13.28, -45.98, 64.33) if h >= 5 else (2.88, 22.26, -207.64, 1034.3) if h >= -.8 else (2.88, 21.81, -258.11, -858.36); return sum(c * x ** i for i, c in enumerate(k))
TAB = ((-2, 2.28), (0, 2.88), (2, 3.28), (5, 3.65), (10, 4.05), (20, 4.44), (40, 4.83), (90, 5.11)); part = lambda x: max(0., min(1., x))
def clear(h): i = next((i for i in range(1, 8) if h < TAB[i][0]), 7); (a, b), (c, d) = TAB[i - 1:i + 1]; return b + (h - a) / (c - a) * (d - b)
def outside(h, x): return 1. if h < 0 else part((5.2e12 / (x * 10 ** clear(h - 2)) - .05) / .04)
def low(h): return 1. if h < 0 else part((9 - h) / 5)


def clocked(K):
    """the phone knows the time and its time zone"""
    class C(K):
        clock_, zone_, asked_, fail_ = ms('2026-12-31 10:44'), HOME, 0, None
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'Ljava/lang/System;' and name == 'currentTimeMillis': return s.clock_
            if cls == 'Ljava/util/TimeZone;':
                if s.fail_: raise JThrow('Ljava/lang/IllegalStateException;', s.fail_)
                if name == 'getDefault': s.asked_ += 1; return Obj('Ljava/util/TimeZone;')
                return s.zone_
            if cls == 'Ljava/lang/String;' and name == 'indexOf' and len(v) == 3: return v[0].find(v[1], v[2])
            if cls == 'Ljava/lang/Math;' and params and params[0] == 'D' and ret == 'D' and name in ('sin', 'cos', 'atan2', 'asin', 'sqrt', 'pow', 'toRadians', 'toDegrees'):
                f = {'toRadians': math.radians, 'toDegrees': math.degrees, 'pow': math.pow}.get(name) or getattr(math, name); return d2b(f(*map(b2d, v)))
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def do_(s, name, sig, *a): return s.call(S_ + '->' + name + sig, *a)
        def sun_(s, t, a, o): return b2d(s.do_('sun', '(JDD)D', t, d2b(a), d2b(o)))
        def fresh_(s): s.static[S_ + '->at:J'] = 0; return s
    return C


if __name__ == '__main__':
    d5 = sys.argv[1:3]; gc = [sys.argv[3]] + sys.argv[5:] + [sys.argv[4]]; A, B = (clocked(phone(d, gc)) for d in d5)
    # ---- 1. text
    read = lambda d: {str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')}; a, b = map(read, d5); ok('classes5: X96Day527 is new, X96Corner502 and acquire differ', set(b) - set(a) == {'X96Day527.smali'} and not set(a) - set(b) and sorted(k for k in a if a[k] != b[k]) == ['X96Corner502.smali', 'acquire.smali'])
    x = [(l, m) for l, m in zip(a['acquire.smali'].split('\n'), b['acquire.smali'].split('\n')) if l != m]; ok('acquire: only the start line', len(x) == 1 and 'X96_527 rooms by day are no longer taken for outdoors at dusk (off: x96_day527_off.txt); X96_526 near things' in x[0][1] and x[0][1].replace('X96_527 rooms by day are no longer taken for outdoors at dusk (off: x96_day527_off.txt); ', '') == x[0][0])
    cut = lambda t, n: t[t.index('.method ' + n):].split('.end method')[0]; other = lambda t: t.replace(cut(t, 'static plan('), '').replace('.method private static far(', '.method static far('); ok('X96Corner502: all but plan word for word (far may be called from outside)', other(a['X96Corner502.smali']) == other(b['X96Corner502.smali']))
    ok('the table is the one of test/zones527.py', text(table()) in b['X96Day527.smali'], len(table()))
    # ---- 2. X96Day527 alone
    def cam(K, lens, *files, he=1): p = K(lens=lens); p.files.update(files); p.photo(he=he, **({'plan': [(8000000, 100)] * 20} if he else {})); return p
    P = {(l, h): (cam(A, l, he=h), cam(B, l, he=h)) for l in '3459' for h in (0, 1)}; f = lambda l: FACTOR[l]; q = P['3', 1][1]; rnd = random.Random(527)
    e = [(abs(q.sun_(t, la, lo) - noaa(t, la, lo)), t, la, lo) for t, la, lo in ((rnd.randrange(ms('2024-01-01 00:00'), ms('2045-01-01 00:00')), rnd.uniform(-66, 66), rnd.uniform(-180, 180)) for _ in range(400))]; ok('height of the sun, 400 times and places 2024 to 2044, against NOAA: at most %.3f degrees off' % max(e)[0], max(e)[0] < .03, max(e))
    UTC = datetime.timezone.utc
    for what, t, la, lo, h in (('sunrise in Belgrade, 31 Dec, 7:16', ms('2026-12-31 07:16'), 44.82, 20.46, -.83), ('sunset, 16:06', ms('2026-12-31 16:06'), 44.82, 20.46, -.83), ('noon on 21 June', ms('2027-06-21 11:40'), 44.82, 20.46, 68.6), ('equator, equinox, noon', ms('2027-03-20 12:07', UTC), 0, 0, 90)): v = q.sun_(t, la, lo); ok('%s: %.1f degrees' % (what, v), abs(v - h) < .5, h)
    z = table(); g = [n for n in z if (lambda r: r is None or [b2d(i) for i in r.a] != list(map(float, z[n])))(q.do_('place', '(Ljava/lang/String;)[D', n))]; ok('all %d time zones: their place' % len(z), not g, g[:5]); ok('a zone that is not in the list, half a name, nothing', all(not q.do_('place', '(Ljava/lang/String;)[D', n) for n in ('GMT', 'GMT+01:00', 'Etc/UTC', 'Belgrade', 'Europe/Belgrad', 'Europe', '')))
    v = [i / 4 for i in range(-8, 361)]; ok('light of a clear sky: as here; within a quarter of Seidelmann\'s formulas (the limits are 10 to 1 apart)', all(abs(b2d(q.do_('clear', '(D)D', d2b(h))) - clear(h)) < 1e-12 for h in v) and max(abs(clear(h) - seidelmann(h)) for h in v) < .1, max((abs(clear(h) - seidelmann(h)), h) for h in v))
    ok('switched off: the sun is not known, no time zone asked', (lambda p: (p.fresh_(), setattr(p, 'asked_', 0), b2d(p.do_('height', '()D')) == -99 and p.asked_ == 0)[-1])(cam(B, '3', OFF)))
    q.fresh_(); q.asked_ = 0; h0 = b2d(q.do_('height', '()D')); q.clock_ += 29000; h1 = b2d(q.do_('height', '()D')); n1 = q.asked_; q.clock_ += 2000; h2 = b2d(q.do_('height', '()D')); n2 = q.asked_; q.clock_ -= 3600000; h3 = b2d(q.do_('height', '()D')); ok('reckoned anew after 30 s, and when the clock is set back', (h0 == h1 and n1 == 1 and n2 == 2 and q.asked_ == 3 and h2 > h0 > h3), (h0, h1, h2, h3, q.asked_)); q.clock_ = ms('2026-12-31 10:44'); q.fresh_()
    # ---- 3. what GCam is told: (brighter by, our EV offset). x: light as the 35 mm sees it
    def tell(p, when, x, c, d, l, zone=HOME, **k): p.clock_ = when if isinstance(when, int) else ms(when); p.zone_ = zone; S_ in str(p.m.keys()) and p.fresh_(); n = len(p.lines); r = p.bias(x * f(l), c, d, wait=3000, **k); return r, [t for t in p.lines[n:] if 'X96_515' in t or 'X96_527' in t or 'X96_503' in t]
    def want(h, x, c, d, l, he):
        """-> planned brighter, and how much of the dusk look is left (late)"""
        day = 20 * part(2 - x / 4e8); lo = 1.3 - .05 * part(x / 3e9 - 1); s = 0 if l == '4' else part((4e11 - x) / 3e11) * max(part((c - lo) / .06), part((.18 - d) / .055) * part((c - .75) / .15)); r = part((x - 8e8) / 7e8); o = outside(h, x); return max(day, s * (20 + r * ((15 if l == '3' and he else 10) * o * low(h) - 4 * (1 - o)))), s * r * o
    ROOMS = (('living room, 10:44:26', '3', 9.41e9, 1.31, 1 / 12.1), ('kitchen, 10:49:57', '3', 7.36e9, 1.38, 1 / 9.9))
    for n, l, x, c, d in ROOMS:
        (a, s), (b, t) = (tell(p, '2026-12-31 ' + n[-8:-3], x, c, d, l) for p in P[l, 0]); ok('%s: was +30 and no EV offset, now +16 and -0.3 like any room' % n, a == (30, 0) and b == (16, -.3), (a, b)); ok('   told in the log', len(t) == 1 and 'X96_527 a room by day, too dark for outside with the sun 21 degrees up' in t[0] and 'planned 16.0 of 255 brighter' in t[0] and OFF in t[0], t)
    for n, l, x, c, d in (('snowman', '5', 2.33e10, 1.04, 1 / .9), ('gnome', '5', 1.27e10, .98, 1 / 3.3), ('Christmas tree', '5', 5.36e10, 1.05, 1 / 1.9), ('painting', '5', 8.54e9, 1.15, 1 / 3.1), ('window', '3', 1.03e9, 1.27, 1 / 2.1), ('stairs', '3', 1.99e11, .91, 1 / 2.8)): a, b = (tell(p, '2026-12-31 10:42', x, c, d, l) for p in P[l, 0]); ok('%s, 31 Dec: as in 526, also the log' % n, a == b and a[0][0] == 0, (a, b))
    for he in 1, 0:
        g = []
        for t, l, x, c, d in (('15:57', '3', 1.51e9, 1.49, .087), ('16:14', '5', 2.4e10, 1.315, .107), ('16:14', '5', 3.3e10, 1.316, .104), ('16:27', '5', 1.1e10, .93, .058), ('16:27', '5', 4.96e10, 1.193, .070), ('16:28', '3', 2.15e9, 1.213, .0007), ('16:28', '3', 5.1e9, 1.21, .0007)): a, b = (tell(p, '2026-12-29 ' + t, x, c, d, l) for p in P[l, he]); g.append(a == b and a[0][0] >= 30)
        ok('his seven dusk photos of 29 Dec, %s: as in 526, also the log' % ('HDR+E' if he else 'normal'), all(g), g)
    ch, n, wrong = [], 0, []
    for t in (R / 'X96_515/test/scenes515.txt').read_text().split('\n'):
        t = t.split()
        if len(t) == 6:
            l = t[3]; x = float(t[1]) / f(l); w = int(datetime.datetime.strptime(t[0], '%Y%m%d_%H%M%S').replace(tzinfo=CET).timestamp() * 1000); (a, _), (b, _) = (tell(p, w, x, float(t[2]), float(t[5]), l) for p in P[l, 1]); n += 1; v, _ = want(noaa(w, *map(float, z[HOME])), x, float(t[2]), float(t[5]), l, 1); abs(b[0] - v) > .06 and wrong.append((t, b, v))
            if a != b: ch.append((t[0], t[3], t[4], '%.1e' % x, a, b))
    ok('%d looked at scenes at their hour: as the rule in Python says' % n, not wrong, wrong[:3]); ok('   changed: %s' % ('; '.join('%s %s mm %s: %s -> %s' % (c[0], {'3': 35, '5': 85, '9': 200}[c[1]], 'outside' if c[2] == 'out' else 'room', c[4], c[5]) for c in ch) or 'none'), [(c[0], c[4], c[5]) for c in ch if c[2] == 'out'] == [('20261225_092220', (35, -.3), (20, -.3)), ('20261225_092322', (35, -.3), (20, -.3))] and all(abs(c[4][0] - c[5][0]) < 1 for c in ch if c[2] != 'out'), len(ch))
    #    (those two: 9:22 in the morning, sun 15 degrees up, 200 lux in the middle of the picture: dusk's +35 of HDR+E where daylight has +20)
    g = []; big = 0
    for i in range(1500):
        l = rnd.choice('3459'); he = rnd.randrange(2); w = rnd.randrange(ms('2026-12-01 00:00'), ms('2027-12-01 00:00')); zn = rnd.choice((HOME, HOME, 'Europe/Berlin', 'America/New_York', 'Asia/Kolkata', 'Australia/Sydney', 'Europe/Oslo')); x = math.exp(rnd.uniform(math.log(1e7), math.log(6e11))); c = rnd.uniform(.45, 1.6); d = rnd.choice((.001, .05, .09, .12, .16, .3, 1.)); b, _ = tell(P[l, he][1], w, x, c, d, l, zn); x = int(x * f(l)) // 100 * 100 / f(l); h = noaa(w, *map(float, z[zn])); v, la = want(h, x, c, d, l, he)
        room = P[l, he][0].bias(x * f(l), .5, 1.)[1]; day = -.3 if l == '3' and he else 0; ev = room + (day - room) * la if room < day else room; g.append((abs(b[0] - v) < .12 and abs(b[1] - ev) < .012, (l, he, w, zn, x, c, d, h), b, (round(v, 2), round(ev, 3)))); big += h > 9 and outside(h, x) < .05
    ok('1500 times, places, lights, colours, distances by chance (%d rooms by day): brighter and EV offset as the rule in Python says' % big, all(i[0] for i in g), [i[1:] for i in g if not i[0]][:3])
    def same_(what, files=(), when='2026-12-31 10:44', zone=HOME, he=0, set_=None):
        g = []
        for n, l, x, c, d in ROOMS + (('dusk', '5', 4.96e10, 1.193, .07), ('day', '5', 1e8, 1.4, .001), ('lamp', '3', 2e10, .55, .1), ('dim', '3', 1.1e9, 1.4, .05)):
            p, r = cam(A, l, *[i for i in files if i != OFF], he=he), cam(B, l, *files, he=he); set_ and [set_(i) for i in (p, r)]; u, v = tell(p, when, x, c, d, l, zone), tell(r, when, x, c, d, l, zone); g.append(u[0] == v[0] and (u[1] == v[1] or [i for i in v[1] if 'as in 526' in i]))
        ok('%s: as in 526, also the log' % what, all(g), g)
    same_('switched off', (OFF,)); same_('dusk of 514 switched off', (DUSK,), when='2026-12-31 16:20'); same_('at night', when='2026-12-31 23:30'); same_('at sunset', when='2026-12-31 16:05'); same_('a time zone without a place', zone='GMT+01:00'); same_('a clock that was never set (1970, night)', when=1000)
    p = cam(B, '3', he=0); p.fail_ = 'no zone'; u = tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3'); v = tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3'); ok('an error on the way: as in 526, said once, never asked again', u[0] == v[0] == (30, 0) and sum('X96_527 rooms by day as in 526' in i for i in p.lines) == 1 and not p.crash, (u, v))
    p = cam(B, '3', DUSK, he=0); ok('dusk of 514 switched off by day: a room is a room, 0 and -0.3', tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3')[0] == (0, -.3)); p = cam(B, '3', PLAIN, he=0); ok('503 switched off: nothing at all', tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3')[0] == (0, -.3))
    p = cam(B, '3', he=0); p.p['X96MANUALNS'] = 'x'; ok('shutter by hand: nothing', tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3')[0][0] == 0); p = cam(B, '3', he=0); ok('the EV slider stays the user\'s', tell(p, '2026-12-31 10:44', *ROOMS[0][2:], '3', slider=.7)[0] == (16, -.3))
    # no jumps: along the light, along the day
    q = P['3', 0][1]; L = [math.exp(math.log(3e8) + i / 60 * math.log(100)) for i in range(61)]; s = [tell(q, '2026-12-31 10:44', x, 1.38, .08, '3')[0] for x in L]; ok('by day from bright to dark, no steps: at most %.1f of 255 and %.2f EV between two lights 8 %% apart' % (max(abs(u[0] - v[0]) for u, v in zip(s, s[1:])), max(abs(u[1] - v[1]) for u, v in zip(s, s[1:]))), max(abs(u[0] - v[0]) for u, v in zip(s, s[1:])) < 2.5 and max(abs(u[1] - v[1]) for u, v in zip(s, s[1:])) < .09, s)
    T = [ms('2026-12-31 14:00') + i * 300000 for i in range(37)]; s = [tell(q, t, 2e10, 1.38, .08, '3')[0] for t in T]; ok('a room in the afternoon, 14:00 to 17:00: +%.0f and %.1f, from %s on as dusk; at most %.1f of 255 in 5 minutes' % (*s[0], next((datetime.datetime.fromtimestamp(t / 1000, CET).strftime('%H:%M') for t, v in zip(T, s) if v[0] > 16.05), 'never'), max(abs(u[0] - v[0]) for u, v in zip(s, s[1:]))), s[0] == (16, -.3) and s[-1] == (30, 0) and max(abs(u[0] - v[0]) for u, v in zip(s, s[1:])) < 10, s)
    # ---- 4. the limit for the ground (X96Tap500) is for dusk only
    q = cam(B, '3', he=0); tell(q, '2026-12-31 10:44', *ROOMS[0][2:], '3'); u = b2f(q.static['LX96Corner502;->late:F']); tell(q, '2026-12-29 16:28', 2.15e9, 1.213, .0007, '3'); ok('room by day: no limit for the ground; dusk: as before', u == 0 and b2f(q.static['LX96Corner502;->late:F']) == 1, u)
    # ---- 5. whole photos
    A2, B2 = (clocked(M.phone(d, gc)) for d in d5)
    def shot(K, lens, he, mode, light, when): p = K(lens=lens, mode=mode); p.clock_ = ms(when); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A2, l, he, m, t, w), shot(B2, l, he, m, t, w)) for l in ('3', '5', '4') for he, t in ((0, None), (1, None), (0, 5370447)) for w in ('2026-12-31 10:44', '2026-12-31 19:00')]; ok('%s, 35, 85 and 14 mm, dark, HDR+E, bright; at 10:44 and 19:00: frame for frame as in 526' % name, all(g), g)
    print('all right' if not W.V.bad else '%d WRONG' % W.V.bad); sys.exit(W.V.bad)
