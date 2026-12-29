#!/usr/bin/env python3
"""Host check for X96_498. python3 -B verify498.py XENIUS_X96_497_UNSIGNED.apk XENIUS_X96_498_UNSIGNED.apk apktool.jar        (needs a JDK)
 1. The package: classes2.dex and classes5.dex differ, libx96str498.so is new at the end, everything else is the same, in the same place.
 2. All code is that of 497, letter by letter, except the lines written here; X96View498 and X96Str498 are new.
 3. GCam's own choice of the viewfinder size (nip.b out of both finished APKs) runs in ../X96_467/smalivm.py: which lens, shape, mode and screen get which size.
 4. acquire.stripe283 out of both APKs: which lens and mode gets the stripe fix, with which numbers.
 The fallback rules: java/test/run498.sh. The stripe fix itself, bit for bit: test/native498.py."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_467')); APK, JAR = sys.argv[1:3], Path(sys.argv[3]).resolve(); bad = 0
import smalivm
from smalivm import Obj, Arr, Box
STR = 'lib/arm64-v8a/libx96str498.so'


def ok(what, good, more=''):
    global bad; bad += not good; print('%-6s %s%s' % ('ok' if good else 'WRONG', what, more and ': ' + more), flush=True)


_l = smalivm.VM.lit
def lit(x):
    try: return _l(x)
    except ValueError: x = x.split('#')[0].strip(); return smalivm.f2b(float(x[:-1])) if x.endswith('f') else smalivm.d2b(float(x))
smalivm.VM.lit = staticmethod(lit)
def java(*a): subprocess.run([str(x) for x in a], check=True, env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')})
def lines(p): return [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in p.read_text().split('\n') if l.strip()]
def methods(p): return {k: [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in v.split('\n') if l.strip()] for k, v in re.findall(r'^\.method [^\n]*?(\S+\([^\n]*)\n(.*?)^\.end method', p.read_text(), re.S | re.M)}


tmp = tempfile.TemporaryDirectory(); W = Path(tmp.name); java('javac', '-cp', JAR, '-d', W / 'c', R / 'X96_467/Asm.java', R / 'X96_489/Asm28.java'); Z = [ZipFile(p) for p in APK]; S = {}
for i, z in enumerate(Z):
    for n, a in (('2', 'Asm28'), ('5', 'Asm')): x = W / ('%d_%s.dex' % (i, n)); x.write_bytes(z.read('classes%s.dex' % n)); S[i, n] = x.with_suffix(''); java('java', '-Xmx3g', '-cp', '%s:%s' % (JAR, W / 'c'), a, 'd', x, S[i, n])

# 1
x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in Z); ch = [q[0] for p, q in zip(x, y) if p != q]
ok('package: %d entries and one new, changed: %s' % (len(x), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y[:-1]] and y[-1][0] == STR and sorted(ch) == ['classes2.dex', 'classes5.dex']); ok('every entry reads back', Z[1].testzip() is None)
raw = open(APK[1], 'rb'); al = []
for i in Z[1].infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al)

# 2
V, Q = 'LX96View498;->', 'Landroid/hardware/camera2/CameraCaptureSession;'
NEW = {('nip', 'b'): (['invoke-static/range {p1 .. p5}, %sask(Ljava/util/List;Lpby;Lpog;Lnne;Lpnx;)V' % V], ['invoke-static {v1}, %scap(I)I' % V, 'move-result v1']), ('nrj', 'u'): (['invoke-static/range {p2 .. p2}, %sseen(Landroid/hardware/HardwareBuffer;)V' % V],),
       ('pne', 'onConfigured'): (['invoke-static {p1}, %sopen(%s)V' % (V, Q)],), ('pne', 'onConfigureFailed'): (['invoke-static {p1}, %sfailed(%s)V' % (V, Q)],), ('pne', 'onClosed'): (['invoke-static {p1}, %sclosed(%s)V' % (V, Q)],),
       ('pdn', 'onError'): (['invoke-static {p1, p2}, %serror(Landroid/hardware/camera2/CameraDevice;I)V' % V],)}
for n, want, fresh in (('2', ['nip.smali', 'nrj.smali', 'pdn.smali', 'pne.smali'], set()), ('5', ['acquire.smali'], {'X96Str498.smali', 'X96View498.smali', 'X96View498$1.smali', 'X96View498$2.smali'})):
    a, b = S[0, n], S[1, n]; names = lambda d: {str(p.relative_to(d)) for p in d.rglob('*.smali')}; na, nb = names(a), names(b); df = sorted(k for k in na & nb if (a / k).read_bytes() != (b / k).read_bytes() and lines(a / k) != lines(b / k)); ok('classes%s: %d classes, new: %d, different: %s' % (n, len(na), len(nb - na), ', '.join(df)), nb - na == fresh and not na - nb and df == want)
for (c, m), add in NEW.items():
    p, q = (methods(S[i, '2'] / (c + '.smali')) for i in (0, 1)); k = [k for k in p if k.startswith(m + '(') and p[k] != q[k]]; t = list(q[k[0]])
    for z in add: i = t.index(z[0]); assert t.count(z[0]) == 1 and t[i:i + len(z)] == z, z; del t[i:i + len(z)]
    ok('%s.%s: only the line%s of 498 added' % (c, m, 's' if len(add) > 1 else ''), len(k) == 1 and t == p[k[0]] and set(p) == set(q) and all(p[j] == q[j] for j in p if not any(j.startswith(e + '(') for d, e in NEW if d == c)))
p, q = (methods(S[i, '5'] / 'acquire.smali') for i in (0, 1)); m = sorted(k.split('(')[0] for k in p if p[k] != q.get(k)); ok('acquire: different: ' + ', '.join(m), m == ['run', 'stripe283'] and set(p) == set(q))
k = [k for k in p if k.startswith('stripe283(')][0]; ok('stripe283: one call goes to X96Str498', [(u, v) for u, v in zip(p[k], q[k]) if u != v] == [('invoke-static/range {v10 .. v14}, LX96Cfa187;->z(JIII)I', 'invoke-static/range {v10 .. v14}, LX96Str498;->go(JIII)I')] and len(p[k]) == len(q[k]))


# 3
def folder(i, n, *cl):
    d = W / ('vm%d_%s' % (i, n)); d.mkdir(); [(d / (c + '.smali')).write_text(re.sub(r'\.annotation.*?\.end annotation', '', (S[i, m] / (c + '.smali')).read_text(), flags=re.S)) for c in cl for m in '25' if (S[i, m] / (c + '.smali')).exists()]; return d
class Size(smalivm.VM):
    def __init__(s, d, screen=1440, files=(), encoder=True): super().__init__(d); s.screen, s.files, s.encoder, s.log, s.tl, s.kept = screen, files, encoder, [], {}, {}; [s.call(k) for k in s.m if re.match(r'LX96View498;-><clinit>', k)]
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'Lhoh;': return '' if name == 'e' else 0
        if cls == 'Lkav;' and name == 'A': return v[0]
        if cls == 'Lpby;' and name == 'a': return smalivm.d2b(v[0].f['r'])
        if cls in ('La;', 'Lrrf;', 'Lsdb;', 'Lscs;'): assert v == [1]; return
        if cls == 'Ljava/lang/Math;' and name == 'abs': return smalivm.d2b(abs(smalivm.b2d(v[0]))) if params == ['D'] else abs(v[0])
        if cls == 'Ljava/lang/Math;': return getattr(__builtins__, name)(*v)
        if cls == 'Lpck;' and name == 'a': return smalivm.f2b(v[0].f['a'] / v[0].f['b'])
        if cls == 'Ljava/lang/ThreadLocal;': return s.tl.pop(id(v[0]), None) and None if name == 'remove' else s.tl.get(id(v[0])) if name == 'get' else s.tl.__setitem__(id(v[0]), v[1]) if name == 'set' else None
        if cls == 'Landroid/media/MediaCodecList;': return None if name == '<init>' else s.arr('Landroid/media/MediaCodecInfo;', [Obj('Landroid/media/MediaCodecInfo;')])
        if cls.startswith('Landroid/media/MediaCodecInfo'):
            if name == 'getSupportedTypes': return s.arr('Ljava/lang/String;', ['video/avc'])
            return int(s.encoder or v[2] <= 1080) if name == 'isSizeSupported' else 1 if name in ('isEncoder', 'isHardwareAccelerated') else Obj('Landroid/media/MediaCodecInfo;')
        if cls == 'Lacquire;': return s.log.append(v[0]) if name == 'lg' else int(v[0] in s.files) if name == 'flag154' else 1
        if cls == 'LX96View498;' and name in ('keep', 'look'): return Obj('prefs') if name == 'keep' else ''            # the camera's list: java/test
        if name == 'getInt': return s.kept.get(v[1], v[2])
        if name == 'getClass': return 0
        if cls == 'Ljava/util/HashSet;' and name in ('contains', 'add'): d = v[0].f['d']; old = v[1] in d; None if old or name == 'contains' else d.append(v[1]); return int(old if name == 'contains' else not old)
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def pick(s, mode='b', front=0, shape=4 / 3, cam='3', sizes=((8192, 6144), (4096, 3072), (2048, 1536), (1920, 1440), (1920, 1080), (1440, 1080), (1280, 720), (1024, 768), (1600, 1200))):
        E = lambda c, n: s.static.setdefault('L%s;->%s:L%s;' % (c, n, c), None) or s.static.__setitem__('L%s;->%s:L%s;' % (c, n, c), Obj('L%s;' % c)) or s.static['L%s;->%s:L%s;' % (c, n, c)]
        side, m = {k: E('pog', k) for k in 'ab'}, {k: E('nne', k) for k in 'bcgik'}; l = Obj('Ljava/util/ArrayList;', d=[Obj('Lpck;', a=w, b=h) for w, h in sizes]); o = Obj('Lnip;', b=Obj('Lpck;', a=s.screen, b=s.screen * 11 // 5), c='video/avc', d=Obj('Lhoh;'))
        r = s.call('Lnip;->b(Ljava/util/List;Lpby;Lpog;Lnne;Lpnx;)Lpck;', o, l, Obj('Lpby;', r=shape), side['a' if front else 'b'], m[mode], Obj('Lpnx;', a=cam)); return r.f['a'], r.f['b']
D = [folder(i, 'nip', 'nip', 'X96View498') for i in (0, 1)]; pair = lambda vm={}, **k: (Size(D[0], **vm).pick(**k), Size(D[1], **vm).pick(**k)); NOW = ((1440, 1080), (1440, 1080))
for c in '3459': ok('rear lens %s, Photo, 4:3' % c, pair(cam=c) == ((1440, 1080), (1920, 1440)), '%dx%d -> %dx%d' % sum(pair(cam=c), ()))
for what, r, want in (('front camera', pair(front=1, cam='1'), NOW), ('video, 16:9', pair(mode='c', shape=16 / 9), ((1920, 1080),) * 2), ('Photo, 16:9', pair(shape=16 / 9), ((1920, 1080),) * 2), ('Portrait', pair(mode='g'), NOW), ('Night Sight', pair(mode='k'), NOW), ('phone set to a screen 1080 wide', pair({'screen': 1080}), NOW),
                      ('off file', pair({'files': ('x96_view498_off.txt',)}), NOW), ('a camera without 1920x1440, but 1600x1200', pair(sizes=((4096, 3072), (1600, 1200), (1440, 1080))), ((1440, 1080), (1600, 1200))), ('a camera with neither', pair(sizes=((4096, 3072), (2048, 1536), (1440, 1080))), NOW), ('encoder does not know the size (GCam\'s own check)', pair({'encoder': False}), NOW)): ok(what + ': ' + ('as before' if r[0] == r[1] else '%dx%d' % r[1]), r == want, str(r) if r != want else '')
v = Size(D[1]); v.kept['3h'] = -2; ok('a lens that has failed: old size, the others not', v.pick() == (1440, 1080) and v.pick(cam='4') == (1920, 1440)); v = Size(D[1]); ok('the limit goes back after every choice', [v.pick(), v.pick(front=1), v.pick(mode='c', shape=16 / 9), v.pick(mode='g'), v.pick()] == [(1920, 1440), (1440, 1080), (1920, 1080), (1440, 1080), (1920, 1440)])


# 4
class Fix(smalivm.VM):
    def __init__(s, d, lens, mode, files=(), full=1, lib=True): super().__init__(d); s.lens, s.mode, s.files, s.full, s.lib, s.z, s.log = lens, mode, files, full, lib, [], []
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls in ('LX96Cfa187;', 'LX96Str498;') and name == 'z': s.z.append((cls[4:-1], tuple(v))); return 255
        if name == 'getProperties': return s
        if name == 'get' and v[0] is s: return s.lens
        if cls == 'Ljava/lang/System;' and name == 'loadLibrary':
            if not s.lib: raise smalivm.JThrow('Ljava/lang/UnsatisfiedLinkError;', 'no lib')
            return
        if cls == 'Lacquire;' and name in ('on', 'lg', 'flag154'): return s.full if name == 'on' else s.log.append(v[0]) if name == 'lg' else int(v[0] in s.files)
        if name == 'MenuValue': return s.mode
        if 'ByteBuffer' in cls or cls == 'Ljava/nio/Buffer;': return {'isDirect': 1, 'isReadOnly': 0, 'capacity': 1 << 27}[name]
        if 'BufferUtils' in cls: return 0x7000000000
        if cls == 'Ljava/lang/StringBuilder;' and name == '<init>' and params == ['Ljava/lang/String;']: v[0].f['d'] = v[1]; return
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def go(s, rs=16384): s.z = []; s.call('Lacquire;->stripe283(Ljava/nio/ByteBuffer;I)V', Obj('Ljava/nio/ByteBuffer;'), rs); return s.z
D = [folder(i, 'str', 'acquire', 'X96Str498') for i in (0, 1)]; f = lambda *a, **k: tuple(Fix(d, *a, **k).go() for d in D); P = 0x7000000000
o, n = f('4', 3); ok('GR1, 14 mm: the fast code, once, same frame and size', o == [('Cfa187', (P, 8192, 6144, -16384))] and n == [('Str498', (P, 8192, 6144, 16384))]); same = lambda *a, **k: (lambda r: r[0] == r[1] and (len(r[0]), r[0][:1]))(f(*a, **k))
ok('GR1, 35 and 85 mm; ER, 14 mm: the old code with the numbers of 497', all(same(*a) and same(*a)[0] == 1 for a in (('3', 3), ('5', 3), ('4', 0), ('3', 0)))); ok('GR3, SR, 12 MP, 200 mm, x96_stripe283_off.txt: nothing, as in 497', all(same(*a, **k) and same(*a, **k)[0] == 0 for a, k in ((('4', 2), {}), (('4', 1), {}), (('4', 3), {'full': 0}), (('9', 3), {}), (('4', 3), {'files': ('x96_stripe283_off.txt',)}))))
ok('off file: the old code', f('4', 3, files=('x96_fast498_off.txt',))[1] == o); v = Fix(D[1], '4', 3, lib=False); ok('library missing: the old code, said once', v.go() == o and v.go() == o and sum('X96_498' in x for x in v.log) == 1)
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
