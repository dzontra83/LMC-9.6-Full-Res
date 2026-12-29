"""Host check for X96_496. python3 -B verify496.py XENIUS_X96_470_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk XENIUS_X96_496_UNSIGNED.apk apktool.jar        (needs a JDK, numpy, unicorn)
 1. The package: classes5.dex and libtbin.so differ, libx96soft496.so is new at the end, everything else is the same, in the same place.
 2. All code of classes5 is that of 495, letter by letter, except: start line, two calls in acquire.rg, one question in acquire.hl469, the new X96Dark483 (shot, few), X96Soft496.
 3. acquire.rg from the finished APK runs in ../X96_467/smalivm.py and calls the real ARM libraries of both APKs (unicorn): bright, dark and lamp pictures, 50 MP and DCG, off file, library missing, picture of an unknown kind.
 4. Whole photos on the phone model of verify490.py, 495 against 496: when the regular frames keep their light, and that nothing else changes."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_496/test'), str(R / 'X96_467')]; APK, JAR = sys.argv[1:4], Path(sys.argv[4]).resolve(); bad = 0
import numpy as np
import smalivm
from smalivm import Obj, Arr, JThrow
from native496 import Lib, T, A as AT, TOP


def ok(what, good, more=''):
    global bad; bad += not good; print('%-6s %s%s' % ('ok' if good else 'WRONG', what, more and ': ' + more), flush=True)


_l = smalivm.VM.lit
def lit(x):
    """constants with a decimal point: new classes have some"""
    try: return _l(x)
    except ValueError: x = x.split('#')[0].strip(); return smalivm.f2b(float(x[:-1])) if x.endswith('f') else smalivm.d2b(float(x))
smalivm.VM.lit = staticmethod(lit)
def java(*a): subprocess.run([str(x) for x in a], check=True, env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')})
def lines(p): return [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in p.read_text().split('\n') if l.strip()]
def methods(p): return dict(re.findall(r'^\.method [^\n]*?(\S+\([^\n]*)\n(.*?)^\.end method', p.read_text(), re.S | re.M))


tmp = tempfile.TemporaryDirectory(); W = Path(tmp.name); java('javac', '-cp', JAR, '-d', W / 'c', R / 'X96_467/Asm.java', R / 'X96_489/Asm28.java'); Z = [ZipFile(p) for p in APK]; S = {}
for z, n in zip(Z, ('470', '495', '496')):
    for d in ('5',) + (('', '2') if n == '496' else ()):
        x = W / ('%s_%s.dex' % (n, d or '1')); x.write_bytes(z.read('classes%s.dex' % d)); S[n, d] = x.with_suffix(''); java('java', '-Xmx3g', '-cp', '%s:%s' % (JAR, W / 'c'), 'Asm' if d == '5' else 'Asm28', 'd', x, S[n, d])

# 1
x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in Z[1:]); SOFT, TBIN = 'lib/arm64-v8a/libx96soft496.so', 'lib/arm64-v8a/libtbin.so'
ch = [q[0] for p, q in zip(x, y) if p != q]; ok('package: %d entries and one new, changed: %s' % (len(x), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y[:-1]] and y[-1][0] == SOFT and sorted(ch) == ['classes5.dex', TBIN]); ok('every entry reads back', Z[2].testzip() is None)
raw = open(APK[2], 'rb'); al = []
for i in Z[2].infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al)

# 2
a, b = S['495', '5'], S['496', '5']; names = lambda d: {p.name for p in d.glob('*.smali')}; ok('classes: one new', names(b) - names(a) == {'X96Soft496.smali'} and not names(a) - names(b)); df = sorted(n for n in names(a) if lines(a / n) != lines(b / n)); ok('classes that differ: ' + ', '.join(df), df == ['X96Dark483.smali', 'acquire.smali'])
p, q = methods(a / 'acquire.smali'), methods(b / 'acquire.smali'); m = sorted(k.split('(')[0] for k in p if p[k] != q.get(k)); ok('methods of acquire that differ: ' + ', '.join(m), m == ['hl469', 'rg', 'run'] and set(p) == set(q))
s = q[[k for k in q if k.startswith('rg(')][0]]; ok('rg: only the two calls', s.replace('LX96Soft496;->', 'LTemporalBinning$N;->') == p[[k for k in p if k.startswith('rg(')][0]] and s.count('LX96Soft496;->') == 2)
p, q = methods(a / 'X96Dark483.smali'), methods(b / 'X96Dark483.smali'); m = sorted(k.split('(')[0] for k in p if [l for l in p[k].split('\n') if l.strip()] != [l for l in q.get(k, '').split('\n') if l.strip()]); ok('methods of X96Dark483 that differ: %s, new: %s' % (', '.join(m), ', '.join(sorted(k.split('(')[0] for k in set(q) - set(p)))), m == ['shot'] and {k.split('(')[0] for k in set(q) - set(p)} == {'<clinit>', 'few'})

# 3
def so(i, n): f = W / ('%d_%s' % (i, n.split('/')[-1])); f.write_bytes(Z[i].read(n)); return Lib(f)


class Pic(smalivm.VM):
    """acquire.rg with a real picture; the steps before and after the highlight stretch are left out here (they are 495's)"""
    def __init__(s, d, tbin, soft, files=(), lib=True, dcg=None, steps=None):
        super().__init__(d); s.tbin, s.soft, s.files, s.lib, s.steps_, s.log, s.said, s.p = tbin, soft, set(files), lib, steps, [], [], {}
        if dcg: s.p['X96DCG339'] = dcg
        for k in [k for k in s.m if k.endswith('-><clinit>()V') and 'Soft496' in k]: s.call(k)
    def compile(s, k):
        """rg calls y with v3 to v11, and v11 is its p0: the simulator knows only one name for a register"""
        c = super().compile(k); s.m[k][3] = c = ([(o, [int(x[1:]) if isinstance(x, str) and re.fullmatch(r'v\d+', x) else x for x in a], ref) for o, a, ref in c[0]],) + tuple(c[1:]); return c
    def invoke(s, kind, cls, sig, name, params, ret, v):
        h, w = s.pic.shape[:2]
        if cls == 'Lcom/google/googlex/gcam/InterleavedImageU8;': return 5
        if 'GcamModuleJNI' in cls: return {'data': AT, 'width': w, 'height': h, 'x_stride': s.steps_[0] if s.steps_ else 3, 'y_stride': 3 * w, 'c_stride': 1, 'channels': 3}.get(name.split('U8_', 1)[-1], 7)
        if cls in ('LTemporalBinning$N;', 'LX96Soft496;') and 'native' in s.m.get(cls + '->' + sig, ('',))[0]:
            s.said.append((name, v[1:])); l, n = (s.soft, TOP) if name == 'top' else (s.tbin, T + name)
            if name == 'top' and not s.lib: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'top')
            if name in 'htn': return l.call(n, 0, 0, *v)
            l.u.mem_write(AT, s.pic.tobytes()); r = l.call(n, 0, 0, *v); s.pic = np.frombuffer(bytes(l.u.mem_read(AT, s.pic.size)), np.uint8).reshape(s.pic.shape); return r
        if cls == 'Ljava/lang/System;': 
            if name == 'getProperties': return s
            if name == 'loadLibrary':
                if not s.lib: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library "lib%s.so" not found' % v[0])
                s.said.append(('load', v)); return
        if name in ('get', 'put', 'remove') and v and v[0] is s: k = s.p.get(v[1]); s.p.update({v[1]: v[2]} if name == 'put' else {}); return k
        if cls == 'Lacquire;' and name in ('lg', 'flag154', 'on', 'crg212', 'sqlog217', 'he200'): return s.log.append(v[0]) if name == 'lg' else int(v[0] in s.files) if name == 'flag154' else 0
        if cls == 'Landroid/os/SystemClock;': return 1000
        if cls == 'Ljava/lang/StringBuilder;' and name == '<init>' and params == ['Ljava/lang/String;']: v[0].f['d'] = v[1]; return
        if cls + '->' + sig in s.m: return s.call(cls + '->' + sig, *v)
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def run(s, pic): s.pic, s.log, s.said = pic.copy(), [], []; s.call('Lacquire;->rg(Lcom/google/googlex/gcam/InterleavedImageU8;)V', Obj('Lcom/google/googlex/gcam/InterleavedImageU8;')); return s.pic


rng = np.random.default_rng(1); t95, t96, soft = so(1, TBIN), so(2, TBIN), so(2, SOFT)
def picture(p, lamp=0):
    """noisy room, brightest 0.1 % at p, a warm lamp with white inside where the statistics do not look (that is: under 0.1 % of a real photo)"""
    y, x = np.mgrid[0:128, 0:160]; g = np.clip(np.hypot(y - 60, x - 80), 0, 99) / 99; r = np.clip(p * (1 - .7 * g) + rng.normal(0, 2, g.shape), 0, p); a = np.stack([r, r * .9, r * .75], 2); k = np.clip(1.25 - np.hypot(y - 60, x - 80) / 40, 0, 1)[..., None]
    if lamp: a = np.where((((y % 4) + (x % 4)) != 0)[..., None], a * (1 - k) + k * 255, a)
    a = np.clip(a + .5, 0, 255).astype(np.uint8); a[::4, ::4][a[::4, ::4].max(2) >= p] = p; a[0:16:4, ::4] = p; return a


def level(l): assert not any('rg failed' in x for x in l), l; return [int(x) for x in re.findall(r'p99.9\*1000\+new=(\d+)', '\n'.join(l))]
for what, dcg in (('50 MP', None), ('DCG', '3')):
    good, soft_, same = [], [], []
    for p in (100, 140, 151, 152, 170, 205, 230, 239, 240, 250):
        a = picture(p, 1); v5, v6 = Pic(S['495', '5'], t95, soft, dcg=dcg), Pic(S['496', '5'], t96, soft, dcg=dcg); o, n = v5.run(a), v6.run(a); d = (o != n).any(2); b = o.astype(int) - n; q = level(v5.log)[0] // 1000; line = [l for l in v6.log if 'X96_496' in l]
        good.append(level(v5.log) == level(v6.log) and (bool(line) == (152 <= q <= 239)) and (not d.any() if not 152 <= q <= 239 else b.min() >= -1 and (n.max() < 255 or a.max() == 255) and (n.max(2) >= 255).sum() < (o.max(2) >= 255).sum())); soft_.append((p, q, int((o.max(2) >= 255).sum()), int((n.max(2) >= 255).sum())))
        f = Pic(S['496', '5'], t96, soft, files=('x96_soft496_off.txt',), dcg=dcg); same.append((f.run(a) == o).all() and level(f.log) == level(v5.log) and not [l for l in f.log if 'X96_496' in l] and not [x for x in f.said if x[0] in ('load', 'top')])
        f = Pic(S['496', '5'], t96, soft, lib=False, dcg=dcg); same.append((f.run(a) == o).all() and level(f.log) == level(v5.log) and sum('as in 495' in l for l in f.log) == 1); f.run(a); same.append(not [l for l in f.log if 'X96_496' in l])
    ok('%s, rg with the real libraries, ten pictures with a lamp' % what, all(good), 'p99.9 %s; places at 255, 495 > 496: %s' % (' '.join(str(x[1]) for x in soft_), ' '.join('%d>%d' % x[2:] for x in soft_))); ok('%s, off file and missing library: picture and log of 495' % what, all(same), '%d runs' % len(same))
    v6.run(picture(205, 1)); print('       ' + '\n       '.join(v6.log[-4:-1] if len(v6.log) > 3 else v6.log)); print('       calls:', [(n, list(x[1:]) if n in ('y', 'top') else list(x)) for n, x in v6.said])
f = Pic(S['496', '5'], t96, soft, steps=(4,)); a = picture(205, 1); f.pic = a; g = np.dstack([a, a[..., :1]]); r = []
class Odd(Pic):
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if name == 'top': s.said.append((name, v)); return -1
        return super().invoke(kind, cls, sig, name, params, ret, v)
f = Odd(S['496', '5'], t96, soft); n = f.run(a); o = Pic(S['495', '5'], t95, soft).run(a); ok('a picture our library refuses: done as in 495, once', (n == o).all() and [x[0] for x in f.said].count('y') == 2, f.log[-2] if len(f.log) > 1 else '')

# 4
sys.argv = ['verify490.py', str(S['470', '5']), str(S['496', '5']), str(S['496', '']), str(S['496', '2'])]; t = (R / 'X96_490/verify490.py').read_text(); v = {'__name__': 'y', '__file__': str(R / 'X96_490/verify490.py')}; exec(compile(t[:t.index('\nKITCHEN = ')], 'verify490.py', 'exec'), v)
_l = v['smalivm'].VM.lit; v['smalivm'].VM.lit = staticmethod(lit); KITCHEN = (29999993, 1500); PLAN = [(15982296, 492), (46975516, 392)]; LIT = [(8000000, 71), (24039063, 50)]

_m, OUT = v['Move'].invoke, {'LX96Fast476;->go()V', 'LX96Merge478;->mode(I)I', 'LX96Timer475;->begin()V', 'LX96Timer475;->done()V'}
def invoke(s, kind, cls, sig, name, params, ret, a):
    """the model knows no graphics chip, no /proc and no saved check of the merge: these four are left out"""
    return (a[0] if name == 'mode' else None) if cls + '->' + sig in OUT else _m(s, kind, cls, sig, name, params, ret, a)
v['Move'].invoke = invoke


def photo(build, lens, he, share, vf=KITCHEN, plan=PLAN, off=(), late=0, first=None):
    v['NEW'] = str(S[build, '5']); v['now'].light = vf; pl = plan[:1] + plan[1:] * (19 if he else 1) if len(plan) > 1 else plan * (20 if he else 2); p = v['lamps'](lens, he, off=off); p.lamp = 6; p.scene = v['NO']
    if late: c = p.clock; p.clock = lambda: c() - late
    p.share = share if first is None else first; p.press(he, pl); p.advance(1500); p.share = share; r = p.press(he, pl); f = v['faults'](p, r, 20 if he else 17, he) + ['library: ' + x for x in p.refusal]; v['now'].light = None
    return dict(frames=[(a, b) for a, b in v['shots'](p, r)], order=r['order'], white=p.white, forced=p.forced, faults=f, log=[x for x in r['log'] if 'X96_496' in x or 'X96_469 bright' in x or 'X96_483 no dark' in x or 'X96_483 blown' in x])


def same(a, b): return all(a[k] == b[k] for k in ('frames', 'order', 'white', 'forced', 'faults'))
for lens in '3459':
    for he in (0, 1):
        n = 'lens %s %s' % (lens, 'HDR+E ' if he else 'normal'); full = PLAN[1]; g = []
        for share in (0, 5, 272, 499):
            o, w = photo('495', lens, he, share), photo('496', lens, he, share); k = [x for x in w['frames'] if x[0] * x[1] > .9 * full[0] * full[1]]; dark = [x for x in o['frames'] if x[0] * x[1] < .6 * full[0] * full[1]]
            g.append(not w['faults'] and len(dark) == len(o['frames']) and len(k) == len(w['frames']) - 1 and w['white'] == 1 and w['forced'] is None and sum('X96_496 only %d of' % share in x for x in w['log']) == 1 and not any('X96_469 bright' in x for x in w['log']))
        ok('%s: 0 to 499 of a million places blown: regular frames %.1f ms ISO %d (495: %.1f ms ISO %d), highlights kept' % (n, k[0][0] / 1e6, k[0][1], dark[-1][0] / 1e6, dark[-1][1]), all(g))
        if lens == '3': print('       ' + '\n       '.join(x[:210] for x in w['log']))
        c = {'500 blown: our dark frames': dict(share=500), '4000 blown': dict(share=4000), 'off file': dict(share=5, off=('x96_few496_off.txt',)), 'viewfinder not looked at': dict(share=5, late=4000), '469 off': dict(share=5, off=('x96_light469_off.txt',)), 'dark frames off': dict(share=5, off=('x96_dark483_off.txt',)),
             'daylight': dict(share=5, vf=(4999999, 250), plan=[(1600000, 50), (9600000, 50)]), 'GCam plans no dark frame': dict(share=5, plan=PLAN[1:]), 'lit room': dict(share=5, vf=(19999998, 170), plan=LIT), 'viewfinder much darker than the frames': dict(share=5, vf=(20000000, 400)), 'a photo with lamps after one without': dict(share=4000, first=5)}
        z = {q: same(photo('495', lens, he, **k), photo('496', lens, he, **k)) for q, k in c.items()}; ok('%s: as in 495, frame for frame: %s' % (n, ', '.join(z)), all(z.values()), ', '.join(q for q in z if not z[q]))
        o = photo('496', lens, he, 5, first=4000); ok('%s: a photo without lamps after one with: keeps its light' % n, not o['faults'] and o['white'] == 1 and sum(a * b > .9 * full[0] * full[1] for a, b in o['frames']) == len(o['frames']) - 1)
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
