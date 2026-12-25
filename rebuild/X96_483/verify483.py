"""Host check for X96_483: whole photos with a lamp through the compiled classes (phone model of 471 / 472, GCam's library rules included). Only X96Dark483.measure is played here (its own test: java/test/run483.sh).
python3 verify483.py SMALI470 SMALI483 GCAM_SMALI... [-only WORD]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; P472 = HERE.parent / 'X96_472'; sys.path.insert(0, str(P472)); sys.dont_write_bytecode = True
_v = (P472 / 'verify472.py').read_text().replace('Path(__file__)', 'Path(%r)' % str(P472 / 'verify472.py')); exec(compile(_v[:_v.index('\nJOBS = [')], 'verify472.py', 'exec'), globals())
import smalivm
PLAN = lambda lens: (66666667, 905) if lens in '35' else (46975516, 1284)                        # as GCam plans it in a dark room; the other two lenses take a plan up to 50 ms
VF = lambda lens: (29999993, 3997) if lens in '35' else (29999994, 1879)                         # the viewfinder there
D = lambda x: smalivm.d2b(float(x)); SHOT = 'Lcom/google/googlex/gcam/ShotParams;'


class Lamp:
    """mixed into the phone: lamp = its light in units of the regular frames' white, area = its share of the picture; wrong = {number of the frame: light it really had / light its data say}"""
    lamp, area, wrong, forced, share = 6.0, .003, {}, None, 4000
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'LX96Dark483;' and name == 'measure':
            ts = v[2]; q = {t: q for t, q in s.live}[ts]; n = [t for t, _ in s.live].index(ts); tet = s.keyms(q) * 1e6 * s.iso(q); o = v[0].f; f = o['et'] * o['iso'] / tet if o['dark'] else 1.0; part = 8 if f > 5.7 else 4 if f > 2.8 else 2 if f > 1.4 else 1
            a = Arr('D', 8); a.a = [D(x) for x in (part, tet, 12.0 / f * s.wrong.get(n, 1), 100.0 + n % 2, s.area if s.lamp > 1 else 0, s.area if s.lamp > 2 else 0, s.area if s.lamp > 4 else 0, f)]; s.seen.append((n, part)); return a
        if cls == 'Lcom/google/googlex/gcam/GcamModuleJNI;' and name == 'ShotParams_base_frame_override_index_set': s.forced = v[-1]; return
        if cls == 'Ljava/lang/String;' and name == 'format': return v[1] % tuple(x.v for x in v[2].a)
        if cls.startswith('Ljava/util/') and name == 'add' and list(params) == ['I', 'Ljava/lang/Object;']: v[0].f['d'].insert(v[1], v[2]); return              # some Java calls the model did not know
        if cls.startswith('Ljava/util/') and name == 'set' and list(params) == ['I', 'Ljava/lang/Object;']: d = v[0].f['d']; x, d[v[1]] = d[v[1]], v[2]; return x
        if cls == 'Ljava/util/ArrayList;' and name == 'contains': return int(any(x is v[1] for x in v[0].f['d']))
        if name in ('append', 'valueOf') and v and getattr(v[-1], 'cls', '') == 'Ljava/lang/StringBuilder;':
            if name == 'valueOf': return v[0].f['d']
            v[0].f['d'] += v[1].f['d']; return v[0]
        if cls == 'Lacquire;' and name == 'pres469': s.white = 1 if s.p.get('X96HL469') else 0; return
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def press(s, he, plan, **k):
        """GCam's settings for the photo (ila.T: M, then y), then the photo"""
        s.he_ = he; s.seen, s.forced = [], None; v = VF(s.lens); s.p.update({'X96VET': Box('Long', v[0]), 'X96VISO': Box('Integer', v[1])}); s.static['LX96Dark483;->at:J'] = s.clock(); s.static['LX96Dark483;->blown:I'] = s.share
        s.call('LX96Dark483;->shot(Ljava/lang/Object;)V', Obj(SHOT, a=1)); s.call('LX96Dark483;->base()V'); return s.photo(he=he, plan=plan, vf=v, **k)
    def clock(s): return s.call('LX96Dark483;->now()J')


def lamps(lens, he=0, **k):
    p = start(NEW, lens, he, **k); p.__class__ = type('LampPhone', (Lamp, p.__class__), {}); p.white = 0; [p.call(k) for k in p.m if k.startswith('LX96Dark483;-><clinit>')]; return p
def tets(p, r): live = {t: q for t, q in p.live}; return [p.keyms(live[ts]) * p.iso(live[ts]) for m, ts, prw, g in r['got']]
def check(p, r, he, ref, n=None, mixed=True, white=None):
    plan = PLAN(p.lens); n = n or (20 if he else 17); f = faults(p, r, n, he); f += ['library: ' + x for x in p.refusal]; t = tets(p, r); full = plan[0] / 1e6 * plan[1]; e = [round(full / x) if x < .9 * full else round(full / x, 2) for x in t]; e = [round(x) if abs(x - round(x)) < .021 else x for x in e]
    if p.forced != 1: f.append('reference not forced')
    if len(e) > 1 and e[1] != ref: f.append('reference 1/%s, wanted 1/%s (%s)' % (e[1], ref, e))
    if mixed and sorted(e, reverse=True)[:7] != [8, 8, 4, 4, 2, 2, 1]: f.append('light of the frames %s' % e)
    if p.white != ((ref > 1) if white is None else white): f.append('white of the photo %s' % p.white)
    return f, e
def lamp(lens, he, level, ref):
    """first to third photo; the regular frames as planned"""
    o = []; pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he); p.lamp = level
    for k in 1, 2, 3:
        r = p.press(he, pl); f, e = check(p, r, he, ref); o.append(res('lens %s %s lamp %.1f x white, photo %d: reference 1/%d of the light' % (lens, MODE(he), level, k, ref), f, line(r)))
    if k == 3: o.append((True, '       GCam gets 1/%s' % ' '.join(map(str, e)))); o += [(True, '       ' + x[:330]) for x in r['log'] if 'X96_483' in x]
    return o
def lost483(lens, he, which):
    p = lamps(lens, he); pl = [PLAN(lens)] * (20 if he else 2); p.press(he, pl); p.dropS = set(which); r = p.press(he, pl); p.dropS = set(); f, e = check(p, r, he, 8 if len(set(which) & {1, 2}) < 2 else 4 if 0 else 8, mixed=True); a = [res('lens %s %s, frame(s) %s lost' % (lens, MODE(he), which), f, line(r) + ' 1/%s' % e)]
    r = p.press(he, pl); f, e = check(p, r, he, 8); return a + [res('   the photo after it', f)]
def wrong(lens, he, w, ref):
    p = lamps(lens, he); pl = [PLAN(lens)] * (20 if he else 2); p.wrong = w; r = p.press(he, pl); f, e = check(p, r, he, ref); return [res('lens %s %s, light of frame(s) %s not as their data say: reference 1/%d' % (lens, MODE(he), w, ref), f)]
def stall483(lens, he, k):
    """the burst stops after k - 1 frames: GCam must not wait longer than without dark frames, the next photo is fine"""
    pl = [PLAN(lens)] * (20 if he else 2); w = []
    for d in 0, 1:
        p = lamps(lens, he); p.share = 4000 * d; p.press(he, pl); p.muteS = k; r = p.press(he, pl); p.muteS = 0; q = p.press(he, pl); w.append((p, r, q))
    (p0, a, a2), (p1, b, b2) = w; f = ['crash %s' % p1.crash[:1]] if p1.crash else []; f += ['GCam waits longer: %d, without %d' % (b['end'], a['end'])] if b['end'] > a['end'] + 2500 else []; f += ['fewer frames %d, without %d' % (b['frames'], a['frames'])] if b['frames'] < a['frames'] else []; g, e = check(p1, b2, he, 8); return [res('lens %s %s, no 50 MP frame from number %d on (%d frames, ready %d; without dark frames %d, %d)' % (lens, MODE(he), k, b['frames'], b['end'], a['frames'], a['end']), f), res('   the photo after it', g)]
def plan2(lens, he):
    """GCam plans a dark frame itself: burst as in 482, only the reference is ours"""
    pl = [(15982296, 492)] + [(46975516, 392)] * 19 if he else [(15982296, 492), (46975516, 392)]; w = []
    for d in 0, 1: p = lamps(lens, he); p.share = 4000 * d; p.press(he, pl); r = p.press(he, pl); w.append((p, r))
    (p0, a), (p1, b) = w; f = [] if p1.crash == p0.crash else ['crash']; t0, t1 = [round(x) for x in tets(p0, a)], [round(x) for x in tets(p1, b)]; f += ['light of the frames %s, before %s' % (t1, t0)] if sorted(t0) != sorted(t1) or (t0.index(min(t0)) != t1.index(min(t1)) and min(t0) != max(t0)) else []
    f += ['%s %s, before %s' % (k, b[k], a[k]) for k in ('order', 'frames', 'late', 'none') if a[k] != b[k]] + [x for x in faults(p1, b, b['frames'], he, own=False, left=sum(x.f['open'] for x in p0.simg)) if x not in faults(p0, a, a['frames'], he, own=False, left=sum(x.f['open'] for x in p0.simg))]; f += ['library: ' + x for x in p1.refusal if x not in p0.refusal]
    n = t1; return [res('lens %s %s, GCam plans a dark frame itself: as before, reference 1/%.1f (forced %s)' % (lens, MODE(he), max(t1) / t1[1], p1.forced), f + ([] if p1.forced == 1 else ['not forced']))]
def quick(lens, he, gap):
    """the next photo while the first one's frames are still held back / come in"""
    pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he); p.press(he, pl); r = p.press(he, pl, quiet=gap); q = p.press(he, pl); f, e = check(p, q, he, 8); return [res('lens %s %s, next photo %d ms after the one before: fine' % (lens, MODE(he), gap), f)]
def turns(lens, he):
    """lamp, no lamp, small lamp, something blown but not brighter than the white, lamp again: white and reference belong to the photo, nothing stays behind"""
    pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he); o = []; f = []
    for k, (share, level, ref) in enumerate(((4000, 6, 8), (100, 6, 0), (4000, 1.5, 2), (4000, .9, 1), (4000, 6, 8), (100, 6, 0))):
        p.share, p.lamp = share, level; r = p.press(he, pl)
        if ref: g, e = check(p, r, he, ref)
        else: g = faults(p, r, 20 if he else 17, he) + (['forced'] if p.forced else []) + ([] if len({round(x) for x in tets(p, r)}) == 1 else ['light %s' % tets(p, r)]) + (['white of the photo before'] if p.white else [])
        f += ['photo %d: %s' % (k + 1, x) for x in g]
    return [res('lens %s %s, six photos in turn with and without a lamp' % (lens, MODE(he)), f)]
def off(lens, he, name):
    pl = [PLAN(lens)] * (20 if he else 2); p = lamps(lens, he, off=('x96_dark483_off.txt',)) if name == 'off file' else lamps(lens, he)
    if name == 'nothing blown': p.share = 100
    r = p.press(he, pl); f = faults(p, r, 20 if he else 17, he); f += ['library: ' + x for x in p.refusal] + (['forced'] if p.forced else []) + (['light %s' % tets(p, r)] if len({round(x) for x in tets(p, r)}) != 1 else []); return [res('lens %s %s, %s: photo as in 482' % (lens, MODE(he), name), f)]

def longplan(lens, he):
    """GCam's plan is longer than the lens may take (174's rule keeps the viewfinder's light): no dark frames, photo complete"""
    pl = [(66666667, 905)] * (20 if he else 2); p = lamps(lens, he); p.press(he, pl); r = p.press(he, pl); f = faults(p, r, 20 if he else 17, he); f += (['library: ' + x for x in p.refusal]) + ([] if len({round(x) for x in tets(p, r)}) == 1 else ['light %s' % tets(p, r)]) + ([] if p.forced == 1 and not p.white else ['reference %s white %s' % (p.forced, p.white)])
    return [res('lens %s %s, plan too long for this lens: photo with regular frames, complete' % (lens, MODE(he)), f)]


JOBS = [(lamp, l, h, *x) for l in '3459' for h in (0, 1) for x in ((6, 8), (3, 4))] + [(lamp, l, h, *x) for l in '35' for h in (0, 1) for x in ((1.5, 2), (.9, 1))] + [(lost483, l, h, w) for l in '35' for h in (0, 1) for w in ([1], [2, 3], [5], [9], [16])] \
    + [(wrong, '3', h, *x) for h in (0, 1) for x in (({0: 8}, 8), ({0: 8, 1: 8}, 1), ({0: 1.2, 1: .85}, 8))] + [(stall483, l, h, k) for l in '35' for h in (0, 1) for k in (3, 6, 9, 14)] + [(plan2, l, h) for l in '35' for h in (0, 1)] + [(longplan, l, 0) for l in '49'] + [(quick, l, h, g) for l in '35' for h in (0, 1) for g in (5, 400, 1500)] \
    + [(turns, l, h) for l in '35' for h in (0, 1)] + [(off, l, h, n) for l in '35' for h in (0, 1) for n in ('off file', 'nothing blown')]
MAIN = True; exec(compile(_s[_s.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
