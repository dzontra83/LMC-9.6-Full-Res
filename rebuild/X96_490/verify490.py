"""Host check for X96_490 with the phone of verify486.py: whole photos while something moves in front of the lens, frames that our own filter gives back. Only X96Move490.scene and lies are played here (their own test: java/test/run490.sh).
python3 verify490.py SMALI470 SMALI490 GCAM_SMALI... [-only WORD]      (smali of classes5 with the stand-ins, as for verify486.py)"""
import sys
from pathlib import Path
P486 = Path(__file__).resolve().parent.parent / 'X96_486'; sys.dont_write_bytecode = True
_v = (P486 / 'verify486.py').read_text(); _a = "Path(__file__).resolve().parent.parent / 'X96_484'"; assert _v.count(_a) == 1; exec(compile(_v[:_v.index('\n_j = _w[')].replace(_a, 'Path(%r)' % str(P486.parent / 'X96_484')), 'verify486.py', 'exec'), globals())
B2D, OLDNEW = smalivm.b2d, New


class Move(New):
    scene, lie, counters = None, False, None
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'LX96Move490;' and name == 'scene': a = Arr('F', 4); a.a = [f2i(x) for x in s.scene or (-1, 0, 0, 0)]; return a
        if cls == 'LX96Move490;' and name == 'lies': return int(s.lie)
        if cls == 'Ljava/lang/Math;' and name == 'ceil': return D(math.ceil(B2D(v[0])))
        if cls == 'Ljava/lang/Math;' and name == 'round' and params[0] == 'D': return math.floor(B2D(v[0]) + .5)
        if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3 and v[0] in (0x490, 0x491, 0x492):
            if s.counters is None: return -99 if v[0] == 0x490 else 0
            if v[0] == 0x490: return 1
            if v[0] == 0x492: s.counters[v[1]] = v[-1]
            return s.counters[v[1]]
        if cls == 'Ljava/lang/String;' and name == 'format':
            x = [q if isinstance(q, str) else i2f(q.v) if getattr(q, 'cls', '') == 'Ljava/lang/Float;' else q.v for q in v[2].a]
            try: return v[1] % tuple(x)
            except TypeError: pass
        return super().invoke(kind, cls, sig, name, params, ret, v)


Lamp = New = Move
MOVES, SLOW, TV, STILL, NO = (1, .5, .05, 1), (1, .1, .05, 1), (1, .5, .1, 0), (0, 0, 0, 0), (-1, 0, 0, 0)
def rule(e, i, a, lies, top, blink=1e7):
    """X96Move490.choose, written down once more"""
    if a[0] > 0:
        want = max(3e6 / max(a[1], .01), e / (3.4 if a[3] else 1.7), blink)
        if not a[3]: top = min(top, 800)
        for k in range(1, 40):
            if k * blink < want - .15 * blink: continue
            if k * blink > .8 * e: break
            if e * i / (k * blink) <= top * 1.02: return k * blink
    if a[0] == 0 and i > 400 and e >= 28e6:
        x = math.floor(min(1e8 if lies else 5e7, e * i / 400, e * (2 if lies else 1.6)) / blink + .02) * blink
        if x >= 1.2 * e: return x
    return e


def shots(p, r): live = {t: q for t, q in p.live}; return [(round(p.keyms(live[ts]) * 1e6), p.iso(live[ts])) for m, ts, prw, g in r['got']]
def follows(lens, he, name, vf, pl, own, level):
    """the same photo with every kind of scene: the regular frames get the shutter of the rule, all frames keep their light, order and number, the reference frame is of the same kind"""
    o = []; now.light = vf; top = 3200 if lens in '59' else 1600; plan = pl[:1] * own + pl[own:] * (19 if own and he else 20 if he else 1 if own else 2)
    try:
        base = None
        for what, scene, lies, off in (('not known', NO, 0, ()), ('moves fast', MOVES, 0, ()), ('moves slowly', SLOW, 0, ()), ('television', TV, 0, ()), ('still', STILL, 0, ()), ('still, phone lies', STILL, 1, ()), ('moves fast, off file', MOVES, 0, ('x96_motion490_off.txt',))):
            p = lamps(lens, he, off=off); p.lamp = level; p.scene, p.lie = scene, lies; p.press(he, plan); p.advance(1000); r = p.press(he, plan); s = shots(p, r); t = tets(p, r); n = 20 if he else 17; f = faults(p, r, n, he) + ['library: ' + x for x in p.refusal]
            full = max(t); reg = [x for x, y in zip(s, t) if y > .97 * full]; e = light(t, full)
            if base is None: base = (reg[0], e, p.forced, full, p.white); f += [] if len(set(reg)) == 1 else ['regular frames differ %s' % sorted(set(reg))]
            want = base[0][0] if off or lens == '9' and scene == STILL and not lies else rule(*base[0], scene, lies, top)          # the 200 mm by hand is left alone
            f += ([] if all(abs(x[0] - want) < 2 for x in reg) else ['shutter %s, wanted %.1f ms' % (sorted({x[0] / 1e6 for x in reg}), want / 1e6)]) + ([] if all(abs(x[0] * x[1] / 1e6 / base[3] - 1) < .012 for x in reg) else ['light of the regular frames changed']) + ([] if max(x[1] for x in s) <= top * 1.02 + 1 or want == base[0][0] else ['ISO %d' % max(x[1] for x in s)])
            f += ([] if p.forced == base[2] and p.white == base[4] else ['reference frame or white differ']) + ([] if min(x[0] for x in s) >= min(1e7, base[0][0]) * .98 or want == base[0][0] or own else ['a frame of %.1f ms' % (min(x[0] for x in s) / 1e6)])
            same = sorted(round(x, 1) for x in e) == sorted(round(x, 1) for x in base[1]); o.append(res('lens %s %s, %s, %s: %.1f ms ISO %d%s%s' % (lens, MODE(he), name, what, reg[0][0] / 1e6, reg[0][1], '' if want == base[0][0] else '  (%.1f ms ISO %d)' % (base[0][0] / 1e6, base[0][1]), '' if same else ', dark frames 1/%s, before 1/%s' % (sorted({round(x, 1) for x in e if x > 1.2}), sorted({round(x, 1) for x in base[1] if x > 1.2}))), f))
            if what == 'moves fast' and want != base[0][0]: o += [(True, '       ' + x[:260]) for x in r['log'] if 'X96_490' in x]
    finally: now.light = None
    return o


def back(lens, he, ours):
    """GCam gives the frame of its last still back right after it got it. Let go by our own filter: nothing happens; not by us: as in 472, its own stills from the next photo on"""
    p = lamps(lens, he); p.counters = [0] * 32; own = lambda x: any('its stills get our frames' in l for l in x['log']); shot = Obj(SHOT, a=0x5000)
    p.call('LX96Sharp490;->shot(Ljava/lang/Object;)V', shot); p.photo(he=he); p.call('LX96Sharp490;->shot(Ljava/lang/Object;)V', shot); r = p.photo(he=he, quiet=5)
    if ours: p.counters[1] += 2
    [p.call('LX96Hold;->gone(J)V', t) for m, t, prw, g in r['got']]; p.advance(1000); p.call('LX96Sharp490;->shot(Ljava/lang/Object;)V', shot); q = p.photo(he=he); said = [x for x in p.lines if 'X96_472 GCam gave our frames back' in x]
    f = ([] if p.counters[0] == 1 else ['filter not on']) + ([] if own(r) else ['first photo not native']) + ([] if bool(said) != bool(ours) and own(q) == bool(ours) else ['said %d, next photo native %s' % (len(said), own(q))]) + (faults(p, q, 20 if he else 17, he) if ours else [])
    return [res('lens %s %s, last frames given back at once by %s: %s' % (lens, MODE(he), 'our own filter' if ours else 'GCam', 'no alarm, next photo as usual' if ours else "GCam's own stills from then on"), f)]


KITCHEN = (29999993, 1500); _K, _L = [(15982296, 492), (46975516, 392)], [(8000000, 71), (33333333, 120)]
JOBS = [(follows, l, h, *x) for l in '3459' for h in (0, 1) for x in (('dark place', None, [PLAN(l)], 0, 6), ('lit room', (19999998, 250), [(33333333, 180)], 0, .9), ('lit room with a lamp', (19999998, 250), [(33333333, 180)], 0, 6), ('GCam plans a dark frame', KITCHEN, _K, 1, 6))] + [(back, l, h, w) for l in '35' for h in (0, 1) for w in (0, 1)]
MAIN = True; exec(compile(_s[_s.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
