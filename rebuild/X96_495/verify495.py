"""Host check for X96_495. python3 -I verify495.py XENIUS_X96_494_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk apktool.jar        (needs a JDK)
 1. The package: only classes4.dex and classes5.dex differ, same order, nothing lost.
 2. All code is that of 494, letter by letter, except: start line, MyLutProcessor (the question at the start of awaitFileReady, one call in run).
 3. LMC's own MyLutProcessor from both APKs runs in ../X96_467/smalivm.py; the photo file gets its name after 0 to 30000 ms, or the LUT step fails."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
A, B, JAR = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve(); R = Path(__file__).resolve().parent.parent; bad = 0
sys.path.insert(0, str(R / 'X96_467')); sys.dont_write_bytecode = True
import smalivm
from smalivm import Obj, JThrow


def ok(what, good):
    global bad; bad += not good; print('%-6s %s' % ('ok' if good else 'WRONG', what))


def java(*a): subprocess.run([str(x) for x in a], check=True, env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')})
def lines(p): return [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in p.read_text().split('\n') if l.strip()]


class VM(smalivm.VM):
    def __init__(s, d, at, fail=0, off=False): super().__init__(d); s.t, s.at, s.fail, s.off, s.log, s.done, s.scan, s.tl, s.mt, s.err = 0, at, fail, off, [], 0, 0, None, 5, []; s.static['LX96Saved495;->STEP:I'] = 25; s.static['LX96Saved495;->STEPS:I'] = 800; s.static['LX96Saved495;->PAUSE:I'] = 1000; s.static['LX96Saved495;->waited:Ljava/lang/ThreadLocal;'] = Obj('Ljava/lang/ThreadLocal;')
    def invoke(s, kind, cls, sig, name, params, ret, v):
        n = cls.split('/')[-1]; n = n[1:] if n == 'Lacquire;' else n
        if n == 'File;':
            if name == '<init>': v[0].f['p'] = v[-1]; return
            return {'exists': lambda: int(s.t >= s.at), 'length': lambda: 9 * int(s.t >= s.at), 'getName': lambda: v[0].f['p'].split('/')[-1], 'getAbsolutePath': lambda: v[0].f['p'], 'getParent': lambda: '/DCIM', 'lastModified': lambda: s.mt * 1000, 'setLastModified': lambda: (setattr(s, 'mt', v[1] // 1000), 1)[1], 'delete': lambda: 1}[name]()
        if n == 'Thread;': s.t += v[0]; return
        if n == 'System;' and name == 'nanoTime': return s.t * 1000000
        if n == 'ThreadLocal;': r = s.tl; s.tl = {'get': r, 'set': v[-1], 'remove': None}[name]; return r if name == 'get' else None
        if n == 'acquire;': return int(s.off) if name == 'flag154' else s.log.append(v[0])
        if n == 'LutHelper;': return 1 if name[0] == 'g' and 'lut' in v[1] else 0 if name[0] == 'g' else s.lut()
        if n == 'LensValue;': return v[0]
        if n == 'Float;' and name == 'parseFloat': return smalivm.f2b(float(v[0]))
        if n == 'LutUtils;': return 'a.cube'
        if n == 'Pref;': return {'getKey': lambda: v[0], 'getStringValue': lambda: '0.9' if 'strength' in v[0] else '1'}.get(name, lambda: None)()
        if n == 'Log;': name in 'ew' and s.err.append(v[1:]); return 0
        if n in ('PreferenceManager;', 'Environment;'): return Obj('Lx;') if n[0] == 'P' else s.file('/sd')
        if n == 'MediaScannerConnection;': s.scan += 1; return
        if n == 'MyLutProcessor$1;': return
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def file(s, p): f = Obj('Ljava/io/File;'); f.f['p'] = p; return f
    def lut(s):
        if s.fail: s.fail -= 1; return 0
        s.done += 1; return 1
    def shot(s): C = 'Lcom/gcam/lut/processor/MyLutProcessor;'; s.call(C + '->run()V', Obj(C, mContext=Obj('Lc;'), imagePath='/DCIM/IMG.jpg')); return s.done, s.scan, s.t


a, b = ZipFile(A), ZipFile(B); x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in (a, b))
ch = [q[0] for p, q in zip(x, y) if p != q]; ok('package: %d entries, same order, changed: %s' % (len(y), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y] and ch == ['classes4.dex', 'classes5.dex']); ok('every entry can be read', b.testzip() is None)
raw = open(B, 'rb'); al = []
for i in b.infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al); M = 'com/gcam/lut/processor/MyLutProcessor'
with tempfile.TemporaryDirectory() as t:
    t = Path(t); java('javac', '-cp', JAR, '-d', t / 'c', R / 'X96_467/Asm.java', R / 'X96_489/Asm28.java'); run = ['java', '-Xmx3g', '-cp', '%s:%s' % (JAR, t / 'c')]
    for z, n in ((a, 'a'), (b, 'b')):
        for d in '45': (t / (n + d + '.dex')).write_bytes(z.read('classes%s.dex' % d)); java(*run, 'Asm28' if d == '4' else 'Asm', 'd', t / (n + d + '.dex'), t / (n + d))
    for d, want, add in (('5', ['acquire'], ['X96Saved495']), ('4', [M], [])):
        p, q = ({str(f.relative_to(t / (n + d)))[:-6]: f for f in (t / (n + d)).rglob('*.smali')} for n in 'ab'); same = sum(p[k].read_bytes() == q[k].read_bytes() for k in p if k in q)
        ok('classes%s: %d classes unchanged, changed: %s, new: %s' % (d, same, ', '.join(want), ', '.join(add) or 'none'), sorted(k for k in p if k not in q or p[k].read_bytes() != q[k].read_bytes()) == want and sorted(set(q) - set(p)) == add)
    p, q = lines(t / 'a5/acquire.smali'), lines(t / 'b5/acquire.smali'); c = [(i, j) for i, j in zip(p, q) if i != j]; ok('acquire: %d lines, one differs, a text' % len(q), len(p) == len(q) and len(c) == 1 and all(s.startswith('const-string') for s in c[0]))
    p, q = (lines(t / n / (M + '.smali')) for n in ('a4', 'b4')); i = next(k for k, l in enumerate(q) if '->on()Z' in l); add = q[i:i + 7]; q[i:i + 7] = []; c = [(i, j) for i, j in zip(p, q) if i != j]
    ok('MyLutProcessor: 7 lines at the start of awaitFileReady, one call in run', len(p) == len(q) and add[2] == 'if-eqz v0, :cond' and add[6] == ':cond' and len(c) == 1 and c[0][0].replace('Lcom/gcam/lut/processor/LutHelper;->applyLutToFile', 'LX96Saved495;->apply') == c[0][1])
    for n in 'ab': (t / ('m' + n)).mkdir(); (t / ('m' + n) / 'M.smali').write_bytes((t / (n + '4') / (M + '.smali')).read_bytes())
    (t / 'mb/X.smali').write_bytes((t / 'b5/X96Saved495.smali').read_bytes())
    for at in (0, 50, 290, 350, 900, 5000, 30000):
        o, v = VM(t / 'ma', at).shot(), VM(t / 'mb', at); r = v.shot(); ok('file there after %5d ms: 494 %-10s 495 %-10s %s' % (at, 'LUT' if o[0] else 'NO LUT', 'LUT' if r[0] else 'NO LUT', (v.log or v.err or ['-'])[-1]), o[0] == (at <= 300) and r[:2] == ((1, 1) if at < 20000 else (0, 0)) and (not r[0] or r[2] < at + 25))
    for f in (1, 2, 3):
        o, v = VM(t / 'ma', 50, f).shot(), VM(t / 'mb', 50, f); r = v.shot(); ok('LUT step fails %d x: 494 %-7s 495 %-7s %s' % (f, 'LUT' if o[0] else 'NO LUT', 'LUT' if r[0] else 'NO LUT', (v.log or v.err or ['-'])[-1]), o[0] == 0 and r[0] == (f < 3))
    v = VM(t / 'mb', 350, 0, True); r = v.shot(); ok('off file: as 494, NO LUT at 350 ms, no log', r == VM(t / 'ma', 350).shot() and not v.log); v = VM(t / 'mb', 50, 1, True); ok('off file: one try', v.shot() == VM(t / 'ma', 50, 1).shot() and not v.log)
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
