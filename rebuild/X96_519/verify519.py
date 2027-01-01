"""Host check for X96_519 on the phone model of ../X96_516/verify516.py: the compiled classes. Everything without faces, indoors, after a tap, in HDR+ Enhanced or switched off: call for call as in 518. People outdoors by day: the light of the frames.
The haze step with the library built for this machine (test/native519.py runs the ARM code): when it runs, in which order, what stays.
python3 verify519.py SMALI5_518 SMALI5_519 GCAM_SMALI... [photo.jpg ..]"""
import ctypes as C, subprocess, struct, sys, tempfile
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
from smalivm import Box, JThrow, Obj
import numpy as np
ok = V5.ok; FACE, HAZE = 'x96_dayface519_off.txt', 'x96_haze519_off.txt'; ph = [x for x in sys.argv[3:] if x.endswith('.jpg')]; gc = [x for x in sys.argv[3:] if not x.endswith('.jpg') and x[0] != '-']
MODES = (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')); ns = lambda ms: round(ms * 1e6)


if __name__ == '__main__':
    A, B = (phone(d, gc) for d in sys.argv[1:3])
    # ---- 1. as before
    def shot(K, lens, he, mode, **k): p = K(lens=lens, mode=mode, **k); r = p.photo(he=he); return p, r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in () if '-short' in sys.argv else MODES:
        for lens in '3459':
            g = []
            for he in 0, 1: (_, x, a, e), (_, y, b, f) = shot(A, lens, he, m), shot(B, lens, he, m); g.append(same(x, y) and a == b and e == f and x['frames'] == y['frames'] > 0)
            ok('%s %s, normal and HDR+E, in the evening: as in 518, %d frames' % (name, NAME[lens], y['frames']), all(g), g)
    def take(K, lens='5', mode='3', vf=5.573516, dark=.928919, plan=1.915445, faces=0, he=0, tapped=False, rb=1.34, files=(), iso=50, get=1):
        """one photo: viewfinder, GCam's dark frame (0: none) and its regular frames in ms at ISO 50"""
        p = K(lens=lens, mode=mode, files=files); p.nface, p.rb, p.tapped, p.blown, p.mode_ = faces, rb, tapped, 0, get; one = (ns(plan * 50 / iso), iso); pl = ([(ns(dark), 50)] if dark else []) + [one] * (1 if not he else 19)
        x = p.press(he, pl, (ns(vf), 50), 1., 17.); return p, x, [(round(p.keyms(q) * 1e6), p.iso(q)) for _, q in p.live], p.faults + p.crash
    def pair(**k): (p, x, a, e), (q, y, b, f) = take(A, **k), take(B, **k); return same(x, y) and a == b and e == f == [] and y['frames'] > 0, q, a, b, y
    line = lambda p, what='X96_519': [l for l in p.lines[p.from_:] if what in l and 'exact 308' not in l]
    TODAY = {'11:37:16': dict(vf=5.979325, dark=.996554, plan=9.28), '11:37:40': dict(vf=6.149165, dark=1.02486, plan=9.6), '11:38:11 (35 mm)': dict(lens='3', vf=1.356136, dark=.226022, plan=1.729645), '12:05:31': dict(vf=20.99998, dark=3.499997, plan=20.97751), '12:05:51': dict(vf=14.599988, dark=2.433331, plan=21.361019)}
    for t, k in TODAY.items(): g, q, a, b, y = pair(**k); ok('30 Dec %s, no faces: as in 518, %d frames, %.2f ms ISO %d' % (t, y['frames'], b[-1][0] / 1e6, b[-1][1]), g and not line(q), (a[:3], b[:3], line(q)))
    # ---- 2. people outdoors by day
    light = lambda f: f[0] * f[1] / 5e7
    def people(want, what, **k):
        k = {'faces': 1, **k}; (p, x, a, e), (q, y, b, f) = take(A, **k), take(B, **k); dark = k.get('dark', .928919); d = [i for i in range(len(b)) if abs(light(b[i]) / dark - 1) < .02] if dark else []
        others = [light(v) for i, v in enumerate(b) if i not in d]; l = line(q); g = len(a) == len(b) and e == f == [] and x['frames'] == y['frames'] > 0 and all(x[n] == y[n] for n in ('order', 'late', 'none')) and [a[i] for i in d] == [b[i] for i in d] and len(d) == (1 if dark else 0) and all(abs(v / want - 1) < .012 for v in others) and all(v[0] <= 20000000 for v in b)
        ok('%s: %.2f -> %.2f ms at ISO 50 (viewfinder %.2f, dark frame %.2f stays)' % (what, light(a[-1]), others[-1], k.get('vf', 5.573516), dark), g and len(l) == 1, (a[:2], b[:2], x['frames'], y['frames'], f, l)); return l
    l = people(4.7375, '30 Dec 12:05:10, GR1 85 mm, one face'); print('      ' + ' '.join(l))
    for m, name in MODES:
        for lens in '3459': k = {'3': 1.3, '4': 2.0, '5': 5.573516, '9': 5.573516}[lens]; people(.85 * k, '%s %s, two faces' % (name, NAME[lens]), mode=m, lens=lens, faces=2, vf=k, dark=k / 6, plan=k * .34)
    people(3.2, 'a very bright sky: not more than 8 x the dark frame', dark=.4, plan=.84); people(8 * 2, 'a dim day, 8 x the dark frame', vf=30., dark=2., plan=8.); l = people(.85 * 50, 'a dim day, more than 20 ms: the rest with ISO', vf=50., dark=7., plan=15.); print('      ' + ' '.join(l))
    people(4.0, 'no dark frame: not more than 2.5 x', dark=0, plan=1.6); people(.85 * 5.573516, 'no dark frame', dark=0, plan=2.4)
    for what, k in ('the plan has 0.9 of the viewfinder', dict(plan=5.0)), ('a street photo with a face', dict(vf=5.979325, dark=.996554, plan=9.28)), ('the dark frame is only 8 x darker than planned already', dict(vf=12., dark=.6, plan=4.8)):
        g, q, a, b, y = pair(faces=1, **k); l = line(q); ok('a face by day, %s: as in 518' % what, g and len(l) == 1 and 'stay as planned' in l[0], l)
    print('      ' + l[0])
    for what, k in ('after a tap', dict(tapped=True)), ('switched off', dict(files=(FACE,))), ('under lamps', dict(rb=.7)), ('in the evening (light over the limit)', dict(vf=70., dark=10., plan=30.)), ('HDR+ Enhanced', dict(he=1)), ('another mode of the app', dict(get=5)), ('no face', dict(faces=0)):
        g, q, a, b, y = pair(**{'faces': 1, **k}); ok('12:05:10 %s: as in 518' % what, g and not line(q), (a[:3], b[:3], line(q)))
    # ---- 3. haze
    T = tempfile.mkdtemp(); subprocess.run(['clang', '-O3', '-ffast-math', '-fno-math-errno', '-ffreestanding', '-fno-builtin', '-fPIC', '-shared', '-w', '-o', T + '/h.so', str(ME / 'native/haze519.c')], check=True); L = C.CDLL(T + '/h.so'); L.Java_X96Haze519_start.argtypes = [C.c_void_p, C.c_void_p, C.c_int64] + [C.c_int] * 5
    for f in 'step', 'said': getattr(L, 'Java_X96Haze519_' + f).argtypes = [C.c_void_p, C.c_void_p] + [C.c_int] * (2 if f == 'step' else 1)
    class H(B):
        lib_, thread_ = True, True
        def __init__(s, **k): s.did, s.time = [], 5000000; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls in ('LX96Glow497;', 'LX96Sky505;') and cls + '->' + sig in s.m: return s.call(cls + '->' + sig, *v)                       # the real ones: how much light, which kind of place
            if cls == 'LX96Haze519;' and name in ('start', 'step', 'said') and 'native' in s.m[cls + '->' + sig][0]: s.did.append((name,) + tuple(v if name != 'start' else v[1:])); return getattr(L, 'Java_X96Haze519_' + name)(None, None, *v)
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary' and 'haze519' in v[0]:
                s.did.append(('load', v[0]))
                if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            if cls == 'Landroid/os/SystemClock;' and name == 'elapsedRealtime': return s.time
            if cls == 'Ljava/lang/Thread;':
                if name == '<init>': v[0].f['r'] = v[1]; return None
                if name == 'start' and 'haze519' in getattr(v[0].f.get('r'), 'cls', '').lower():
                    if not s.thread_: raise JThrow('Ljava/lang/OutOfMemoryError;', 'no thread')
                    s.did.append(('thread',)); s.call('LX96Haze519;->run()V', v[0].f['r']); return None
                if name == 'join': return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def click(s, light=278675800, rb=1.34, cam=None): s.rb = rb; s.view((round(light / 50), 50)); s.p['X96CAM'] = cam or s.lens; s.call('LX96Glow497;->press()V'); s.call('LX96Haze519;->press()V')
        def picture(s, a, colours=3): s.did, n = [], len(s.lines); s.go('LX96Haze519;->go', a.ctypes.data, a.shape[1], a.shape[0], 3, a.strides[0], 1, colours); return s.lines[n:]
    sys.path.insert(0, str(ME / 'test')); from native519 import scene
    hazy, clear = scene(np.random.default_rng(3), 900, 1200, 60), scene(np.random.default_rng(3), 900, 1200, 7); full = [('load', 'x96haze519'), ('start', 1200, 900, 3, 3600, 1), ('thread',), ('step', 0, 1), ('step', 0, 0), ('step', 1, 0), ('said', 0), ('thread',), ('step', 2, 1), ('step', 2, 0), ('step', 9, 0)]
    for lens in '3459':
        p = H(lens=lens, mode='3'); p.click(); a = hazy.copy(); l = p.picture(a); ok('%s, outdoors, haze: measured, taken off, let go' % NAME[lens], p.did == full and len(l) == 1 and np.percentile(a.mean(2), .1) < 25 < 55 < np.percentile(hazy.mean(2), .1), (p.did, l))
    print('      ' + l[0].split(' ', 1)[-1]); a = clear.copy(); l = p.picture(a); ok('the next one with real black in it: bit for bit the same, the library is loaded once', np.array_equal(a, clear) and p.did == full[1:7] + full[-1:] and len(l) == 1, (p.did, l)); print('      ' + l[0].split(' ', 1)[-1])
    def stays(what, set_=lambda p: None, light=278675800, rb=1.34, files=(), said=0, colours=3, cam=None, wait=7000):
        p = H(lens='5', mode='3', files=files); set_(p); p.click(light, rb, cam); p.time += wait; a = hazy.copy(); l = p.picture(a, colours); ok('%s: untouched' % what, np.array_equal(a, hazy) and len(l) == said and not [x for x in p.did if x[0] in ('step', 'said')], (p.did, l)); return l
    stays('under lamps', rb=.7); stays('in the evening', light=3000000000); stays('front camera', cam='1'); stays('switched off', files=(HAZE,)); stays('one colour', colours=1); stays('the press was 2 minutes ago', wait=121000)
    l = stays('library missing', lambda p: setattr(p, 'lib_', False), said=1); print('      ' + l[0].split(' ', 1)[-1])
    p = H(lens='5', mode='3'); p.lib_ = False; p.click(); p.picture(hazy.copy()); l = p.picture(hazy.copy()); ok('    and asked for once', p.did == [] and l == [])
    p = H(lens='5', mode='3'); p.click(); p.thread_ = False; a, b = hazy.copy(), hazy.copy(); p.picture(a); q = H(lens='5', mode='3'); q.click(); q.picture(b); ok('no second thread to be had: the same picture', np.array_equal(a, b) and not np.array_equal(a, hazy) and ('thread',) not in p.did)
    p = H(lens='5', mode='3'); p.click(); a = np.zeros((900, 1200, 4), np.uint8); n = len(p.lines); p.go('LX96Haze519;->go', a.ctypes.data, 1200, 900, 4, 4800, 1, 3); ok('another kind of picture: left alone, said once', len(p.lines) == n + 1 and not a.any() and [x[0] for x in p.did] == ['load', 'start'], p.lines[n:])
    for f in ph:
        import cv2; im = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB); p = H(lens='5', mode='3'); p.click(); a = im.copy(); l = p.picture(a); print('     ', Path(f).name[:22], l[0].split(' ', 1)[-1], '| the same' if np.array_equal(a, im) else '')
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
