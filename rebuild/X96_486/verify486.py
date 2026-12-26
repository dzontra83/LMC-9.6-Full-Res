"""Host check for X96_486: verify485.py, and HDR+ Enhanced with 7 to 12 frames (few). Whole photos of 485: whole photos with a lamp through the compiled classes, in GCam's real order (as verify484.py): everything 484 was checked with, and what is new: photos for which GCam plans a dark frame itself, lit rooms.
Only X96Dark483.measure is played here (its own test: java/test/run486.sh).   python3 verify486.py SMALI470 SMALI486 GCAM_SMALI... [-only WORD]"""
import sys
from pathlib import Path
P484 = Path(__file__).resolve().parent.parent / 'X96_484'; sys.dont_write_bytecode = True
_y = (P484 / 'verify484.py').read_text().replace('P483 = Path(__file__)', 'P483 = Path(%r)' % str(P484 / 'verify484.py')); exec(compile(_y[:_y.index('\n_j = _w[')], 'verify484.py', 'exec'), globals())


class New(Real):
    """light = the viewfinder's (ns, ISO), instead of the dark room's; full = the regular frames of GCam's plan"""
    light = None
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'LX96Dark483;' and name == 'measure':
            ts = v[2]; q = {t: q for t, q in s.live}[ts]; n = [t for t, _ in s.live].index(ts); tet = s.keyms(q) * 1e6 * s.iso(q); o = v[0].f; f = o['et'] * o['iso'] / tet; part = [smalivm.b2d(x) if isinstance(x, int) else x for x in o['part'].a]; k = min(range(len(part)), key=lambda j: abs(math.log(f / part[j])))
            a = Arr('D', 6 + len(part)); a.a = [D(x) for x in [k, tet, 12.0 / f * s.wrong.get(n, 1), 400.0 + n % 2, f, 20.0] + [s.area if s.lamp > min(p, f) else 0 for p in part]]; s.seen.append((n, k)); return a
        if cls == 'Ljava/lang/Math;' and name in ('rint', 'floor'): x = smalivm.b2d(v[0]); return D(round(x) if name == 'rint' else math.floor(x))
        if cls.startswith('Ljava/util/') and name == 'toArray' and list(params) == ['[Ljava/lang/Object;']: a = Arr(v[1].t if hasattr(v[1], 't') else 'L', len(v[0].f['d'])); a.a = list(v[0].f['d']); return a
        if cls.startswith('Ljava/util/') and name == 'addAll' and list(params) == ['I', 'Ljava/util/Collection;']: d = v[0].f['d']; d[v[1]:v[1]] = list(v[2].f['d']); return int(bool(v[2].f['d']))
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def isa(s, x, t, cast): return True if t == 'Ljava/util/Map;' and 'Map;' in getattr(x, 'cls', '') else super().isa(x, t, cast)
    def reference(s, tet):
        lo, hi, want = (i2f(x) for x in s.st[:3]); low = tet / 1.1
        if not s.there or low < lo or low >= hi: return s.own
        s.st[3] = f2i(s.own); s.st[4] += 1; return max(want, s.own)


    def press(s, he, plan, **k): et, iso = plan[-1]; s.own = et * iso / 1e6 / 50.0 * s.range_ * 1.24 * .4; return super().press(he, plan, **k)            # GCam finds the room much too dark on the reference frame


import math
Lamp = New; _VF = VF; VF = lambda lens: now.light or _VF(lens)
class now: light = None


def room(p, r, want):
    """GCam measures the reference frame, then a viewfinder frame and the plan of the next photo; a brighter room than planned stays"""
    t = tets(p, r); tet = t[1] / 50.0; a = p.reference(tet); b = p.reference(.044); return ([] if abs(a / (p.plan_ * .9 if want else p.own) - 1) < 1e-4 else ['room %.1f, wanted %.1f' % (a, p.plan_ * .9 if want else p.own)]) + ([] if b == p.own else ['the viewfinder gets the brightness'])
def light(t, full): return [round(full / x, 2) for x in t]
def near(a, b): return len(a) == len(b) and all(abs(x / y - 1) < .035 for x, y in zip(a, b))
def mixed(lens, he, name, vf, pl, rng, kinds, level, ref, own):
    """first to third photo. pl: GCam's plan (its own dark frame first, if any), kinds: 1 / light of our dark frames, ref: of the reference"""
    o = []; now.light = vf; p = lamps(lens, he); p.lamp = level; p.range_ = rng; plan = pl[:1] * own + pl[1:] * (19 if he else 1) if own else pl[-1:] * (20 if he else 2); full = pl[-1][0] / 1e6 * pl[-1][1]
    try:
        for k in 1, 2, 3:
            r = p.press(he, plan); t = tets(p, r); n = 20 if he else 17; f = faults(p, r, n, he); f += ['library: ' + x for x in p.refusal] + ([] if p.forced == 1 else ['reference not forced']) + ([] if p.white == (ref > 1 or own) else ['white of the photo %s' % p.white])
            e = light(t, full); d = pl[0][0] / 1e6 * pl[0][1] if own else 0; mine = [x for x in e if not own or abs(full / d / x - 1) > .035]; want = sorted([x for x in kinds for _ in (0, 1)] + [1] * (n - own - 2 * len(kinds)), reverse=True)
            f += ([] if near(sorted(mine, reverse=True), want) else ['light of the frames 1/%s' % sorted(mine, reverse=True)]) + ([] if len(mine) == n - own else ["GCam's own dark frame is missing"]) + ([] if near([e[1]], [ref]) else ['reference 1/%s' % e[1]]) + (["GCam's own dark frame is not its first: 1/%s" % e] if own and he and not near([e[0]], [full / d]) else [])
            f += room(p, r, ref > 1); o.append(res('lens %s %s %s, lamp %.1f x white, photo %d: reference 1/%.1f of the light' % (lens, MODE(he), name, level, k, ref), f, line(r)))
            if k == 1: o += [(True, '       ' + x[:420]) for x in r['log'] if 'X96_483' in x or 'X96_484' in x or 'X96_485' in x] + [(True, '       GCam gets 1/%s' % ' '.join('%.3g' % x for x in e))]
            if k == 2: q = p.press(he, plan); t = tets(p, q); p.own = 1e6; x = p.reference(t[1] / 50.0); o += [] if x == 1e6 else [res('   a brighter room than planned', ['room %.1f' % x])]
    finally: now.light = None
    return o
def as484(lens, he, lit):
    """x96_dark485_off.txt: where GCam plans a dark frame itself 470's rule, in lit rooms nothing of ours: as without dark frames in every respect"""
    now.light = (19999998, 170) if lit else KITCHEN; w = []; pl = [(8000000, 71), (24039063, 50)] if lit else [(15982296, 492), (46975516, 392)]; pl = pl[:1] + pl[1:] * (19 if he else 1)
    try:
        for d in 0, 1: p = lamps(lens, he, off=('x96_dark485_off.txt',)); p.share = 4000 * d; p.press(he, pl); r = p.press(he, pl); w.append((p, r))
        (p0, a), (p1, b) = w; t0, t1 = [round(x) for x in tets(p0, a)], [round(x) for x in tets(p1, b)]; f = [] if p1.crash == p0.crash else ['crash']; f += ['light of the frames %s, before %s' % (t1, t0)] if t0 != t1 else []; f += ['%s %s, before %s' % (k, b[k], a[k]) for k in ('order', 'frames', 'late', 'none', 'first', 'last') if k in a and a[k] != b[k]]
        f += ['library: ' + x for x in p1.refusal if x not in p0.refusal] + (['forced %s' % p1.forced] if p1.forced is not None else []) + (['white'] if p1.white != p0.white else []) + (['frames held back'] if p1.seen else []) + (['a brightness was handed out'] if i2f(p1.st[1]) else [])
        return [res('lens %s %s, off file of 485, GCam plans a dark frame itself, %s: as in 482' % (lens, MODE(he), 'lit room' if lit else 'dark place'), f)]
    finally: now.light = None
def day(lens, he):
    """daylight: photo as without this class, also where GCam plans a dark frame"""
    now.light = (4999999, 250); w = []; pl = [(1600000, 50), (9600000, 50)]; pl = pl[:1] + pl[1:] * (19 if he else 1)
    try:
        for d in 0, 1: p = lamps(lens, he, off=() if d else ('x96_dark483_off.txt',)); p.share = 4000; p.press(he, pl); r = p.press(he, pl); w.append((p, r))
        (p0, a), (p1, b) = w; t0, t1 = [round(x) for x in tets(p0, a)], [round(x) for x in tets(p1, b)]; f = ['light of the frames %s, before %s' % (t1, t0)] if t0 != t1 else []; f += ['%s %s, before %s' % (k, b[k], a[k]) for k in ('order', 'frames', 'late', 'none', 'first', 'last') if k in a and a[k] != b[k]] + (['forced'] if p1.forced is not None else []) + (['white'] if p1.white != p0.white else []) + (['library touched'] if getattr(p1, 'tried', 0) else [])
        return [res('lens %s %s, daylight: as before, GCam\'s library not even touched' % (lens, MODE(he)), f)]
    finally: now.light = None
def turns485(lens, he):
    """dark place, GCam's own dark frame, lit room, daylight, dark place, one after the other in one app run: nothing of a photo stays for the next"""
    p = lamps(lens, he); f = []; D1 = [PLAN(lens)]; O = [(15982296, 492), (46975516, 392)]; L = [(8000000, 71), (24039063, 50)]; S = [(1600000, 50), (9600000, 50)]
    try:
        for k, (vf, pl, own, level, ref, white) in enumerate(((None, D1, 0, 6, 8, 1), (KITCHEN, O, 1, 6, 4, 1), ((19999998, 170), L, 1, 6, 2.4, 1), ((4999999, 250), S, 1, 6, 0, 0), (None, D1, 0, 6, 8, 1), ((19999998, 170), L, 1, .9, 1, 1), (KITCHEN, O, 1, .9, 1, 1), ((19999998, 170), L[1:], 0, .9, 1, 0), (None, D1, 0, .9, 1, 0), (KITCHEN, O, 1, 6, 4, 1))):
            now.light = vf; p.lamp = level; plan = pl[:1] + pl[1:] * (19 if he else 1) if own else pl * (20 if he else 2); r = p.press(he, plan); t = tets(p, r); e = light(t, pl[-1][0] / 1e6 * pl[-1][1]); g = faults(p, r, 20 if he else 17, he) + ['library: ' + x for x in p.refusal]
            if ref: g += ([] if near([e[1]], [ref]) else ['reference 1/%s' % e[1]]) + ([] if p.forced == 1 else ['not forced']) + room(p, r, ref > 1)
            else: g += ['forced'] if p.forced is not None else []
            g += [] if p.white == white else ['white %s' % p.white]; f += ['photo %d: %s' % (k + 1, x) for x in g]
        return [res('lens %s %s, ten photos in all kinds of light, one after the other' % (lens, MODE(he)), f)]
    finally: now.light = None
def lost485(lens, he, which):
    """GCam plans a dark frame itself; frames of the burst get lost (1 = its own)"""
    now.light = KITCHEN; O = [(15982296, 492), (46975516, 392)]; pl = O[:1] + O[1:] * (19 if he else 1); p = lamps(lens, he); p.press(he, pl); p.dropS = set(which); r = p.press(he, pl); p.dropS = set(); t = tets(p, r); e = light(t, 46.975516 * 392); f = faults(p, r, r['frames'], he, left=sum(x.f['open'] for x in p.simg)); f += ['library: ' + x for x in p.refusal] + ([] if near([e[1]], [4]) else ['reference 1/%s' % e[1]]) + ([] if r['frames'] >= (18 if he else 15) and not r['none'] else ['frames %d none %d' % (r['frames'], r['none'])])
    q = p.press(he, pl); e2 = light(tets(p, q), 46.975516 * 392); return [res('lens %s %s, GCam plans a dark frame, frame(s) %s lost: 1/%s' % (lens, MODE(he), which, ' '.join('%.3g' % x for x in e[:8])), f, line(r)), res('   the photo after it', faults(p, q, 20 if he else 17, he) + ([] if near([e2[1]], [4]) else ['reference 1/%s' % e2[1]]), setattr(now, 'light', None) or '')]


def few(lens, n, own, off=()):
    """HDR+ Enhanced with n frames: from 8 on two dark ones, 1/4; under 8, and under 12 with the off file, none"""
    now.light = KITCHEN if own else None; O = [(15982296, 492), (46975516, 392)]; pl = O[:1] + O[1:] * (n - 1) if own else [PLAN(lens)] * n; light1 = pl[-1][0] / 1e6 * pl[-1][1]
    try:
        p = lamps(lens, 1, off=off); f = []
        for k in 1, 2:
            r = p.press(1, pl); t = tets(p, r); e = light(t, light1); dark = [x for x in e if x > 1.3]; f += faults(p, r, n, 1) + ['library: ' + x for x in p.refusal]
            if n < 8 or off: f += ['forced'] if p.forced is not None and not own else []; f += ['dark frames %s' % dark] if not own and dark else []
            elif n < 12: f += ([] if near([e[1]], [4]) else ['reference 1/%s' % e[1]]) + ([] if len(dark) == 2 + own else ['dark %s' % dark]) + ([] if p.forced == 1 else ['not forced']) + room(p, r, True)
        return [res('lens %s HDR+E, %d frames%s%s: 1/%s' % (lens, n, ', GCam plans a dark frame' if own else '', ', off file' if off else '', ' '.join('%.3g' % x for x in e)), f, line(r))]
    finally: now.light = None


_j = _w[_w.index('\nJOBS = ['):_w.index('\nMAIN = True')]; exec(compile(_j, 'verify483.py', 'exec'), globals())                     # everything 483 and 484 were checked with
JOBS = [j for j in JOBS if j[0] not in (plan2, longplan, wrong)] + [(wrong, '3', h, *x) for h in (0, 1) for x in (({0: 8}, 8), ({0: 8, 1: 8}, 4), ({0: 1.2, 1: .85}, 8))] + [(refused, l, h) for l in '35' for h in (0, 1)] \
    + [(mixed, l, h, 'dark place, room / white 4.3', None, [PLAN(l)], 4.3, (4.19, 2.09), 6, 4.19, 0) for l in '3459' for h in (0, 1)] + [(mixed, l, h, 'dark place, room / white 9', None, [PLAN(l)], 9.0, (2.0,), 6, 2.0, 0) for l in '35' for h in (0, 1)]
KITCHEN = (29999993, 1500)                                                     # the viewfinder there
_O, _L, _M = [(15982296, 492), (46975516, 392)], [(8000000, 71), (24039063, 50)], [(8000000, 94), (33333333, 68)]
JOBS += [(mixed, l, h, 'GCam plans a dark frame', KITCHEN, _O, 2.6, (4, 2), *x, 1) for l in '3459' for h in (0, 1) for x in ((6, 4), (1.7, 2), (.9, 1))] + [(mixed, l, h, 'GCam plans a dark frame, room / white 4.2', KITCHEN, _O, 4.23, (3.43, 1.72), 6, 3.43, 1) for l in '35' for h in (0, 1)] \
    + [(mixed, l, h, 'lit room', (19999998, 170), _L, 3.77, (2.4,), *x, own) for l in '3459' for h in (0, 1) for own in (0, 1) for x in ((6, 2.4), (.9, 1))] + [(mixed, l, h, 'lit room', (19999998, 231), _M, 1.97, (3.98, 1.99), 6, 3.98, own) for l in '35' for h in (0, 1) for own in (0, 1)] \
    + [(few, l, n, own) for l in '35' for n in (7, 8, 9, 11) for own in (0, 1)] + [(few, '5', 8, own, ('x96_dark486_off.txt',)) for own in (0, 1)] \
    + [(as484, l, h, x) for l in '3459' for h in (0, 1) for x in (0, 1)] + [(day, l, h) for l in '3459' for h in (0, 1)] + [(turns485, l, h) for l in '3459' for h in (0, 1)] + [(lost485, l, h, w) for l in '35' for h in (0, 1) for w in ([1], [2], [2, 3], [6], [12])]
MAIN = True; exec(compile(_s[_s.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
