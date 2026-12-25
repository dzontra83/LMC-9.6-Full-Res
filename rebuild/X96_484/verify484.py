"""Host check for X96_484: whole photos with a lamp through the compiled classes, as verify483.py, but in the order in which GCam really works (ila.T): settings made, our hook, GCam writes "no choice" over it,
the photo gets its copy, the plan with its exposure measurement, burst, reference frame measured. The native part is played here as test/native484.py finds it in the real one.
python3 verify484.py SMALI470 SMALI484 GCAM_SMALI... [-only WORD]"""
import struct, sys
from pathlib import Path
P483 = Path(__file__).resolve().parent.parent / 'X96_483'; sys.dont_write_bytecode = True
_w = (P483 / 'verify483.py').read_text().replace('HERE = Path(__file__)', 'HERE = Path(%r)' % str(P483 / 'verify483.py')); exec(compile(_w[:_w.index('\nJOBS = [')], 'verify483.py', 'exec'), globals())
_lit = smalivm.VM.lit
def lit(x):
    try: return _lit(x)
    except ValueError: return smalivm.d2b(float(x))                                                       # a constant with a decimal point: new here
smalivm.VM.lit = staticmethod(lit)
f2i = lambda v: struct.unpack('<i', struct.pack('<f', v))[0]; i2f = lambda i: struct.unpack('<f', struct.pack('<i', i))[0]


class Real(Lamp):
    """range_ = room / white in GCam's plan, own = what it finds on the reference frame, answer = does its library take the changes"""
    range_, answer, own, there = 2.0, 1, 777.0, False
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3:
            w, at, x = v[0], v[1], v[-1]
            if w == 0x484: s.tried = getattr(s, 'tried', 0) + 1; assert at == 0x7100000000; s.there = s.answer > 0; return s.answer
            if w == 0x485: return s.st[at]
            if w == 0x486: s.st[at] = x; return x
            if w == 0x487: assert at == 0x5000 + 0x154; return s.mem
            raise Exception('d %x' % w)
        if cls == 'Lacquire;' and name == 'base469': return 0x7100000000
        if name == 'ShotParams_base_frame_override_index_set': s.mem = v[-1] if v[-1] >= 0 or not s.there else s.mem; return
        if cls == 'Ljava/lang/Float;' and name == 'intBitsToFloat': return v[0]                              # the model keeps floats as their bits
        if cls == 'Ljava/lang/Float;' and name in ('floatToRawIntBits', 'floatToIntBits'): return v[0]
        if cls == 'Ljava/lang/String;' and name == 'format': return v[1] % tuple(x if isinstance(x, str) else x.v for x in v[2].a)
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def measured(s, white, room):
        if s.there: n = s.st[5] & 3; s.st[5] += 1; s.st[8 + 4 * n:12 + 4 * n] = [f2i(white * 1.24), f2i(white), f2i(room * 1.24), f2i(room)]
    def press(s, he, plan, **k):
        s.he_ = he; s.seen = []; v = VF(s.lens); s.p.update({'X96VET': Box('Long', v[0]), 'X96VISO': Box('Integer', v[1])}); s.static['LX96Dark483;->at:J'] = s.clock(); s.static['LX96Dark483;->blown:I'] = s.share
        s.st = getattr(s, 'st', [0] * 32); s.mem = -1; p = Obj(SHOT, a=0x5000); et, iso = plan[-1]; white = et * iso / 1e6 / 50.0
        s.call('LX96Dark483;->base()V'); s.call('LX96Dark483;->shot(Ljava/lang/Object;)V', p); s.invoke('static', 'x', '', 'ShotParams_base_frame_override_index_set', (), 'V', [0x5000, p, -1]); copy = s.mem; s.call('LX96Dark483;->base()V')
        s.measured(white * .7, white * 9); s.measured(white, white * s.range_); s.plan_ = white * s.range_ * 1.24; r = s.photo(he=he, plan=plan, vf=v, **k)
        if s.st[24]: s.st[24] = 0; copy = -1 if copy == 1 else copy                                             # GCam comes to the reference frame
        s.forced = copy if copy >= 0 else None; return r
    def reference(s, tet):
        lo, hi, want = (i2f(x) for x in s.st[:3]); low = tet / 1.1
        if not s.there or low < lo or low >= hi: return s.own
        s.st[3] = f2i(s.own); s.st[4] += 1; return want


Lamp = Real
def room(p, r, want):
    """GCam measures the reference frame, then a viewfinder frame and the plan of the next photo"""
    t = tets(p, r); tet = t[1] / 50.0; a = p.reference(tet); b = p.reference(.044); return ([] if abs(a / (p.plan_ if want else p.own) - 1) < 1e-4 else ['room %.1f, wanted %.1f' % (a, p.plan_ if want else p.own)]) + ([] if b == p.own else ['the viewfinder gets the brightness'])
def lamp484(lens, he, level, rng, ref):
    """first to third photo: the reference is the frame that is needed and allowed, the room as planned"""
    o = []; pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he); p.lamp = level; p.range_ = rng
    for k in 1, 2, 3:
        r = p.press(he, pl); f, e = check(p, r, he, ref); f += room(p, r, ref > 1); f += [] if p.tried == 1 else ['library changed %d times' % p.tried]; o.append(res('lens %s %s lamp %.1f x white, room / white %.1f, photo %d: reference 1/%d of the light, room %s' % (lens, MODE(he), level, rng, k, ref, 'as planned' if ref > 1 else "GCam's"), f, line(r)))
        if k == 1: o += [(True, '       ' + x[:420]) for x in r['log'] if 'X96_483' in x or 'X96_484' in x]
    q = [x for x in p.lines if 'as bright as planned' in x]; o += [(True, '       ' + x[:200]) for x in q[-1:]]; return o + ([] if len(q) == (0 if ref == 1 else 2) else [res('   the lines about the room before', ['%d of them' % len(q)])])
def plan484(lens, he):
    """GCam plans a dark frame itself, or its plan is longer than this lens may take: photo as in 482 in every respect, GCam chooses the reference frame"""
    o = []
    for name, pl in (('GCam plans a dark frame itself', [(15982296, 492)] + [(46975516, 392)] * 19 if he else [(15982296, 492), (46975516, 392)]),) + ((('plan too long for this lens', [(66666667, 905)] * 2),) if lens in '49' and not he else ()):
        w = []
        for d in 0, 1: p = lamps(lens, he); p.share = 4000 * d; p.press(he, pl); r = p.press(he, pl); w.append((p, r))
        (p0, a), (p1, b) = w; t0, t1 = [round(x) for x in tets(p0, a)], [round(x) for x in tets(p1, b)]; f = [] if p1.crash == p0.crash else ['crash']; f += ['light of the frames %s, before %s' % (t1, t0)] if t0 != t1 else []; f += ['%s %s, before %s' % (k, b[k], a[k]) for k in ('order', 'frames', 'late', 'none', 'first', 'last') if k in a and a[k] != b[k]]
        f += ['library: ' + x for x in p1.refusal if x not in p0.refusal] + (['forced %s' % p1.forced] if p1.forced is not None else []) + (['white'] if p1.white != p0.white else []) + (['frames held back'] if p1.seen else []) + (['a brightness was handed out'] if i2f(p1.st[1]) else []); o.append(res('lens %s %s, %s: as in 482, GCam chooses' % (lens, MODE(he), name), f))
        p1.share = 4000; r = p1.press(he, [PLAN(lens)] * (20 if he else 2)); g, e = check(p1, r, he, 8); o.append(res('   the lamp photo after it', g + room(p1, r, True)))
    return o
def refused(lens, he):
    """GCam's library is not the expected one: every photo as in 482"""
    pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he); p.answer = -3; f = []
    for k in 1, 2: r = p.press(he, pl); f += faults(p, r, 20 if he else 17, he) + ['library: ' + x for x in p.refusal] + (['forced'] if p.forced else []) + (['light %s' % tets(p, r)] if len({round(x) for x in tets(p, r)}) != 1 else []) + (['white'] if p.white else [])
    return [res('lens %s %s, library refused: photos as in 482' % (lens, MODE(he)), f + ([] if p.tried == 1 else ['tried %d times' % p.tried]))]
def frames(he, mem, off, want):
    """HDR+ Enhanced, 20 frames set: how many GCam plans with this much free memory (MB)"""
    p = start(NEW, '3', 1, off=('x96_framecut263_off.txt',) if off else ()); k = 'Lacquire;->memv260()I'; old = p.invoke; p.invoke = lambda kind, cls, sig, name, params, ret, v: mem if cls == 'Lacquire;' and name == 'memv260' else old(kind, cls, sig, name, params, ret, v)
    n = p.call('Lacquire;->cap260(I)I', he); return [res('HDR+ Enhanced, %d frames set, %d MB free%s: %d frames' % (he, mem, ', off file' if off else '', n), [] if n == want else ['wanted %d' % want])]


_j = _w[_w.index('\nJOBS = ['):_w.index('\nMAIN = True')]; exec(compile(_j, 'verify483.py', 'exec'), globals())                     # everything 483 was checked with, now in GCam's order
JOBS = [j for j in JOBS if j[0] not in (plan2, longplan)] + [(plan484, l, h) for l in '3459' for h in (0, 1)]; JOBS += [(lamp484, l, h, *x) for l in '3459' for h in (0, 1) for x in ((6, 2.0, 8), (6, 4.3, 4), (6, 9.0, 2))] + [(lamp484, l, h, .9, 4.3, 1) for l in '35' for h in (0, 1)] + [(refused, l, h) for l in '35' for h in (0, 1)] \
    + [(frames, *x) for x in ((20, 4000, 0, 20), (20, 2900, 0, 20), (20, 2300, 0, 20), (20, 2219, 0, 19), (20, 1971, 0, 17), (20, 1500, 0, 12), (20, 900, 0, 8), (12, 2100, 0, 12), (30, 3200, 0, 30), (30, 2900, 0, 27), (20, 900, 1, 20), (20, -1, 0, 20), (6, 500, 0, 6))]
MAIN = True; exec(compile(_s[_s.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
