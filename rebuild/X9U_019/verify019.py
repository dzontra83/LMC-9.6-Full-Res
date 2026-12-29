"""Host check for X9U_019 on the phone model of ../X9U_018/verify018.py: every lens frame for frame as in 018 but for the focus of the 3x / 10x burst; the brighter shadows (when, how much, what is written where); the session; the
new step on finished pictures; every off file.
python3 verify019.py SMALI5_018 SMALI5_019 GCAM_SMALI..."""
import random, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify018 as V
from verify018 import *
AF, TR = 'CONTROL_AF_MODE', 'CONTROL_AF_TRIGGER'; AE = 'Lcom/google/googlex/gcam/AeShotParams;'


def phone(d, gcam):
    Q = V.real(d, gcam)

    class K(Q):
        afmode = 4; trigger = 0; w = None; size = 0
        def submit(s, reqs, cb, h, rep=False):
            if not rep and len(reqs) >= 1: s.sent = getattr(s, 'sent', []) + [dict(q.f['keys']) for q in reqs]
            super().submit(reqs, cb, h, rep)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if name == 'AeShotParams_general_brightness_preference_set': s.w = (v[0], v[-1] if not isinstance(v[-1], int) else smalivm.b2f(v[-1])); return
            if name == 'createCaptureRequest': b = super().invoke(kind, cls, sig, name, params, ret, v); b.f['keys'].update({AF: Box('Integer', s.afmode), TR: Box('Integer', 0)}); return b
            if cls == 'LX96Lines019;' and name in ('start', 'step'): s.seen = getattr(s, 'seen', []) + [(name, list(v))]; return {'start': s.size}.get(name, 150 if v[0] == 1 else 1000)
            if cls == 'Ljava/lang/Thread;' and v and name == '<init>' and len(v) > 1 and getattr(v[1], 'cls', '') == 'LX96Lines019;': v[0].f['job'] = v[1]; return
            if cls == 'Ljava/lang/Thread;' and v and isinstance(v[0], Obj) and 'job' in v[0].f and name in ('start', 'join'): name == 'start' and s.call('LX96Lines019;->run()V', v[0].f['job']); return
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary': s.lib = v[0]; return
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def offset(s, he, light, slider=0.0):
            s.he_ = he; s.p.update({'X96VET': Box('Long', light // 100), 'X96VISO': Box('Integer', 100)})
            r = s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), Obj(AE, a=0x7000), Box('Float', slider)); return round(r.v - slider, 3)
        def bias(s, light, he=1, slider=0.0, a=0x7000):
            s.w = None; s.he_ = he; s.p.update({'X96VET': Box('Long', int(light) // 100), 'X96VISO': Box('Integer', 100)})
            s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), Obj(AE, a=a), Box('Float', slider)); return s.w
    return K


if __name__ == '__main__':
    A, B = phone(sys.argv[1], sys.argv[3:]), phone(sys.argv[2], sys.argv[3:]); val = lambda x: getattr(x, 'v', x)
    names = lambda s: {str(k.f['msg']) if hasattr(k, 'f') and 'msg' in k.f else str(k): val(v) for k, v in s.items()}
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K, off in (A, None), (B, None), (B, 'x9u_focus019_off.txt'):
                p = K(lens=lens); 
                if off: p.files.add(off)
                p.photo(he=he); p.sent = []; x = p.photo(he=he); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], troubles(p, x, 20 if he else 17), [names(q) for q in p.sent], [l for l in x['log'] if 'stays still' in l]))
            still = lambda q: [k for k in q if k.get('SENSOR_EXPOSURE_TIME')]; m = [sorted({str(k.get(AF)) for k in still(z[3])}) for z in r]
            ok('%s %s: frames, order, times as in 018, no fault' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0][:2] == r[1][:2] == r[2][:2] and not r[1][2] and not r[2][2], r[1][2] or '%d frames' % r[1][1][1])
            strip = lambda q: [{k: str(v) for k, v in z.items() if k != AF} for z in q]
            ok('   focus of the burst: 018 %s, 019 %s, off file %s; %d log line' % (*m, len(r[1][4])), m[0] == m[2] and (m[1] == m[0] if lens in '34' else m[1] in (['1'], ['0'])) and not r[2][4])
    # the rule itself
    for lens in '3459':
        for mode, trig, want in (4, 0, 1), (3, 0, 1), (4, None, 1), (1, 0, 1), (0, 0, 0), (4, 1, 4), (None, 0, None):
            p = B(lens=lens); p.photo(he=0); f = {}; cls = type('BB', (), {})
            class Bu(Obj): pass
            b = Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', keys={})
            K1 = lambda n: p.static.get('Landroid/hardware/camera2/CaptureRequest;->%s:Landroid/hardware/camera2/CaptureRequest$Key;' % n) or n
            b.f['keys'] = {AF: Box('Integer', mode)} if mode is not None else {}
            if trig is not None: b.f['keys'][TR] = Box('Integer', trig)
            p.call('LX96Phone;->focus(Landroid/hardware/camera2/CaptureRequest$Builder;)V', b); got = val(b.f['keys'].get(AF)); w = want if lens in '59' else mode
            if got != w: ok('%s focus rule %s %s' % (NAME[lens], mode, trig), False, got)
    ok('focus rule: only 3x and 10x, only from continuous focus, never with a trigger, never from a distance set by hand', not V.bad)
    # brightness
    for lens, k in ('3', 1), ('4', 1.5), ('5', 1.5), ('9', 3):
        p = B(lens=lens); p.photo(he=0); L = [1e6, 3.8e7, 3.9e8 * k, 6e8 * k, 7.99e8 * k, 8.1e8 * k, 1e10, 1e11, 1e12]; g = [p.bias(l) for l in L]; h = [x and round(x[1], 2) for x in g]
        ok('%s: shadows by the light' % NAME[lens], h[:3] == [20, 20, 20] and abs(h[3] - 10) < .1 and 0 < h[4] < .1 and h[5:] == [None] * 4 and all(x is None or x[0] == 0x7000 + 8 for x in g), h)
        z = B(lens=lens); z.files.add('x9u_shade019_off.txt'); z.photo(he=0); ok('   off file', z.bias(3e7) is None); p.p['X96MANUALNS'] = 'x'; ok('   shutter by hand: left alone', p.bias(3e7) is None); del p.p['X96MANUALNS']
        q = A(lens=lens); q.photo(he=0); ok('   EV offsets as in 018', all(p.offset(he, l, s) == q.offset(he, l, s) for he in (0, 1) for l in (int(3e7), int(6e8), int(1e10), int(3e11)) for s in (0.0, 1.0)))
    # session
    p = B(lens='3'); p.photo(he=0); t = 'LX96Phone;->type(I)I'; a = p.call(t, 0), p.call(t, 1); z = B(lens='3'); z.files.add('x9u_ses019_off.txt'); z.photo(he=0); ok('session kind 0 -> %d, 1 -> %d, with the off file %d' % (*a, z.call(t, 0)), a == (32777, 1) and z.call(t, 0) == 0)
    # finished picture
    def rg(d): t = (Path(d) / 'acquire.smali').read_text().split('.method public static rg(')[1].split('.end method')[0]; return [l.strip() for l in t.split('\n') if l.strip()]
    o, n = rg(sys.argv[1]), rg(sys.argv[2]); c = 'invoke-static/range {v3 .. v10}, LX96Lines019;->go(JIIIIII)V'; i = n.index(c); f = [l for l in n[:i] if l.startswith('invoke-static/range {v3 .. v10}')]
    ok('rg: one call more, right before the last log line, same first pixel and sizes as the steps before it', [x for x in n if x != c] == o and n[i + 1].startswith('invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos') and len(f) > 0, ' / '.join(f))
    go = 'LX96Lines019;->go(JIIIIII)V'; arg = (0x7000, 8192, 6144, 3, 24576, 1); p.seen = []; p.call(go, *arg, 3); s = [(n, v[-2:]) if n == 'step' else n for n, v in p.seen]
    ok('lines: library %s, steps' % p.lib, p.lib == 'x96lines019' and s[0] == 'start' and sorted(map(str, s[1:3])) == sorted(map(str, [('step', [0, 0]), ('step', [0, 1])])) and s[3] == ('step', [1, 0]) and sorted(map(str, s[4:])) == sorted(map(str, [('step', [2, 0]), ('step', [2, 1])])), p.lines[-1])
    ok('   first pixel and sizes', list(p.seen[0][1])[:1] == [0x7000] and [x for x in p.seen[0][1] if x is not None][-5:] == [8192, 6144, 3, 24576, 1], p.seen[0][1])
    for what, x, c, f in ('12 MP', (0x7000, 4096, 3072, 3, 12288, 1), 3, None), ('four colours', arg, 4, None), ('off file', arg, 3, 'x9u_lines019_off.txt'): z = B(lens='4'); z.files |= {f} if f else set(); z.photo(he=0); z.seen = []; z.call(go, *x, c); ok('   %s: nothing' % what, not z.seen)
    p.size = 1; p.seen = []; p.call(go, *arg, 3); ok('   unknown kind of picture: nothing', len(p.seen) == 1, p.lines[-1])
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
