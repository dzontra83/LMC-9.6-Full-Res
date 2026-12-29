"""Host check for X9U_018 on the phone model of ../X9U_016/verify016.py, with what the OPPO's camera really does: the 50 MP frames of 14 and 230 mm end at ISO 1588 / 1602, the rest is only in
CONTROL_POST_RAW_SENSITIVITY_BOOST (as in GCam's reports of DB's photos, 27 Dec). DB's four night photos, all lenses against 017, random plans, what GCam is told, EV offsets, dark frames for lamps, off file.
python3 verify018.py SMALI5_017 SMALI5_018 GCAM_SMALI...      (java Asm d classes5.dex DIR; GCAM_SMALI = classes2, classes, classes3 as smali)"""
import math, os, random, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / 'X9U_016')); sys.dont_write_bytecode = True
import verify016
from verify016 import *
END = {'2': 99999, '3': 1588, '4': 99999, '5': 1602}                        # highest ISO of the RAW in 50 MP
VEND = {'2': 6400, '3': 3000, '4': 6400, '5': 8800}                         # and in the viewfinder: 14 and 230 mm from GCam's two measurements of the same place (x 2.1 at 6400, x 1.8 at 16000); 23 and 70 mm made up, worse than they are
OFF = 'x9u_realiso018_off.txt'; BOOST = 'CONTROL_POST_RAW_SENSITIVITY_BOOST'; SENS = {'2': 40.06, '3': 23.80, '4': 19.58, '5': 8.16}; NAME = {'3': '1x', '4': '14 mm', '5': '3x', '9': '10x'}; SHOT = 'Lcom/google/googlex/gcam/ShotParams;'
f2i = lambda x: struct.unpack('<i', struct.pack('<f', x))[0]; i2f = lambda x: struct.unpack('<f', struct.pack('<i', x))[0]; D = lambda x: smalivm.d2b(float(x)); bad = 0


def ok(what, good, more=''):
    global bad; bad += not good; print('%-6s %s%s' % ('ok' if good else 'WRONG', what, more and ': ' + str(more)), flush=True); return good


def real(d, gcam):
    O = oppo(d, gcam)

    class Q(O):
        st = None                                                           # GCam's library with our changes (483 to 486): its exposure plan and what we tell it; None: library left alone
        silent = False                                                      # the phone says nothing about the brightening of its viewfinder
        lamp = 6.0                                                          # light of a lamp in units of the regular frames' white
        def __init__(s, *a, **k): super().__init__(*a, **k); s.static['Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I'] = 100
        def plan(s, l, vf):
            """the shutter was pressed: our code notes the viewfinder frame GCam plans on (apply "ISO")"""
            super().plan(l, vf); s.vfiso = vf[1]; k = 'LX96Phone;->look(Ljava/lang/Object;)V'
            if k in s.m: s.call(k, Obj('Lviewframe;', CONTROL_POST_RAW_SENSITIVITY_BOOST=Box('Integer', 100 if s.silent else max(100, int(100 * vf[1] / VEND[s.real]))), SENSOR_SENSITIVITY=Box('Integer', vf[1])))
        def isa(s, x, t, cast): return True if getattr(x, 'cls', '') == 'Lviewframe;' and t == 'Lpro;' else super().isa(x, t, cast)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if v and getattr(v[0], 'cls', '') == 'Lviewframe;' and name == 'a': return v[0].f[v[1].f['msg']]
            if cls == 'Lacquire;' and name == 'pres469': return                                 # 469's switch in GCam's library, tested on its own
            if s.st is not None:
                if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3:
                    w, at, x = v[0], v[1], v[-1]
                    if w == 0x486: s.st[at] = x
                    return 1 if w in (0x484, 0x487) else s.st[at] if w in (0x485, 0x486) else 0
                if cls == 'Lacquire;' and name == 'base469': return 0x7100000000
                if name == 'ShotParams_base_frame_override_index_set': return
                if cls == 'LX96Dark483;' and name == 'measure':
                    q = dict(s.live)[v[2]]; tet = s.keyms(q) * 1e6 * min(s.iso(q), 10 ** 9); o = v[0].f; f = o['et'] * o['iso'] / tet; part = [smalivm.b2d(x) if isinstance(x, int) else x for x in o['part'].a]
                    a = Arr('D', 6 + len(part)); a.a = [D(x) for x in [min(range(len(part)), key=lambda j: abs(math.log(f / part[j]))), tet, 12 / f, 400, f, 20] + [.003 if s.lamp > min(p, f) else 0 for p in part]]; return a
                if cls == 'Ljava/lang/Math;' and name in ('rint', 'floor'): x = smalivm.b2d(v[0]); return D(round(x) if name == 'rint' else math.floor(x))
                if cls.startswith('Ljava/util/') and name == 'toArray' and list(params) == ['[Ljava/lang/Object;']: a = Arr(v[1].t if hasattr(v[1], 't') else 'L', len(v[0].f['d'])); a.a = list(v[0].f['d']); return a
                if cls.startswith('Ljava/util/') and name == 'addAll' and list(params) == ['I', 'Ljava/util/Collection;']: d = v[0].f['d']; d[v[1]:v[1]] = list(v[2].f['d']); return int(bool(v[2].f['d']))
            if cls == 'Ljava/lang/String;' and name == 'format':
                x = [q if isinstance(q, str) else i2f(q.v) if getattr(q, 'cls', '') == 'Ljava/lang/Float;' else q.v for q in v[2].a]
                try: return v[1] % tuple(x)
                except TypeError: pass
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def android(s, c, name, params, ret, v, sig):
            if c in ('android/hardware/camera2/CaptureResult', 'android/hardware/camera2/TotalCaptureResult') and name == 'get' and v[1].f['msg'] == BOOST:
                f = v[0].f; return Box('Integer', 100 if s.silent and f['kind'] != 'S' else max(100, int(100 * f['iso'] / (END if f['kind'] == 'S' else VEND)[s.real])))
            if c == 'java/lang/Math' and name in ('min', 'max') and ret in 'FD': f, g = (smalivm.b2f, smalivm.f2b) if ret == 'F' else (smalivm.b2d, smalivm.d2b); return g({'min': min, 'max': max}[name](f(v[0]), f(v[1])))          # the model compares the bits
            if c == 'java/lang/Math' and name == 'round': return math.floor((smalivm.b2f if params[0] == 'F' else smalivm.b2d)(v[0]) + .5)
            if name == 'clone' and isinstance(v[0], Arr): a = Arr('F', len(v[0].a)); a.a = list(v[0].a); return a
            return super().android(c, name, params, ret, v, sig)
        def tell(s, m, iso=None):
            """GCam asks for the gains of a frame, as it does on the phone: LMC writes down its ISO, then our last word. -> gain as told, ISO for the noise"""
            s.static['Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I'] = iso = iso or s.rd(m, 'SENSOR_SENSITIVITY').v
            g = s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), m, s.arr('F', [smalivm.f2b(iso / 100), smalivm.f2b(1.0)])); return smalivm.b2f(g.a[0]) * smalivm.b2f(g.a[1]), s.static['Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I']
        def frames(s, r):
            """per frame that GCam got: shutter (ms), ISO asked for, light in its RAW, light GCam is told (ms x gain), ISO for the noise"""
            live = dict(s.live); o = []
            for m, ts, prw, g in r['got']:
                if ts not in live: continue
                q = live[ts]; e, i = s.keyms(q), s.iso(q); told, noise = s.tell(m); o.append((round(e, 1), i, e * min(i, END[s.real]) / 100, s.rd(m, 'SENSOR_EXPOSURE_TIME').v / 1e6 * told, noise))
            return o
        def press(s, he, plan, vf, white=None, room=None, blown=1390):
            """a photo with 483's part of GCam: its exposure plan (white, room), so many places blown in the viewfinder"""
            s.st = s.st or [0] * 32; s.he_ = he; s.p.update({'X96VET': Box('Long', vf[0]), 'X96VISO': Box('Integer', vf[1])}); s.static['LX96Dark483;->at:J'] = s.call('LX96Dark483;->now()J'); s.static['LX96Dark483;->blown:I'] = blown; p = Obj(SHOT, a=0x5000)
            s.call('LX96Dark483;->shot(Ljava/lang/Object;)V', p); s.call('LX96Dark483;->base()V'); n = s.st[5] & 3; s.st[5] += 1; s.st[8 + 4 * n:12 + 4 * n] = [f2i(x) for x in (white, white, room, room)]; return s.photo(he=he, plan=plan, vf=vf)
        def offset(s, he, light, slider=0.0):
            """EV offset GCam gets for its next photo, the slider's own part taken out"""
            s.he_ = he; s.p.update({'X96VET': Box('Long', light // 100), 'X96VISO': Box('Integer', 100)})
            r = s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), Obj('Lcom/google/googlex/gcam/AeShotParams;'), Box('Float', slider)); return round(r.v - slider, 3)
    return Q


def troubles(p, r, n): return ([] if r['frames'] == n else ['%d frames, not %d' % (r['frames'], n)]) + ['late'] * r['late'] + ['missing'] * r['none'] + list(p.faults) + ['library: ' + x for x in p.refusal] + [str(x) for x in p.crash] + [l for l in r['log'] if 'gain as shown' in l or ' EX ' in l]
def text(z): return ' '.join('%g ms ISO %d, told %.2f x the light it has' % (q[0], q[1], q[3] / q[2]) for q in sorted(set(z)))
def final(lens, light, et, ideal, ev): return min(ideal * 2 ** ev, et * 102, light * 26.5) * SENS[REAL[lens]]


if __name__ == '__main__':
    a, b, gcam = sys.argv[1], sys.argv[2], sys.argv[3:]; A, B = real(a, gcam), real(b, gcam); rnd = random.Random(int(os.environ.get('SEED', 18))); only = sys.argv[sys.argv.index('-only') + 1] if '-only' in sys.argv else ''; gcam = [x for x in gcam if x != '-only' and x != only]
    # ---- 1. DB's four photos of 27 Dec, 22:33 to 22:34; ideal = GCam's wish for the room without its limit, from its report
    if only in '1':
        for name, lens, vf, plan, ideal in (('1x', '3', (69998770, 9052), [(100000000, 2559)] * 20, 8687), ('3x', '5', (33489229, 10900), [(100000000, 1206)] * 20, 12436), ('14 mm', '4', (69976674, 6400), [(160000000, 5669)] * 20, 11118), ('10x', '9', (69996599, 16000), [(330000000, 4322)] * 15, 18416)):
            r = []
            for K in A, B: p = K(lens=lens); x = p.photo(he=1, plan=plan, vf=vf); r.append((p, x, p.frames(x), troubles(p, x, len(plan)), [l for l in x['log'] if 'X9U_018' in l]))
            (p, _, f, e, _), (q, _, g, h, log) = r; print('  %-6s 017: %s\n  %-6s 018: %s' % (name, text(f), '', text(g))); ok(name + ': complete, no fault', not e and not h, e + h); ok(name + ': GCam is told what is there', all(abs(x[3] / x[2] - 1) < .012 for x in g)); [print('         ' + l[:200]) for l in log[:3]]
            if lens in '35': ok(name + ': as in 017', f == g and not log)
            else: ok(name + ': as much light in the RAW as in 017, or more', g[0][2] >= f[0][2] * .985 and g[0][1] <= 1600, '%.2f EV' % math.log2(g[0][2] / f[0][2]))
            n = [min(ideal * 2 ** ev, x[0] * 102, x[3] * 26.5) * SENS[REAL[lens]] * x[2] / x[3] for x, ev in ((f[0], p.offset(1, vf[0] * vf[1])), (g[0], q.offset(1, vf[0] * vf[1])))] if lens in '35' else \
                [min(min(ideal * f[0][3] / f[0][2], 33966) * 2 ** p.offset(1, vf[0] * vf[1]), f[0][0] * 102, f[0][3] * 26.5) * SENS[REAL[lens]] * f[0][2] / f[0][3], min(ideal * 2 ** q.offset(1, vf[0] * vf[1]), g[0][0] * 102, g[0][3] * 26.5) * SENS[REAL[lens]]]
            ok(name + ': brightness of the photo (final long TET x sensitivity)', 135000 < n[1] < 156000, '017 %d, 018 %d = %+.2f EV; EV offset %s, before %s' % (*n, math.log2(n[1] / n[0]), q.offset(1, vf[0] * vf[1]), p.offset(1, vf[0] * vf[1])))
    # ---- 2. every lens, both modes, a room in the afternoon: nothing changes
    if only in '2':
        for lens in '3459':
            for he in 0, 1:
                r = []
                for K in A, B: p = K(lens=lens); p.photo(he=he); x = p.photo(he=he); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], troubles(p, x, 20 if he else 17)))
                ok('%s %s, light as in the afternoon: frame for frame as in 017' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0] == r[1] and not r[1][2], text(r[1][0]) + ' ' + str(r[1][2] or ''))
    # ---- 3. evenings and nights by chance
    if only in '3':
        for lens in os.environ.get('LENS', '3459'):
            for he in 0, 1:
                worst, more, wrong, told, lit, n = 1.0, 0.0, [], 0.0, 0, 26 if lens in '49' else 8
                for k in range(n):
                    vf = (rnd.choice((10000000, 16666667, 19999998, 30000000, 33489229, 50000000, 69998770)), int(math.exp(rnd.uniform(math.log(200), math.log(6400 if lens == '4' else 16000))))); light = vf[0] * vf[1] * 2 ** rnd.uniform(-2.5, .5)
                    et = rnd.choice((8000000, 16666667, 33333333, 66666667, 100000000, 160000000, 330000000)); iso = max(50, min(12800, int(light / et))); plan = [(et, iso)] * (rnd.choice((15, 20)) if he else 2); r = []
                    if k % 3 == 2: d = rnd.uniform(2, 9); plan[0] = (max(1000000, int(et / d)), iso) if rnd.random() < .5 else (et, max(50, int(iso / d)))          # GCam plans a dark frame itself
                    for K in A, B: p = K(lens=lens); x = p.photo(he=he, plan=plan, vf=vf); r.append((p.frames(x), troubles(p, x, len(plan) if he else 17)))
                    (f, e), (g, h) = r; w = '%s %s viewfinder %s plan %s: 017 %s | 018 %s' % (NAME[lens], he, vf, sorted(set(plan)), text(f), text(g))
                    if e or h or len(f) != len(g): wrong.append((w, e, h)); continue
                    t = max(abs(x[3] / x[2] - 1) for x in g); told = max(told, t); q = min(y[2] / x[2] for x, y in zip(f, g)); worst = min(worst, q); more = max(more, max(y[2] / x[2] for x, y in zip(f, g))); lit += f != g
                    plan_ = max(a_ * min(b_, 10 ** 9) for a_, b_ in plan) / 1e8; top_ = max(x[2] for x in g)
                    if t > .015 or q < .97 and not .97 < top_ / plan_ < 1.03 and top_ < plan_ or lens in '49' and max(x[1] for x in g) > 1600 or lens in '35' and f != g or max(x[0] for x in g) > 200.1 or any(abs(x[4] / x[1] * x[2] / x[2] - 1) > .02 for x in g if x[1] <= 1580): wrong.append(w)
                ok('%s %s, %d evenings by chance' % (NAME[lens], 'HDR+E' if he else 'normal', n), not wrong, '%d changed; told within %.1f %% of the RAW; its light %.2f to %.1f times that of 017' % (lit, told * 100, worst, more)); [print('         ', x) for x in wrong[:4]]
    # ---- 4. EV offsets
    if only in '4':
        L = [int(10 ** (9.2 + .1 * k)) for k in range(30)]
        for lens in '3459':
            for he in 0, 1:
                p, q, z = A(lens=lens), B(lens=lens), B(lens=lens); z.files.add(OFF); g = []
                for sl in 0.0, -1.0, 1.0:
                    for l in L:
                        a, b, c = p.offset(he, l, sl), q.offset(he, l, sl), z.offset(he, l, sl); x = min(1, max(0, (math.log10(l * .594) - 11 - .30103 * sl) / math.log10(2.2))); o = min(a, 0)
                        if lens == '4': want = a - .4 * x
                        elif lens == '9': e = min(1, max(0, (math.log10(l) - .30103 * sl - 11) / .30103)); want = b if e > 0 else a
                        else: want = a
                        if abs(b - want) > .011 or c != a or lens == '9' and not -.31 <= b <= 0: g.append((sl, l, a, b, c, want))
                ok('%s %s: EV offset by the light of the viewfinder; off file: as in 017' % (NAME[lens], 'HDR+E' if he else 'normal'), not g, g[:3] or ' '.join('%.0e %g%s' % (l, q.offset(he, l), '' if q.offset(he, l) == p.offset(he, l) else ' (%g)' % p.offset(he, l)) for l in (10 ** 9, 10 ** 10, 5 * 10 ** 10, 10 ** 11, 2 * 10 ** 11, 3 * 10 ** 11, 45 * 10 ** 10, 11 * 10 ** 11)))
    # ---- 5. the frames of the viewfinder, on which GCam plans
    if only in '5':
        for lens, iso in ('3', 9052), ('5', 10900), ('4', 6400), ('4', 1500), ('9', 16000), ('9', 5000):
            for K, name in (A, '017'), (B, '018'), (B, '018, phone tells nothing'):
                p = K(lens=lens); p.silent = 'nothing' in name; p.photo(vf=(33300000, iso)); p.advance(1500); m = [x for x in p.ring if p.done(x[0])][-1]; r = p.j('pir', 'd()Lpro;', m[0]); told, noise = p.tell(r, iso); want = min(iso, 3200 if p.silent and lens == '4' else VEND[REAL[lens]]) if name != '017' and lens in '49' and iso > VEND[REAL[lens]] * 1.04 else iso
                ok('%s %s, viewfinder at ISO %d: GCam is told %d, noise as at %d' % (name, NAME[lens], iso, told * 100, noise), abs(told * 100 / want - 1) < .012 and abs(noise / want - 1) < .012)
    # ---- 6. a lamp in the picture: 483's dark frames
    if only in '6':
        for lens, vf, plan, white, room in (('9', (69996599, 16000), [(330000000, 4322)] * 15, 14264.7 / 1.8, 33786.0 / 1.8), ('9', (69996599, 16000), [(330000000, 4322)] * 15, 14264.7, 33786.0), ('4', (69976674, 6400), [(160000000, 2662)] * 20, 4259., 7843.), ('4', (69976674, 6400), [(160000000, 5669)] * 20, 9071.6, 16706.), ('4', (33333333, 1800), [(66666667, 850)] * 20, 566.7, 1900.), ('9', (33333333, 4000), [(66666667, 1400)] * 20, 933., 2500.), ('3', (69998770, 9052), [(100000000, 2559)] * 20, 2559.7, 3920.1), ('5', (33489229, 10900), [(100000000, 1206)] * 20, 1206.3, 7705.9)):
            for he in 1, 0:
                r = []; pl = plan if he else [(t_, min(12800, int(min(plan[0][0] * plan[0][1], 1.8 * vf[0] * min(vf[1], VEND[REAL[lens]])) / t_))) for t_ in (46975516 if lens == '4' else 66666667,)] * 2          # over twice the viewfinder's light the plan is not taken, as before
                for K in A, B: p = K(lens=lens); p.press(he, pl, vf, white, room); x = p.press(he, pl, vf, white, room); r.append((p.frames(x), troubles(p, x, len(pl) if he else 17), [l[l.index('X96_483'):] for l in x['log'] if 'X96_483 blown' in l or 'no dark' in l]))
                (f, e, _), (g, h, log) = r; full = max(x[2] for x in g); kinds = sorted({round(full / x[2], 1) for x in g}, reverse=True); t = max(abs(x[3] / x[2] - 1) for x in g); old = sorted({round(max(x[2] for x in f) / x[2], 1) for x in f}, reverse=True)
                good = not h and t < .015 and (lens in '35' and f == g or lens in '49' and max(x[1] for x in g) <= 1600 and len(kinds) > 1 and kinds[0] >= 1.9); ok('%s %s, viewfinder %d ms ISO %d, lamp: frames with 1/%s of the light (017: 1/%s)' % (NAME[lens], 'HDR+E' if he else 'normal', vf[0] / 1e6, vf[1], ' 1/'.join('%g' % x for x in kinds), ' 1/'.join('%g' % x for x in old)), good, h or ''); [print('         ' + l[:330]) for l in log[:1] if lens in '49']
    # ---- 7. off file
    if only in '7':
        for lens in '3459':
            for he, vf, plan in (1, (69996599, 16000 if lens != '4' else 6400), [(330000000, 4322)] * 15), (0, (69996599, 16000 if lens != '4' else 6400), [(100000000, 3000)] * 2), (0, (33333333, 5000), [(33333333, 3000)] * 2):
                r = []
                for K in A, B:
                    p = K(lens=lens)
                    if K is B: p.files.add(OFF)
                    x = p.photo(he=he, plan=plan, vf=vf); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], [l for l in x['log'] if 'X9U_018 ' in l and 'OPPO' not in l]))
                ok('%s %s, %s: as in 017, frame for frame' % (NAME[lens], 'HDR+E' if he else 'normal', OFF), r[0] == r[1] and not r[1][2], r[1][2] or text(r[1][0]))
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
