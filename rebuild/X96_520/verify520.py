"""Host check for X96_520 on the phone model of ../X96_516/verify516.py: the compiled classes. Whole photos frame for frame as in 519; X96Tone520 where 154 was called: when it works, when it hands on to 154, with the library built for this machine
(test/native520.py runs the ARM code).
python3 verify520.py SMALI5_519 SMALI5_520 GCAM_SMALI..."""
import ctypes as C, re, subprocess, sys, tempfile
from pathlib import Path
ME = Path(__file__).resolve().parent; R = ME.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_516'))
from verify516 import *
from smalivm import Box, JThrow, Obj
import numpy as np
ok = V5.ok; OFF = 'x96_tone520_off.txt'; gc = [x for x in sys.argv[3:] if x[0] != '-']; DAY = 268772250


if __name__ == '__main__':
    A, B = (phone(d, gc) for d in sys.argv[1:3])
    # ---- 1. text: rg differs in one call, apply in one line
    def method(d, n): t = (Path(d) / 'acquire.smali').read_text(); return [l.strip() for l in re.search(r'^\.method [^\n]* ?%s\(.*?^\.end method' % re.escape(n), t, re.S | re.M).group(0).split('\n') if l.strip()]
    a, b = method(sys.argv[1], 'rg'), method(sys.argv[2], 'rg'); d = [(x, y) for x, y in zip(a, b) if x != y]; ok('acquire.rg: one call goes to the new class, nothing else', len(a) == len(b) and [tuple(re.sub(r'^.*, ', '', z) for z in x) for x in d] == [('LX96Lift154;->apply(JIIIIII)I', 'LX96Tone520;->apply(JIIIIII)I')], d)
    # ---- 2. whole photos
    def shot(K, lens, he, mode, light=None): p = K(lens=lens, mode=mode); k = {} if not light else dict(vf=(light, 50), plan=[(light // 6, 50), (light, 50)]); r = p.photo(he=he, **k); return r, [(p.keyms(q), p.iso(q)) for _, q in p.live], p.faults + p.crash
    for m, name in (('1', 'SR'), ('2', 'GR3'), ('3', 'GR1')):
        g = [(lambda u, v: same(u[0], v[0]) and u[1:] == v[1:] and v[0]['frames'] > 0)(shot(A, l, he, m, t), shot(B, l, he, m, t)) for l in ('5', '3') for he, t in ((0, None), (1, None), (0, 5370447))]; ok('%s, 85 and 35 mm, evening, HDR+E, day: frame for frame as in 519' % name, all(g), g)
    # ---- 3. the new step
    T = tempfile.mkdtemp(); subprocess.run(['clang', '-O3', '-ffast-math', '-fno-math-errno', '-ffreestanding', '-fno-builtin', '-fPIC', '-shared', '-w', '-o', T + '/h.so', str(ME / 'native/tone520.c')], check=True); L = C.CDLL(T + '/h.so'); L.Java_X96Tone520_start.argtypes = [C.c_void_p, C.c_void_p, C.c_int64] + [C.c_int] * 5
    for f, n in ('step', 2), ('decide', 2), ('said', 1): getattr(L, 'Java_X96Tone520_' + f).argtypes = [C.c_void_p, C.c_void_p] + [C.c_int] * n
    class H(B):
        lib_, thread_ = True, True
        def __init__(s, **k): s.did, s.time = [], 5000000; super().__init__(**k)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls in ('LX96Glow497;', 'LX96Sky505;', 'LX96Corner502;') and cls + '->' + sig in s.m: return s.call(cls + '->' + sig, *v)
            if cls == 'LX96Tone520;' and 'native' in s.m[cls + '->' + sig][0]: s.did.append((name,) + tuple(v if name != 'start' else v[1:])); return getattr(L, 'Java_X96Tone520_' + name)(None, None, *v)
            if cls == 'LX96Lift154;': s.did.append(('154',) + tuple(v[1:])); return 1
            if cls == 'Ljava/lang/System;' and name == 'loadLibrary' and 'tone520' in v[0]:
                s.did.append(('load', v[0]))
                if not s.lib_: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library not found')
                return None
            if cls == 'Landroid/os/SystemClock;' and name == 'elapsedRealtime': return s.time
            if cls == 'Ljava/lang/Thread;':
                if name == '<init>': v[0].f['r'] = v[1]; return None
                if name == 'start' and 'tone520' in getattr(v[0].f.get('r'), 'cls', '').lower():
                    if not s.thread_: raise JThrow('Ljava/lang/OutOfMemoryError;', 'no thread')
                    s.did.append(('thread',)); s.call('LX96Tone520;->run()V', v[0].f['r']); return None
                if name == 'join': return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def click(s, light=DAY, rb=1.25, cam=None): s.rb = rb; s.view((round(light / 50), 50)); s.p['X96CAM'] = cam or s.lens; s.call('LX96Glow497;->press()V'); s.call('LX96Tone520;->press()V')
        def picture(s, a, colours=3, w=None): s.did, n = [], len(s.lines); s.st_ = s.go('LX96Tone520;->apply', a.ctypes.data, w or a.shape[1], a.shape[0], 3, a.strides[0], 1, colours); return s.lines[n:]
    sys.path.insert(0, str(ME / 'test')); import native520 as N; g = np.random.default_rng(1)
    def big(dark, black=4): x = N.place(np.random.default_rng(5), 768, 1020, dark, black); return np.ascontiguousarray(np.maximum(x, black).astype(np.uint8).repeat(8, 0).repeat(8, 1))              # 8160 x 6144
    light, dark, hazy = big(.1), big(.5), big(.1, 60); start = [('load', 'x96tone520'), ('start', 8160, 6144, 3, 24480, 1), ('thread',), ('step', 0, 1), ('step', 0, 0)]; old = ('154', 8160, 6144, 3, 24480, 1, 3)
    p = H(lens='5', mode='3'); p.click(); a = light.copy(); l = p.picture(a); ok('85 mm by day, a bright scene: measured, new curve, let go; 154 is not called', p.did == start + [('decide', 100, 1), ('thread',), ('step', 2, 1), ('step', 2, 0), ('said', 0), ('said', 1), ('step', 9, 0)] and p.st_ == 2 and len(l) == 1 and not np.array_equal(a, light), (p.did, l)); print('      ' + l[0].split(' ', 1)[-1])
    e = light.copy(); N_ = N.want(e[::16, ::16], 1.); ok('    the picture is what the curve says (every 256th place)', np.abs(a[::16, ::16] - N_).max() < 1.2)
    a = dark.copy(); l = p.picture(a); ok('a dark scene: untouched, then 154 as before; the library is loaded once', p.did == start[1:] + [('decide', 100, 1), ('said', 0), ('said', 1), ('step', 9, 0), old] and p.st_ == 1 and np.array_equal(a, dark) and len(l) == 1, (p.did, l)); print('      ' + l[0].split(' ', 1)[-1])
    a = hazy.copy(); l = p.picture(a); ok('with haze: untouched, 154, and 519 after it, as approved', p.did[-1] == old and p.st_ == 1 and np.array_equal(a, hazy), (p.did, l)); print('      ' + l[0].split(' ', 1)[-1])
    q = H(lens='5', mode='3', files=('x96_haze519_off.txt',)); q.click(); a = hazy.copy(); l = q.picture(a); ok('    519 switched off: nobody else would do anything about it, so the new curve', ('decide', 100, 0) in q.did and old not in q.did and not np.array_equal(a, hazy), (q.did, l))
    def as519(what, set_=lambda p: None, lens='5', files=(), wait=7000, colours=3, said=0, w=None, did=(), **k):
        p = H(lens=lens, mode='3', files=files); set_(p); p.click(**k); p.time += wait; a = light.copy(); l = p.picture(a, colours, w); ok('%s: straight to 154, as in 519' % what, p.did == list(did) + [('154', w or 8160, 6144, 3, 24480, 1, colours)] and p.st_ == 1 and np.array_equal(a, light) and len(l) == said, (p.did, l)); return p
    as519('35 mm', lens='3', w=8160 - 1); as519('14 mm', lens='4', w=8192 // 2); as519('200 mm', lens='9'); as519('in a room under lamps', rb=.7); as519('in the evening', light=3000000000); as519('switched off', files=(OFF,)); as519('503 switched off (then 154 is the only one)', files=('x96_shade503_off.txt',))
    as519('the press was 2 minutes ago', wait=121000); as519('one colour', colours=1); p = as519('library missing', lambda p: setattr(p, 'lib_', False), said=1, did=(('load', 'x96tone520'),)); l = p.picture(light.copy()); ok('    asked for once', p.did == [old] and l == [])
    p = H(lens='5', mode='3'); p.click(); p.click(cam='3'); a = light.copy(); p.picture(a); ok('85 mm, then a press with the 35 mm before the first photo is through: it still gets its curve', p.st_ == 2)
    p = H(lens='5', mode='3'); p.click(); p.click(cam='9'); a = light.copy(); p.picture(a); ok('85 mm, then the 200 mm (the same picture size): 154', p.st_ == 1 and p.did == [old])
    p = H(lens='5', mode='3'); p.click(); p.click(light=3000000000); a = light.copy(); p.picture(a); ok('85 mm again, now in the dark: 154', p.st_ == 1 and p.did == [old])
    v = []
    for x in (4e8, 9.6e8, 1.2e9, 1.44e9, 1.7e9, 1.92e9): p = H(lens='5', mode='3'); p.click(light=x); p.picture(light.copy()); v.append(next((d[1] for d in p.did if d[0] == 'decide'), 0))
    ok("goes out with 503 as the day ends: %s %%" % v, v[:2] == [100, 100] and v[-1] == 0 and all(x >= y for x, y in zip(v, v[1:])) and 0 < v[3] < 100)
    p = H(lens='5', mode='3'); p.click(); p.thread_ = False; a = light.copy(); p.picture(a); q = H(lens='5', mode='3'); q.click(); b = light.copy(); q.picture(b); ok('no second thread to be had: the same picture', np.array_equal(a, b) and p.st_ == 2 and ('thread',) not in p.did)
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
