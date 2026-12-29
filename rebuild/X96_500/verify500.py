"""Host check for X96_500 on the phone model of ../X9U_016/verify016.py (its X300 Ultra side, whole photos through the compiled classes). Our calls come in GCam's order (ila.T): viewfinder frame noted, its gains asked for,
settings of the photo, exposure planned, burst, reference frame measured. The user's two dark photos of 27 Dec (faces on the television), and everything that must stay as in 499.
python3 verify500.py SMALI5_499 SMALI5_500 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3 as smali)"""
import math, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / 'X9U_016')); sys.dont_write_bytecode = True
import verify016
from verify016 import *
f2i = lambda x: struct.unpack('<i', struct.pack('<f', x))[0]; i2f = lambda x: struct.unpack('<f', struct.pack('<i', x))[0]; B2D = smalivm.b2d; D = lambda x: smalivm.d2b(float(x)); bad = 0
UNIT = {'3': 50, '4': 72, '5': 50, '9': 50}; NAME = {'3': '35 mm', '4': '14 mm', '5': '85 mm', '9': '200 mm'}; SHOT = 'Lcom/google/googlex/gcam/ShotParams;'; T = 'LX96Tap500;->'; OBJ = 'Ljava/lang/Object;'
jv = lambda x: getattr(x, 'v', x)


def ok(what, good, more=''):
    global bad; bad += not good; print('%-6s %s%s' % ('ok' if good else 'WRONG', what, more != '' and ': ' + str(more) or ''), flush=True); return good


def tap(d, gcam):
    V = vivo(d, gcam)

    class Q(V):
        dark = False                                     # our own area in the middle (X96V, 14 and 200 mm in the dark)
        tapped, locked, nface, slider, mode_, there, blown, lamp = False, False, 0, 0.0, 1, 1, 0, 6.0      # there: 1 GCam's library takes our changes, -1 it is another one; blown: in the viewfinder, of a million; lamp: x white of the regular frames
        def isa(s, x, t, cast):
            c = getattr(x, 'cls', '')
            if c == 'Lviewframe;': return t == 'Lpro;'
            if getattr(x, 'kind_', None): return t == x.kind_
            return super().isa(x, t, cast)
        def math(s, op, a, r):
            if op.startswith('rem-') and ('float' in op or 'double' in op):          # the simulator has no remainder of decimal numbers
                g, h = (smalivm.b2f, smalivm.f2b) if 'float' in op else (B2D, smalivm.d2b); x, y = (r[a[0]], r[a[1]]) if op.endswith('/2addr') else (r[a[1]], r[a[2]]); r[a[0]] = h(math.fmod(g(x), g(y))); return
            return super().math(op, a, r)
        def sget(s, ref): return Box('Boolean', 1) if ref == 'Ljava/lang/Boolean;->TRUE:Ljava/lang/Boolean;' else super().sget(ref)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            c = getattr(v[0], 'cls', '') if v else ''
            if c == 'Lviewframe;' and name == 'a': return v[0].f['keys'].get(v[1].f['msg'])
            if cls.endswith('MeteringRectangle;'): return v[0].f[{'getMeteringWeight': 'w', 'getWidth': 'b'}[name]]
            if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3:
                w, at, x = v[0], v[1], v[-1]
                if w == 0x484: return s.there
                if w == 0x487: return 1
                if w == 0x486: s.st[at] = x; return x
                if w == 0x485: return s.st[at]
                return 0
            if cls == 'Lacquire;' and name == 'base469': return 0x7100000000
            if cls == 'Lacquire;' and name == 'pres469' or name == 'ShotParams_base_frame_override_index_set': return
            if cls == 'LX96Dark483;' and name == 'measure':
                q = dict(s.live)[v[2]]; tet = s.keyms(q) * 1e6 * s.iso(q); o = v[0].f; f = o['et'] * o['iso'] / tet; part = [B2D(x) if isinstance(x, int) else x for x in o['part'].a]
                a = Arr('D', 6 + len(part)); a.a = [D(x) for x in [min(range(len(part)), key=lambda j: abs(math.log(f / part[j]))), tet, 12 / f, 400, f, 20] + [.003 if s.lamp > min(p, f) else 0 for p in part]]; return a
            if cls == 'Ljava/lang/Math;' and name in ('rint', 'floor'): x = B2D(v[0]); return D(round(x) if name == 'rint' else math.floor(x))
            if cls == 'Ljava/lang/Boolean;' and name == 'equals': return int(isinstance(v[1], Box) and bool(jv(v[1])) == bool(jv(v[0])))
            if cls.startswith('Ljava/util/') and name == 'toArray' and list(params) == ['[Ljava/lang/Object;']: a = Arr(v[1].t if hasattr(v[1], 't') else 'L', len(v[0].f['d'])); a.a = list(v[0].f['d']); return a
            if cls.startswith('Ljava/util/') and name == 'addAll' and list(params) == ['I', 'Ljava/util/Collection;']: d = v[0].f['d']; d[v[1]:v[1]] = list(v[2].f['d']); return int(bool(v[2].f['d']))
            if cls == 'Ljava/lang/String;' and name == 'format':
                x = [q if isinstance(q, str) else i2f(q.v) if getattr(q, 'cls', '') == 'Ljava/lang/Float;' and isinstance(q.v, int) else jv(q) for q in v[2].a]
                try: return v[1] % tuple(x)
                except TypeError: pass
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def android(s, c, name, params, ret, v, sig):
            if c == 'java/lang/Math' and name in ('min', 'max') and ret in 'FD': f, g = (smalivm.b2f, smalivm.f2b) if ret == 'F' else (B2D, smalivm.d2b); return g({'min': min, 'max': max}[name](f(v[0]), f(v[1])))
            return super().android(c, name, params, ret, v, sig)
        def frame(s, vf):
            """a viewfinder frame as GCam has it"""
            a = Arr('L', 1); a.a = [Obj('Landroid/hardware/camera2/params/MeteringRectangle;', w=122 if s.tapped else 1000 if s.dark else 0, b=374 if s.tapped else 1224 if s.dark else 0)]; a.kind_ = '[Landroid/hardware/camera2/params/MeteringRectangle;'
            f = Arr('L', s.nface); f.a = [Obj('Landroid/hardware/camera2/params/Face;') for _ in range(s.nface)]; f.kind_ = '[Landroid/hardware/camera2/params/Face;'
            return Obj('Lviewframe;', keys={'SENSOR_EXPOSURE_TIME': Box('Long', vf[0]), 'SENSOR_SENSITIVITY': Box('Integer', vf[1]), 'CONTROL_AE_REGIONS': a, 'STATISTICS_FACES': f if s.nface else None, 'CONTROL_AE_LOCK': Box('Boolean', int(s.locked))})
        def tell(s, name, *a): k = [k for k in s.m if k.startswith(T + name + '(')]; return s.call(k[0], *a) if k else None
        def view(s, vf): o = s.frame(vf); s.p.update({'X96VET': Box('Long', vf[0]), 'X96VISO': Box('Integer', vf[1])}); s.tell('look', o); s.tell('gain', o, s.arr('F', [f2i(vf[1] / UNIT[s.lens]), f2i(1.0)]), 0)
        def press(s, he, plan, vf, white, room, ev=-.3, **k):
            """white: final short, room: ideal long of GCam's plan (ms at gain 1), as in its report"""
            s.st = getattr(s, 'st', None) or [0] * 32; s.he_ = he; s.from_ = len(s.lines); s.view(vf); s.static['LX96Dark483;->at:J'] = s.call('LX96Dark483;->now()J'); s.static['LX96Dark483;->blown:I'] = s.blown; s.static['Lmod/what_now;->GetMode:I'] = s.mode_; p = Obj(SHOT, a=0x5000); sl = Box('Float', s.slider)
            s.call('LX96Dark483;->base()V'); s.tell('plan', sl)                # the viewfinder's own exposure run
            s.call('LX96Dark483;->shot(Ljava/lang/Object;)V', p); s.tell('shot'); s.call('LX96Dark483;->base()V'); s.tell('plan', sl); s.wide = [i2f(x) for x in s.st[:3]]
            n = s.st[5] & 3; s.st[5] += 1; f = 2 ** (ev + s.slider); s.st[8 + 4 * n:12 + 4 * n] = [f2i(x) for x in (white / f, white, room, room * f)]; s.pl = plan
            r = s.photo(he=he, plan=plan, vf=vf, **k); live = dict(s.live); s.tet = [s.keyms(live[ts]) * s.iso(live[ts]) / UNIT[s.lens] for m, ts, prw, g in r['got'] if ts in live]; return r
        def reference(s, own, tet=None):
            """GCam measured the room on the reference frame (native/ae485.c, base): own is what it found, back comes what it takes. The second frame it got is the reference"""
            lo, hi, want = (i2f(x) for x in s.st[:3]); low = (tet or s.tet[min(1, len(s.tet) - 1)]) / 1.1
            if not lo <= low < hi: return own
            s.st[3] = f2i(own); s.st[4] += 1; return max(want, own)
    return Q


def troubles(p, r, n): return ([] if r['frames'] == n else ['%d frames, not %d' % (r['frames'], n)]) + ['late'] * r['late'] + ['missing'] * r['none'] + list(p.faults) + ['library: ' + x for x in p.refusal] + [str(x) for x in p.crash] + [l[:160] for l in r['log'] if 'as before:' in l or ' EX ' in l or 'X96_500 frames' in l or 'not read' in l]
def same(a, b): return [a[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')] == [b[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')]


if __name__ == '__main__':
    a, b, gcam = sys.argv[1], sys.argv[2], sys.argv[3:]; A, B = tap(a, gcam), tap(b, gcam); near = lambda x, y: abs(x / y - 1) < .004
    # ---- 1. the user's photos of 27 Dec: viewfinder, GCam's plan and wishes from the log and the report; own: what GCam found on the reference frame
    for name, vf, plan, white, room, own, tapped, faces, blown, want in (
            ('20:04:37, tapped the tin, two faces on the television', (29999993, 886), [(15678806, 224)] * 2, 70.41, 160.34, 159.65, 1, 2, 16605, 531.6),
            ('19:55:53, tapped, faces on the television', (29999993, 497), [(8000000, 98), (13400000, 287)], 71.8, 88.4, 88.4, 1, 1, 13905, 298.2),
            ('20:04:37 if he had not tapped', (29999993, 429), [(15678806, 224)] * 2, 70.41, 160.34, 159.65, 0, 2, 16605, 218.8),
            ('20:03:29, tapped, no faces', (33333333, 629), [(9500000, 284), (24300000, 162)], 79.1, 399.4, 399.4, 1, 0, 1878, 419.3),
            ('20:00:57, no tap, no faces', (33333333, 475), [(11400000, 231), (30100000, 216)], 130.4, 623.7, 623.7, 0, 0, 1185, 623.7),
            ('20:06:47, no tap, no faces', (33333333, 333), [(27700000, 174)] * 2, 96.5, 525.4, 525.4, 0, 0, 26, 525.4)):
        for he in 0, 1:
            r = []
            for K in A, B: p = K(lens='3'); p.tapped, p.nface, p.blown = bool(tapped), faces, blown; x = p.press(he, plan if not he else plan[:1] * (len(set(plan)) - 1) + plan[-1:] * (20 if len(set(plan)) == 1 else 19), vf, white, room); r.append((p, x, p.reference(own)))
            (p, x, o), (q, y, n) = r; t = troubles(q, y, 20 if he else 17); ok('%s%s' % (name, ', HDR+E' if he else ''), not t and near(o, own) and near(n, want), '; '.join(t) or 'the room %.0f, was %.0f = %+.2f EV; reference frame %.1f (499: %.1f), frames 1/%s of the light' % (n, o, math.log2(n / o), q.tet[1], p.tet[1], ' 1/'.join('%.1f' % (max(q.tet) / z) for z in sorted(set(round(z, 3) for z in q.tet)))))
            if want == own and not tapped and not faces: ok('   frame for frame as 499', same(x, y) and p.tet == q.tet)
            q.view(vf); m = [l for l in q.lines[q.from_:] if 'X96_500' in l]; ok('   log', len(m) == (2 if tapped or faces else 0), ' | '.join(m))
    # ---- 2. everything else stays as in 499: made-up evenings and days, not tapped, no faces; and tapped where the rule must keep out
    import random; rnd = random.Random(500)
    def scene(lens): et = rnd.choice((5000000, 9999992, 16666667, 19999998, 29999993, 33333333, 40000000, 50000000)); iso = int(math.exp(rnd.uniform(math.log(UNIT[lens]), math.log(6400)))); tet = et / 1e6 * iso / UNIT[lens]; w = tet * 2 ** rnd.uniform(-3, .3); r = tet * 2 ** rnd.uniform(-1.5, 2); pe = rnd.choice((8000000, 16666667, 30000000, 47000000)); return (et, iso), [(pe, max(50, int(w * UNIT[lens] * 1e6 / pe)))] * 2, w, max(r, w)
    for lens in '3459':
        good = []; n = 6
        for i in range(n):
            vf, plan, w, r = scene(lens); he = i % 2; o = []; bl = rnd.choice((0, 100, 3000))
            for K in A, B: p = K(lens=lens); p.blown = bl; p.dark = lens in '49' and i % 3 < 2; p.locked = i % 4 < 3; x = p.press(he, plan * 10 if he else plan, vf, w, r); o.append((p, x, [round(z, 3) for z in p.tet], p.reference(r)))
            good.append(same(o[0][1], o[1][1]) and o[0][2] == o[1][2] and o[0][3] == o[1][3] and not any('X96_500' in l for l in o[1][0].lines if 'exact 308' not in l) and (o[0][0].st[:5] == o[1][0].st[:5]))
        ok('%s, %d evenings by chance, no tap, no faces, exposure locked by GCam or our dark mode or not: frame for frame as 499' % (NAME[lens], n), all(good), good)
    vf, plan, w, r = (29999993, 886), [(15678806, 224)] * 2, 70.41, 160.34; day = (4999999, 250), [(2000000, 60)] * 2, 2.4, 10.0
    for what, set_, sc in (('off file', lambda p: p.files.add('x96_tap500_off.txt'), None), ('daylight', lambda p: None, day), ('shutter set by hand', lambda p: p.p.update({'X96MANUALNS': Box('Long', 30000000)}), None), ('portrait mode', lambda p: setattr(p, 'mode_', 5), None), ("GCam's library is another one", lambda p: setattr(p, 'there', -1), None)):
        o = []; v_, pl, w_, r_ = sc or (vf, plan, w, r)
        for K in A, B: p = K(lens='3'); p.tapped, p.nface, p.blown = True, 2, 16605; set_(p); x = p.press(0, pl, v_, w_, r_); o.append((p, x, p.tet, p.reference(r_)))
        ok('tapped, %s: as 499' % what, same(o[0][1], o[1][1]) and o[0][2] == o[1][2] and o[0][3] == o[1][3] and o[1][0].static[T + 'floor:F'] == 0, 'room %.0f' % o[1][3])
    # ---- 3. locked, slider, other lenses
    for what, set_, want in (('long press: area and lock', lambda p: (setattr(p, 'tapped', True), setattr(p, 'locked', True)), 531.6), ('a tap in the dark, our lock still on', lambda p: (setattr(p, 'tapped', True), setattr(p, 'dark', True), setattr(p, 'locked', True)), 531.6), ('no tap, our area in the middle and a lock, faces', lambda p: (setattr(p, 'dark', True), setattr(p, 'locked', True)), 451.9), ('slider -1', lambda p: (setattr(p, 'tapped', True), setattr(p, 'slider', -1.0)), 1063.2), ('slider +0.7', lambda p: (setattr(p, 'tapped', True), setattr(p, 'slider', .7)), 531.6 / 2 ** .7)):
        p = B(lens='3'); p.nface = 2; set_(p); x = p.press(0, plan, vf, w, r); ok('%s: the room not under %.0f' % (what, want), near(p.reference(100.), want) and not troubles(p, x, 17), '%.1f, times the slider %.1f' % (p.reference(100.), p.reference(100.) * 2 ** p.slider))
    for lens in '3459':
        for n, k in (1, 1), (0, .85):
            p = B(lens=lens); p.tapped, p.nface = bool(n), 1; v_ = (29999993, 1500); x = p.press(0, [(30000000, 600)] * 2, v_, 18000 / UNIT[lens], 25000 / UNIT[lens]); want = 45000 / UNIT[lens] * k; ok('%s, %s: %.1f' % (NAME[lens], 'tapped' if n else 'a face, no tap', want), near(p.reference(1.), want) and near(p.reference(5000.), 5000) and not troubles(p, x, 17))
    # ---- 4. one photo only: the next one without a tap, the viewfinder in between, a photo still in work
    p = B(lens='3'); p.tapped, p.nface = True, 2; p.press(0, plan, vf, w, r); a1 = p.reference(100.); old = p.tet[1]; p.tapped, p.nface = False, 0; x = p.press(0, plan, vf, w, r); a2 = p.reference(100.); ok('tapped, then a photo without: the limit is gone', near(a1, 531.6) and a2 == 100 and not troubles(p, x, 17), (round(a1, 1), a2))
    p = B(lens='3'); p.press(0, plan, vf, w, r); p.tapped, p.nface = True, 2; before = list(p.st[:3]); p.view(vf); p.tell('plan', Box('Float', 0.0)); ok('tap without a photo: nothing is set', p.st[:3] == before and p.static[T + 'floor:F'] == 0)
    p = B(lens='3'); p.tapped, p.nface = True, 2; p.press(0, plan, vf, w, r); ok('an older photo with four times the light, still in work: left alone', p.reference(100., p.tet[1] * 4) == 100. and near(p.reference(100.), 531.6))
    ok('between planning and burst no frame can meet the limit', p.wide[1] == 0)
    p = B(lens='3'); p.tapped, p.nface = True, 2; p.press(0, plan, vf, w, r); t1 = p.tet[1]; x = p.press(0, plan, vf, w, r); ok('two tapped photos quickly one after the other, the first one measured last: both keep it', near(p.reference(100.), 531.6) and near(p.reference(100., t1), 531.6) and not troubles(p, x, 17))
    p = B(lens='3'); p.tapped, p.nface = True, 2; p.dropS = {3}; x = p.press(0, plan, vf, w, r); ok('a frame lost: the photo is complete, the limit holds', near(p.reference(100.), 531.6) and x['frames'] == 17, '%d frames' % x['frames'])
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
