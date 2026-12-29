"""Host check for X96_497. python3 -B verify497.py XENIUS_X96_496_UNSIGNED.apk XENIUS_X96_497_UNSIGNED.apk apktool.jar        (needs a JDK, numpy, unicorn)
 1. The package: classes5.dex differs, libx96fin497.so is new at the end, everything else is the same, in the same place.
 2. All code of classes5 is that of 496, letter by letter, except: start line, two calls in acquire.rg, one in acquire.apply; X96Uw497 and X96Glow497 are new.
 3. acquire.rg from both finished APKs runs in ../X96_467/smalivm.py with the real ARM libraries (unicorn), 12 and 50 MP: which lens gets what, in which order, off files, library missing, no thread, unknown picture;
    where 497 has nothing to do: the same calls with the same numbers and the same picture as in 496.
 4. When the warm light step runs: light at the press, daylight, DCG, 200 mm, an old press."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_497/test'), str(R / 'X96_467')]; APK, JAR = sys.argv[1:3], Path(sys.argv[3]).resolve(); bad = 0
import numpy as np
import smalivm
from smalivm import Obj, JThrow
import native497 as N
from native497 import Lib
T, SOFT, TBIN, FIN = 'Java_TemporalBinning_00024N_', 'lib/arm64-v8a/libx96soft496.so', 'lib/arm64-v8a/libtbin.so', 'lib/arm64-v8a/libx96fin497.so'; AT = N.A + 0x10000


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


tmp = tempfile.TemporaryDirectory(); W = Path(tmp.name); java('javac', '-cp', JAR, '-d', W / 'c', R / 'X96_467/Asm.java'); Z = [ZipFile(p) for p in APK]; S = []
for i, z in enumerate(Z): x = W / ('%d.dex' % i); x.write_bytes(z.read('classes5.dex')); S.append(x.with_suffix('')); java('java', '-Xmx3g', '-cp', '%s:%s' % (JAR, W / 'c'), 'Asm', 'd', x, S[i])

# 1
x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in Z); ch = [q[0] for p, q in zip(x, y) if p != q]
ok('package: %d entries and one new, changed: %s' % (len(x), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y[:-1]] and y[-1][0] == FIN and ch == ['classes5.dex']); ok('every entry reads back', Z[1].testzip() is None)
raw = open(APK[1], 'rb'); al = []
for i in Z[1].infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al)

# 2
a, b = S; names = lambda d: {p.name for p in d.glob('*.smali')}; ok('classes: two new', names(b) - names(a) == {'X96Uw497.smali', 'X96Glow497.smali'} and not names(a) - names(b)); df = sorted(n for n in names(a) if lines(a / n) != lines(b / n)); ok('classes that differ: ' + ', '.join(df), df == ['acquire.smali'])
p, q = methods(a / 'acquire.smali'), methods(b / 'acquire.smali'); m = sorted(k.split('(')[0] for k in p if p[k] != q.get(k)); ok('methods of acquire that differ: ' + ', '.join(m), m == ['apply', 'rg', 'run'] and set(p) == set(q))
def left_out(k, *new):
    """the lines of 497's method without the new ones = 496's"""
    f = lambda t: [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in t.split('\n') if l.strip()]; o, n = ([v for h, v in d.items() if h.startswith(k + '(')][0] for d in (p, q)); o, n = f(o), f(n)
    for x in new: assert n.count(x[0]) == 1, x; i = n.index(x[0]); assert n[i:i + len(x)] == list(x), n[i:i + len(x)]; del n[i:i + len(x)]
    return o == n
ok('rg: only the two calls', left_out('rg', ('invoke-static/range {v3 .. v10}, LX96Uw497;->go(JIIIIII)I', 'move-result v1', 'if-gez v1, :cond'), ('invoke-static/range {v3 .. v10}, LX96Glow497;->go(JIIIIII)V',))); ok('apply: only the one call', left_out('apply', ('invoke-static {}, LX96Glow497;->press()V',)))


# 3
def so(i, n): f = W / ('%d_%s' % (i, n.split('/')[-1])); f.write_bytes(Z[i].read(n)); return Lib(f)
class Pic(smalivm.VM):
    """acquire.rg with a real picture. libx96hl382 (14 mm correction of 445) is only written down: name and numbers. The noise reduction of the graphics chip is left out, its call written down"""
    def __init__(s, d, libs, lens='3', files=(), lib=True, dcg=None, light=(10000000, 277), full=True, cam=None, thread=1):
        super().__init__(d); s.libs, s.files, s.lib, s.full, s.thread, s.log, s.said, s.pic = libs, set(files), lib, full, thread, [], [], None; s.now = 1000000; s.p = {'X96ID': lens, 'X96CAM': cam or lens, 'X96VET': smalivm.Box('Long', light[0]), 'X96VISO': smalivm.Box('Integer', light[1])}
        if dcg: s.p['X96DCG339'] = dcg
        for k in [k for k in s.m if re.match(r'LX96(Soft496|Uw497|Glow497);-><clinit>', k)]: s.call(k)
    def compile(s, k):
        """a range over a parameter register: the simulator knows only one name for a register"""
        c = super().compile(k); s.m[k][3] = c = ([(o, [int(x[1:]) if isinstance(x, str) and re.fullmatch(r'v\d+', x) else x for x in a], ref) for o, a, ref in c[0]],) + tuple(c[1:]); return c
    def native(s, l, n, v): l.u.mem_write(AT, s.pic.tobytes()); r = l.call(n, 0, 0, *v); s.pic = np.frombuffer(bytes(l.u.mem_read(AT, s.pic.size)), np.uint8).reshape(s.pic.shape); return r
    def invoke(s, kind, cls, sig, name, params, ret, v):
        h, w = s.pic.shape[:2] if s.pic is not None else (0, 0)
        if cls == 'Lcom/google/googlex/gcam/InterleavedImageU8;': return 5
        if 'GcamModuleJNI' in cls: return {'data': AT, 'width': w, 'height': h, 'x_stride': 3, 'y_stride': 3 * w, 'c_stride': 1, 'channels': 3}.get(name.split('U8_', 1)[-1], 7)
        if 'native' in s.m.get(cls + '->' + sig, ('',))[0] and cls in ('LTemporalBinning$N;', 'LX96Soft496;', 'LX96Uw497;', 'LX96Glow497;'):
            c = cls[1:-1].split('$')[0]; s.said.append((c + '.' + name, tuple(x for x in v)))
            if c == 'TemporalBinning': return 3072 if name == 'c' else s.libs[TBIN].call(T + name, 0, 0, *v) if name in 'ht' else None if name == 'n' else s.native(s.libs[TBIN], T + name, v)
            if not s.lib and '497' in c: raise JThrow('Ljava/lang/UnsatisfiedLinkError;', name)
            return s.native(s.libs[SOFT if '496' in c else FIN], 'Java_%s_%s' % (c, name), v) if name != 'said' else s.libs[FIN].call('Java_X96Uw497_said', 0, 0, *v)
        if cls == 'Ljava/lang/System;':
            if name == 'getProperties': return s
            if name == 'loadLibrary':
                s.said.append(('load', tuple(v)))
                if not s.lib and v[0] == 'x96fin497': raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'dlopen failed: library "lib%s.so" not found' % v[0])
                return
        if name in ('get', 'put', 'remove') and v and v[0] is s: k = s.p.get(v[1]); s.p.update({v[1]: v[2]} if name == 'put' else {}); return k
        if cls == 'Ljava/lang/Thread;' or cls == 'LX96Uw497;' and name in ('start', 'join') and 'static' not in kind:
            if name == '<init>':
                if s.thread == 0: raise JThrow('Ljava/lang/OutOfMemoryError;', 'pthread_create failed')
                v[0].f['run'] = v[1]; return
            if name == 'start': v[0].f['late'] = s.thread == 2; s.said.append(('thread', ())); return None if s.thread == 2 else s.call('LX96Uw497;->run()V', v[0].f['run'])         # 1: the helper is through at once, 2: it starts when we wait for it
            if name == 'join':
                if v[0].f.pop('late', None): s.call('LX96Uw497;->run()V', v[0].f['run'])
                if s.thread == 3 and not v[0].f.get('cut'): v[0].f['cut'] = 1; raise JThrow('Ljava/lang/InterruptedException;', '')
                return
            if name == 'currentThread': return Obj('Ljava/lang/Thread;')
            if name == 'interrupt': s.said.append(('interrupted', ())); return
        if cls == 'Lacquire;' and name in ('lg', 'flag154', 'on', 'crg212', 'sqlog217', 'he200'):
            if name == 'crg212': s.said.append(('noise reduction', tuple(v)))
            return s.log.append(v[0]) if name == 'lg' else int(v[0] in s.files) if name == 'flag154' else int(s.full) if name == 'on' else 0
        if cls == 'LX96Lift154;': s.said.append(('shadow curve', tuple(v))); return 0
        if cls == 'Landroid/os/SystemClock;': return s.now * (1000000 if 'Nanos' in name else 1)
        if cls == 'Ljava/lang/StringBuilder;' and name == '<init>' and params == ['Ljava/lang/String;']: v[0].f['d'] = v[1]; return
        if cls == 'Ljava/lang/StringBuilder;' and name == 'append' and params == ['F']: v[0].f['d'] = v[0].f.get('d', '') + '%.2f' % smalivm.b2f(v[1]); return v[0]
        if cls + '->' + sig in s.m: return s.call(cls + '->' + sig, *v)
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def run(s, pic): s.pic, s.log, s.said = pic.copy(), [], []; s.call('Lacquire;->rg(Lcom/google/googlex/gcam/InterleavedImageU8;)V', Obj('Lcom/google/googlex/gcam/InterleavedImageU8;')); assert not any('rg failed' in x for x in s.log), s.log; return s.pic
    def names(s): return [n for n, _ in s.said]


L = [{k: so(i, k) for k in (TBIN, SOFT)} for i in (0, 1)]; L[1][FIN] = so(1, FIN); rng = np.random.default_rng(3); H = 1024; full = {}
for w in (4096, 8192):
    s_ = N.scene(w, H, w / 4096); a = N.drawn(s_, 1, 0, (1, 1), 1); x0 = w // 2 - 200; g = np.exp(-((np.mgrid[0:400, 0:400] - 200) ** 2).sum(0) / 90 ** 2)[..., None]; a[300:700, x0:x0 + 400] = np.clip(g * np.array([300, 262, 190]) + (1 - g) * 40, 0, 255).astype(np.uint8); full[w] = a      # a scene with a lamp in it
OWN = [('X96Uw497.start', None), ('X96Uw497.step', (0, 1)), ('X96Uw497.step', (0, 0)), ('X96Uw497.step', (1, 0)), ('X96Uw497.step', (2, 1)), ('X96Uw497.step', (2, 0)), ('X96Uw497.step', (3, 0)), ('X96Uw497.step', (4, 1)), ('X96Uw497.step', (4, 0))]
def steps(v): return [(n, x if n.endswith('step') else None) for n, x in v.said if n in ('X96Uw497.start', 'X96Uw497.step')]
def order(v): n = [x for x in v.names() if x not in ('load', 'thread', 'X96Uw497.said', 'TemporalBinning.h', 'TemporalBinning.t')]; return n
def old_calls(v): return [x for x in v.said if '497' not in x[0] and x != ('load', ('x96fin497',)) and x[0] != 'thread']
for w, name in ((4096, '12 MP'), (8192, '50 MP')):
    a = full[w]; v6 = Pic(S[0], L[0], '4'); o = v6.run(a); v7 = Pic(S[1], L[1], '4'); n = v7.run(a); t = [i for i, x in enumerate(v7.names()) if x == 'noise reduction'][0]
    ok('%s, 14 mm: 497 does the correction itself, 445 is not asked, its library not loaded' % name, steps(v7) == OWN and 'TemporalBinning.c' not in v7.names() and ('load', ('x96hl382',)) not in v7.said and 'TemporalBinning.c' in v6.names() and 'X96HL382' not in v7.p and v7.names().count('thread') == 3)
    ok('%s, 14 mm: order: highlights, colours and lens, noise reduction, warm light, shadow curve' % name, order(v7) == ['TemporalBinning.y', 'X96Soft496.top'] * ('X96Soft496.top' in order(v7)) + ['TemporalBinning.y'] * ('X96Soft496.top' not in order(v7)) + [x[0] for x in OWN] + ['noise reduction', 'X96Glow497.warm', 'shadow curve'], ' > '.join(dict.fromkeys(order(v7))))
    print('       ' + '\n       '.join(x for x in v7.log if 'X96_497' in x)); same = []
    for th in (0, 2, 3): v = Pic(S[1], L[1], '4', thread=th); same.append((v.run(a) == n).all() and sorted(steps(v), key=str) == sorted(OWN, key=str)); same.append((v.names().count('interrupted') == 3) == (th == 3))
    ok('%s, 14 mm: no thread to be had, a late thread, interrupted while waiting: the same picture' % name, all(same)); v = Pic(S[1], L[1], '4', files=('x96_uwca497_off.txt', 'x96_glow497_off.txt')); q = v.run(a); ok('%s, 14 mm, both off files: picture, calls and numbers of 496' % name, (q == o).all() and v.said == v6.said and [x for x in v.log if '497' not in x] == v6.log and not [x for x in v.log if '497' in x])
    v = Pic(S[1], L[1], '4', lib=False); q = v.run(a); k, c = v.log[:], old_calls(v); v.run(a); ok('%s, 14 mm, library missing: picture and calls of 496, one line in the log, once' % name, (q == o).all() and c == v6.said and sum('X96_497' in x for x in k) == 1 and not any('X96_497' in x for x in v.log), [x for x in k if 'X96_497' in x][0])
    v = Pic(S[1], L[1], '4', files=('x96_uwldc445_off.txt',)); u = Pic(S[0], L[0], '4', files=('x96_uwldc445_off.txt',)); v.run(a); u.run(a); ok('%s, 14 mm, correction switched off as before (x96_uwldc445_off.txt): 497 does not start either' % name, not steps(v) and old_calls(v) == u.said)
    for lens in '359':
        v, u = Pic(S[1], L[1], lens), Pic(S[0], L[0], lens); q, r = v.run(a), u.run(a); d = q.astype(int) - r; ok('%s, lens %s: nothing of the 14 mm step, the calls of 496, warm light changes the lamp only' % (name, lens), not steps(v) and old_calls(v) == u.said and v.names().count('X96Glow497.warm') == 1 and (d != 0).any() and not d[:, :x0 // (8192 // w) if w == 8192 else w // 2 - 230].any())
b = full[4096][:1022]; v, u = Pic(S[1], L[1], '4'), Pic(S[0], L[0], '4'); q, r = v.run(b), u.run(b); ok('14 mm, a picture our library does not know: as in 496', [x[0] for x in steps(v)] == ['X96Uw497.start'] and old_calls(v)[:len(u.said) - 1] == u.said[:-1], [x for x in v.log if 'X96_497 14' in x][0])

# 4
a = full[4096][:, 1500:2600].copy(); PR = 'LX96Glow497;->press()V'
def did(v): return 'X96Glow497.warm' in v.names()
def shot(at_press, later, lens='3', wait=5000, **k):
    v = Pic(S[1], L[1], lens, light=at_press, **k); v.pic = None; v.call(PR); v.now += wait; v.p['X96VET'], v.p['X96VISO'] = smalivm.Box('Long', later[0]), smalivm.Box('Integer', later[1]); v.run(a); return did(v), v.log
DAY, EVE = (1900000, 50), (10000000, 277); D8 = (1900000, 400), (10000000, 2216)
R_ = {'evening': (shot(EVE, EVE)[0], True), 'daylight': (shot(DAY, DAY)[0], False), 'evening, phone turned to a window afterwards': (shot(EVE, DAY)[0], True), 'daylight, phone put on the table afterwards': (shot(DAY, EVE)[0], False), 'pressed more than two minutes ago: the light now counts': (shot(DAY, EVE, wait=130000)[0], True),
      'DCG by day (ISO told eight times too high)': (shot(D8[0], D8[0], dcg='3', full=False)[0], False), 'DCG in the evening': (shot(D8[1], D8[1], dcg='3', full=False)[0], True), 'DCG 200 mm, ISO is right there': (shot(EVE, EVE, '9', dcg='9', full=False)[0], True), '200 mm by its other name': (shot(EVE, EVE, '5', dcg='5', full=False, cam='9')[0], True), '12 MP without DCG': (shot(EVE, EVE, full=False)[0], True), 'off file': (shot(EVE, EVE, files=('x96_glow497_off.txt',))[0], False)}
for k, (g, w) in R_.items(): ok('4 warm light, %s: %s' % (k, 'runs' if w else 'does not run'), g == w)
print('       ' + '\n       '.join(x for x in shot(DAY, DAY)[1] + shot(D8[1], D8[1], dcg='3', full=False)[1] if 'X96_497' in x))
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
