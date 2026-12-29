"""Host check for X96_507. python3 -B verify507.py XENIUS_X96_506_UNSIGNED.apk XENIUS_X96_507_UNSIGNED.apk apktool.jar        (needs a JDK, clang, numpy, unicorn, 5 GB of memory)
 1. The package: classes.dex and classes5.dex differ, libx96fin507.so is new at the end, everything else is the same, in the same place.
 2. All code of both is that of 506, letter by letter, except: classes5: start line, one call at the press, three in acquire.rg, one method more in X96Sky505; X96Fine507 and X96Map507 are new; classes: the data of the photo
    before and after "image" in inl.<init> and iix.f.
 3. acquire.rg from both finished APKs runs in ../X96_467/smalivm.py, four lenses, 12 MP: the older steps with their real ARM libraries (unicorn), the new one built for this machine (test/native507.py: the same as the ARM code).
    Outdoors by day: the clouds, after the shadow curve and before X96Sky501; everything before it as in 506. Indoors, off file, library missing: picture and calls of 506.
 4. The same in full size: 85, 14, 35 and 200 mm; UHDR map of the 14 mm. From GCam's own classes inl and iix: the map belongs to this photo and is forgotten afterwards."""
import os, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; ARGV = sys.argv[:]; t = (R / 'X96_501/verify501.py').read_text(); t = t[t.index('import os, re, sys'):t.index('\n# 1\n')]
assert t.count('R = Path(__file__).resolve().parent.parent; ') == 2; t = t.replace('R = Path(__file__).resolve().parent.parent; sys.dont', 'R = Path(%r); sys.dont' % str(R)); exec(compile(t, 'verify501 head', 'exec')); sys.path.insert(0, str(R / 'X96_507/test'))
import ctypes, subprocess
from smalivm import Box, d2b
FINE = 'lib/arm64-v8a/libx96fin507.so'; CL = []
java('javac', '-cp', JAR, '-d', W / 'c', R / 'X96_489/Asm28.java')
for i, z in enumerate(Z): x = W / ('m%d.dex' % i); x.write_bytes(z.read('classes.dex')); CL.append(W / ('m%d' % i)); java('java', '-Xmx3g', '-cp', '%s:%s' % (JAR, W / 'c'), 'Asm28', 'd', x, CL[i])

# 1
x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in Z); ch = [q[0] for p, q in zip(x, y) if p != q]
ok('package: %d entries and one new, changed: %s' % (len(x), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y[:-1]] and y[-1][0] == FINE and sorted(ch) == ['classes.dex', 'classes5.dex']); ok('every entry reads back', Z[1].testzip() is None)
raw = open(APK[1], 'rb'); al = []
for i in Z[1].infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al); ok('no signature files', not [q[0] for q in y if re.match(r'META-INF/.*\.(RSA|DSA|EC|SF|MF)$', q[0])]); (W / 'b.so').write_bytes(b''); subprocess.run(['sh', R / 'X96_507/native/build.sh', W / 'b.so'], check=True); ok('the library is native/ of this folder', (W / 'b.so').read_bytes() == Z[1].read(FINE))

# 2
def differ(a, b):
    n = lambda d: {str(p.relative_to(d)): p for p in d.rglob('*.smali')}; p, q = n(a), n(b); return sorted(set(q) - set(p)), sorted(set(p) - set(q)), sorted(k for k in p if k in q and p[k].read_bytes() != q[k].read_bytes() and lines(p[k]) != lines(q[k]))
f = lambda t: [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in t.split('\n') if l.strip()]
def only(a, b, name, new):
    """the method of b without the new lines (each of them once) is that of a"""
    o, n = ([f(v) for h, v in methods(d).items() if h.startswith(name + '(')] for d in (a, b)); assert len(o) == len(n); o, n = zip(*[(u, v) for u, v in zip(o, n) if u != v]); assert len(n) == 1; return all(n[0].count(x) - o[0].count(x) == 1 for x in new) and [x for x in n[0] if x not in new] == [x for x in o[0] if x not in new] and len(n[0]) == len(o[0]) + len(new)
a, b = S; ok('classes5', differ(a, b) == (['X96Fine507.smali', 'X96Map507.smali'], [], ['X96Sky505.smali', 'acquire.smali'])); p, q = (methods(d / 'acquire.smali') for d in S); m = sorted(k.split('(')[0] for k in p if p[k] != q.get(k)); ok('methods of acquire that differ: ' + ', '.join(m), m == ['apply', 'rg', 'run'] and set(p) == set(q))
ok('rg: only the three calls', only(a / 'acquire.smali', b / 'acquire.smali', 'rg', ['invoke-static/range {v3 .. v10}, LX96Fine507;->go(JIIIIII)V', 'invoke-static {v1, v5, v6}, LX96Map507;->go(III)V', 'invoke-static {v0, v5, v6}, LX96Map507;->go(III)V'])); ok('apply: only the call at the press', only(a / 'acquire.smali', b / 'acquire.smali', 'apply', ['invoke-static {}, LX96Fine507;->press()V']))
p, q = (methods(d / 'X96Sky505.smali') for d in S); ok('X96Sky505: ratio is new, the rest as it was', set(q) - set(p) == {'ratio()D'} and all(p[k] == q[k] for k in p)); a, b = CL; ok('classes: inl and iix', differ(a, b) == ([], [], ['iix.smali', 'inl.smali']))
M = 'invoke-static {%s}, LX96Map507;->meta(Lcom/google/googlex/gcam/ShotMetadata;)V'; ok('inl.<init>, iix.f: only the data of the photo, before and after', all(only(a / (c + '.smali'), b / (c + '.smali'), n, [M % r, 'const/4 v1, 0x0', M % 'v1'] if c == 'iix' else [M % r, M % 'v1', 'const/4 v1, 0x0']) for c, n, r in (('inl', '<init>', 'p4'), ('iix', 'f', 'p3'))))

# ---- the model
import native507; HOST = native507.Host(); F, G = 'LX96Fine507;', native507.G; P = ctypes.c_void_p
class P7(Pic):
    """libx96fin507.so works on the picture itself; the glow map is a second small picture with its own handle"""
    def __init__(s, *a, mode=0, out=None, map_=None, seven=True, **k):
        s.mode, s.map, s.data, s.seven, s.made = mode, map_, {}, seven, []; super().__init__(*a, **k)
        for c in 'X96Fine507', 'X96Map507', 'X96Sky505':
            if 'L%s;-><clinit>()V' % c in s.m: s.call('L%s;-><clinit>()V' % c)
        if out: s.static['LX96Sky505;->colour:[D'] = o = smalivm.Arr('D', 2); o.a = [d2b(out), d2b(s.now)]
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls in ('LX96Fine507;', 'LX96Map507;') and 'native' in s.m[cls + '->' + sig][0]:
            s.said.append((cls[1:-1] + '.' + name, tuple(v[1:] if name in ('start', 'warp') else v)))
            if not s.seven: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', name)
            if name == 'said': return HOST.c(None, None, v[0])
            if name == 'step': return HOST.b(HOST.env, None, *v)
            room = v[-1]; HOST.m = np.zeros((room.f['n'] if room else 0) + 2 * G, np.uint8); x = s.pic if name == 'start' else s.map; assert x.flags.c_contiguous and v[0] == (AT if name == 'start' else 555); return (HOST.a if name == 'start' else HOST.d)(HOST.env, None, x.ctypes.data, *v[1:-1], P(1) if room else None)
        if cls == 'Ljava/lang/System;' and name == 'loadLibrary' and v[0] == 'x96fin507' and not s.seven: s.said.append(('load', tuple(v))); raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library "libx96fin507.so" not found')
        if cls == 'Ljava/nio/ByteBuffer;': return Obj(cls, n=v[0]) if name == 'allocateDirect' else v[0].f['n']
        if cls == 'Ljava/lang/ThreadLocal;': s.data.update({'x': v[1]} if name == 'set' else {'x': None} if name == 'remove' else {}); return s.data.get('x')
        if cls == 'Lmod/Fix/Pref;' and name == 'MenuValue': return s.mode
        if cls.endswith('/ShotMetadata;') and name == 'a': return 77 if v[0] else 0
        if name == 'ShotMetadata_hdr_gain_map_get': assert v[0] == 77 and v[1].cls.endswith('ShotMetadata;'); return 901
        if 'GcamModuleJNI' in cls and v and v[0] in (901, 902, 903):
            if name.startswith('delete_'): s.made.remove(v[0]); return
            if name.endswith('_view'): assert v[0] == (901 if 'write' in name else 902); s.made.append(v[0] + 1); return v[0] + 1
            assert v[0] == 903; h, w = s.map.shape[:2] if s.map is not None else (0, 0); return {'data': 555 if w else 0, 'width': w, 'height': h, 'x_stride': 1, 'y_stride': w, 'c_stride': 1, 'channels': 1 if w else 0}[name.split('U8_', 1)[-1]]
        if cls == 'Ljava/lang/Math;' and name == 'round' and params == ['D']: return int(np.floor(smalivm.b2d(v[0]) + .5))
        if cls == 'Ljava/lang/Math;' and name in ('min', 'max') and params == ['D', 'D']: return d2b({'min': min, 'max': max}[name](*[smalivm.b2d(z) for z in v]))
        return super().invoke(kind, cls, sig, name, params, ret, v)
def seven(v): return [(n.split('.')[1], x) for n, x in v.said if '507' in n and not n.endswith('said')]
def rest(v): return [x for x in v.said if '507' not in x[0] and x != ('load', ('x96fin507',))]
def nothread(l): return [x for x in l if x[0] != 'thread']
def of(v): return [l for l in v.log if 'X96_507' in l]
def noted(v): return [l for l in v.log if 'X96_507' not in l]
SKY_ = 'lib/arm64-v8a/libx96sky501.so'; L = [{k: so(i, k) for k in (TBIN, SOFT, FIN, SKY_)} for i in (0, 1)]; rng = np.random.default_rng(3); PR = 'LX96Fine507;->press()V'

# 3
import native497; w = 4096; H = 1024; a = N.drawn(N.scene(w, H, 1), 1, 0, (1, 1), 1); c = np.clip(180 + 90 * np.sin(np.mgrid[:300, :w][1] / 70), 0, 252)[..., None] * np.array([1, .95, .78]); a[:300] = np.rint(c).astype(np.uint8); g = np.exp(-((np.mgrid[0:300, 0:300] - 150) ** 2).sum(0) / 70 ** 2)[..., None]; a[600:900, 2000:2300] = np.clip(g * np.array([300, 262, 190]) + (1 - g) * 40, 0, 255).astype(np.uint8)
DAY = (640969, 50)
for lens in '3459':
    u, v, i = P7(S[0], L[0], lens, light=DAY, out=1.4), P7(S[1], L[1], lens, light=DAY, out=1.4), P7(S[1], L[1], lens, light=(29999993, 1600), out=1.4)
    for x in u, v, i: x.pic = None; x.call('LX96Glow497;->press()V')
    v.call(PR); i.call(PR); o, n, z = u.run(a), v.run(a), i.run(a); st = seven(v); k = [j for j, x in enumerate(v.said) if '507' in x[0]]; q = [j for j, x in enumerate(v.said) if 'Sky501' in x[0] or x == ('load', ('x96sky501',))]; q0 = [j for j, x in enumerate(v.said) if x[0] == 'shadow curve']
    ok('12 MP, lens %s, outdoors: one step more, behind everything else but X96Sky501' % lens, [x[0] for x in st] == ['start', 'step', 'step', 'step'] and st[0][1][5:8] == (-1, 100, 0) and [x[1] for x in st[1:]] == [(3, 1), (3, 0), (9, 0)] and nothread(rest(v)) == nothread(u.said) and noted(v) == u.log and (not q or max(k) < min(q)) and (not q0 or q0[0] < min(k)) and len(of(v)) == 1, ' '.join(of(v)))
    d = n.astype(int) - o; ok('    clouds change, nothing darker than 150 does, brightness stays', (np.abs(d[:290]) > 5).any(2).mean() > .2 and not d[o.astype(float) @ [.2126, .7152, .0722] < 149.5].any() and np.abs((d @ [.2126, .7152, .0722])).max() < 1.3, '%.0f %% of the clouds' % (100 * (np.abs(d[:290]) > 5).any(2).mean()))
    x = P7(S[0], L[0], lens, light=(29999993, 1600), out=1.4); x.pic = None; x.call('LX96Glow497;->press()V'); r = x.run(a); ok('    indoors: picture, calls and log of 506', (z == r).all() and i.said == x.said and i.log == x.log and not seven(i))
    v = P7(S[1], L[1], lens, light=DAY, out=1.4, files=('x96_cloud507_off.txt',)); v.pic = None; v.call('LX96Glow497;->press()V'); v.call(PR); r = v.run(a); ok('    off file: picture, calls and log of 506', (r == o).all() and v.said == u.said and v.log == u.log)
m0 = (120 + 100 * np.sin(np.mgrid[:256, :1024][1] / 20.)).astype(np.uint8); v = P7(S[1], L[1], '4', light=DAY, out=1.4, map_=m0.copy()); v.pic = None; v.call('LX96Map507;->meta(Lcom/google/googlex/gcam/ShotMetadata;)V', Obj('Lcom/google/googlex/gcam/ShotMetadata;')); v.run(a); e = HOST.glow(m0.reshape(-1).copy().reshape(256, 1024), 1024, 256, 1, 1024, 1, 1, 4096, 1024)[0].reshape(m0.shape)
ok('12 MP, 14 mm, the correction of 497 itself: the glow map follows, once, right after it', (v.map == e).all() and (e != m0).mean() > .5 and [x[0] for x in seven(v)].count('warp') == 1 and [x for x in v.names() if 'said' not in x][[x for x in v.names() if 'said' not in x].index('X96Map507.warp') - 2].startswith('X96Uw497') and 'TemporalBinning.c' not in v.names(), ' '.join(of(v)))
v = P7(S[1], L[1], '3', light=DAY, out=1.4, seven=False); v.pic = None; v.call('LX96Glow497;->press()V'); v.call(PR); r = v.run(a); u = P7(S[0], L[0], '3', light=DAY, out=1.4); u.pic = None; u.call('LX96Glow497;->press()V'); o = u.run(a); l1, c1 = of(v), rest(v); v.run(a); ok('library missing: picture and calls of 506, one line, once', (r == o).all() and c1 == u.said and len(l1) == 1 and not of(v), ' '.join(l1))

# 4: full size. The older steps are switched off by their files (tested above), so that it does not take hours
OFFS = ('x96_uwca497_off.txt', 'x96_glow497_off.txt', 'x96_sky501_off.txt'); HL = 'LTemporalBinning$N;'
class Big(P7):
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls in ('LTemporalBinning$N;', 'LX96Soft496;') and 'native' in s.m.get(cls + '->' + sig, ('',))[0]: s.said.append((cls[1:-1].split('$')[0] + '.' + name, tuple(v))); return s.pic.shape[0] if name == 'c' else 0
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def native(s, *a): raise AssertionError('not here')
def big(w, h): y, x = np.mgrid[:h, :w].astype(np.float32); v = 110 + 60 * np.sin(x / 2.6 + y / 9) * np.sin(y / 40); v[:h // 6] = 215 + 32 * np.sin(x[:h // 6] / 200); v = v[..., None] * np.array([1, .96, .9], np.float32); v[:h // 6] *= np.array([1, .99, .9], np.float32); return np.clip(v + rng.normal(0, .5, (h, w, 1)).astype(np.float32), 0, 255).astype(np.uint8)
MAP = (120 + 100 * np.sin(np.mgrid[:1536, :2048][1] / 40.)).astype(np.uint8)
for w, h, lens, mm, want, lit_, mode in (8160, 6144, '5', '85 mm', (1, 100), DAY, 0), (8160, 6144, '5', '85 mm, SR', (-1, 100), DAY, 1), (8160, 6144, '9', '200 mm', (-1, 100), DAY, 0), (8160, 6128, '3', '35 mm', (-1, 100), DAY, 0), (8192, 6144, '4', '14 mm', (0, 100), DAY, 0), (8192, 6144, '4', '14 mm indoors', (0, 0), (29999993, 1600), 0), (8160, 6144, '3', '85 mm, the lens has been changed since', (1, 100), DAY, 3):
    a = big(w, h); v = Big(S[1], L[1], lens, light=lit_, out=1.4, files=OFFS, mode=mode, map_=MAP.copy()); v.pic = None; v.call('LX96Glow497;->press()V'); v.call(PR); v.call('LX96Map507;->meta(Lcom/google/googlex/gcam/ShotMetadata;)V', Obj('Lcom/google/googlex/gcam/ShotMetadata;')); r = v.run(a); st = seven(v); wa = [x for n_, x in st if n_ == 'warp']; st = [x for x in st if x[0] != 'warp']
    b = np.ascontiguousarray(a).reshape(h, -1).copy(); o, code_, *_ = HOST.fine(b, w, h, 3, 3 * w, 1, *want, order=(1, 0)); ok('%s: %s, the same as the library alone' % (mm, 'detail and clouds' if want[0] >= 0 and want[1] else 'detail' if want[0] >= 0 else 'clouds'), code_ == 0 and (r == o.reshape(a.shape)).all() and st[0][1][5:7] == want and bool((r != a).any()), ' '.join(of(v))[:170])
    e = MAP.copy(); lib_ = HOST.glow(e.reshape(1536, 2048), 2048, 1536, 1, 2048, 1, 1, 8192, 6144)[0].reshape(MAP.shape) if w == 8192 else MAP; ok('    glow map: %s' % ('follows the lens correction, views freed, data forgotten' if w == 8192 else 'not touched'), (v.map == lib_).all() and len(wa) == (w == 8192) and not v.made and (v.data.get('x') is None) == (w == 8192) and ((v.map != MAP).mean() > .5) == (w == 8192))
    del a, b, o, r

# GCam's own classes: what happens in inl.<init> and iix.f around "image"
for c, sig, n in ('inl', '<init>', 4), ('iix', 'f', 3):
    out = []
    for i in (0, 1):
        d = W / ('g%d%s' % (i, c)); d.mkdir(); (d / 'x.smali').write_text((CL[i] / (c + '.smali')).read_text()); [(d / (k + '.smali')).write_text((S[i] / (k + '.smali')).read_text()) for k in ('X96Map507',) if (S[i] / (k + '.smali')).exists()]; seen = []
        class V(smalivm.VM):
            data = None
            def invoke(s, kind, cls, sig_, name, params, ret, v):
                if cls == 'LX96Map507;': return s.call(cls + '->' + sig_, *v)
                if cls == 'Ljava/lang/ThreadLocal;': V.data = v[1] if name == 'set' else None if name == 'remove' else V.data; return V.data
                if cls == 'Ljava/lang/Class;' and name == 'forName' or name in ('getDeclaredConstructor', 'newInstance'): return Obj('Lacquire;')
                if name == 'apply' and 'BiFunction' in cls: seen.append((v[1] if isinstance(v[1], str) else 'other', v[2], V.data)); return None
                if name == '<init>' and cls == 'Ljava/lang/Object;' or cls == 'Ljava/lang/ThreadLocal;': return None
                raise JThrow('Lend;', cls + name)
        s = V(d); [s.call(k) for k in s.m if 'Map507;-><clinit>' in k]; k = [k for k in s.m if k.startswith('L%s;->%s(' % (c, sig)) and 'ShotMetadata' in k][0]; pr = smalivm.split_proto(re.search(r'\(.*', k)[0])[0]; A_ = [Obj('L%s;' % c)] + [Obj(t) for t in pr]
        try: s.call(k, *A_)
        except (NotImplementedError, JThrow): pass                 # what GCam does with it afterwards is not in this model
        except Exception as e: assert type(e).__name__ == 'Raise', e
        out.append((seen, V.data, A_, s))
    x, y = out; im = [k for k, p_ in enumerate(y[2]) if getattr(p_, 'cls', '').endswith('/InterleavedImageU8;')][0]; md = [p_ for p_ in y[2] if getattr(p_, 'cls', '').endswith('/ShotMetadata;')][0]
    ok('%s.%s: "image" with the picture, as in 506; the data of this photo is there meanwhile and gone afterwards' % (c, sig), len(x[0]) == len(y[0]) >= 1 and y[0][0][0] == 'image' and y[0][0][1] is y[2][im] and x[0][0][1] is x[2][im] and y[0][0][2] is md and y[1] is None and all(z_[2] is None for z_ in y[0][1:]))
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
