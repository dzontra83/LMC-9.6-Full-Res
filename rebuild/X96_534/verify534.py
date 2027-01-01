"""Host check for X96_534, on the classes of the finished package.
 1. Text: against 533 the two classes of the sliders, the shader's text, the start line, the library.
 2. The crash of 533: java/test/Crash534.java with 533's sources dies as in his report, with these it does not.
 3. The button and the card: java/test/walk/Walk534.java (taps, drags, back, video, other lenses with the card open, the phone turned, another app in front, in any order) runs on the Java machine from java/src and on the phone model with the classes of the package; both must draw, log and keep the same, bit for bit. So do the colours of the still.
 4. The viewfinder, X96Lut492.next: FILTERS on and off, sliders on and off, video, a GPU step that failed, a table that is not read yet; the numbers for the shader.
 5. The photo: every press keeps its values, in order; all at 0: the picture is not touched; pieces, log, unknown pictures, errors; the off file; values kept by 533.
python3 verify534.py XENIUS_X96_533_UNSIGNED.apk XENIUS_X96_534_UNSIGNED.apk      (needs javac and java). The colours themselves: test/colour534.py; how it looks: java/test/run534.sh"""
import difflib, math, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ME = Path(__file__).resolve().parent; R = ME.parent.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'tools/dex/test'), str(R / 'tools/dex')]
import javack
from pysmali import PyDex
M = javack.model(R); f2b, b2f, d2b, b2d, Obj, Box, Arr, JThrow = (getattr(M, n) for n in ('f2b', 'b2f', 'd2b', 'b2d', 'Obj', 'Box', 'Arr', 'JThrow')); bad = 0
NEW = ('X96Back533', 'X96Look533', 'X96Panel533'); K, U = 'LX96Look533;->', 'LX96Lut492;->'


def ok(n, y, got=''):
    global bad; print('ok    ' if y else 'WRONG ', n, '' if y else str(got)[:1500]); bad += not y
def methods(s): return {m[1]: [re.sub(r':\w+', ':', l.strip()) for l in m[2].split('\n') if l.strip()] for m in re.finditer(r'^\.method ([^\n]*)\n(.*?)^\.end method', s, re.M | re.S)}


class Java(M.VM):
    """java.lang and java.util as far as these classes use them"""
    def __init__(s, folder):
        super().__init__(folder); s.static = {k: v for k, v in s.static.items()}
        for k in sorted(s.m, key=lambda k: ('X96' in k or 'Walk' in k, k)):
            if k.endswith('-><clinit>()V'): s.call(k)
    def api(s, cls, name, params, ret, v, sig):
        c = cls.strip('L;'); k = c.split('/')[-1] + '.' + name; d = v[0].f.get('d') if v and isinstance(v[0], Obj) else None
        if c == 'java/lang/Math':
            t = params[0]; x = [b2f(i) if t == 'F' else b2d(i) if t == 'D' else i for i in v]
            if name == 'round': return math.floor(x[0] + .5)
            r = {'max': lambda: max(x), 'min': lambda: min(x), 'abs': lambda: abs(x[0]), 'pow': lambda: math.pow(*x)}[name](); return f2b(r) if t == 'F' else d2b(r) if t == 'D' else r
        if k in ('Float.floatToIntBits',): return v[0]
        if name == '<init>':
            if c == 'java/util/ArrayDeque': v[0].f['d'] = []; return
            if c == 'java/lang/StringBuilder' and params == ['Ljava/lang/String;']: v[0].f['d'] = v[1]; return
            if c == 'java/lang/Enum': v[0].f['msg'] = v[1]; return
            if c.endswith('Exception'): v[0].f['msg'] = v[1] if len(v) > 1 else None; return
            if c == 'java/lang/Thread': return
        if c == 'java/lang/StringBuilder' and name == 'append' and params == ['C']: v[0].f['d'] += chr(v[1]); return v[0]
        if name == 'clone' and isinstance(v[0], Arr): a = Arr(v[0].t, 0); a.a = list(v[0].a); return a
        if k == 'System.arraycopy': v[2].a[v[3]:v[3] + v[4]] = v[0].a[v[1]:v[1] + v[4]]; return
        if isinstance(d, dict) and name == 'getOrDefault': return d.get(v[1], v[2])
        if isinstance(d, list) and name == 'addAll': d.extend(v[1].f['d']); return 1
        if isinstance(d, dict) and name == 'putAll': d.update(v[1].f['d']); return
        return super().api(cls, name, params, ret, v, sig)


def text(a, b):
    za, zb = ZipFile(a), ZipFile(b); x, y = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (za, zb)); ok('package: changed classes5 and lib/arm64-v8a/libx96look533.so, nothing else', set(x) == set(y) and {k for k in x if x[k] != y[k]} == {'classes5.dex', 'lib/arm64-v8a/libx96look533.so'})
    P, Q = (PyDex(z.read('classes5.dex')) for z in (za, zb)); ch = []
    for k in Q.K:
        p, q = methods(P.text(k.type)), methods(Q.text(k.type)); m = [n for n in set(p) | set(q) if p.get(n) != q.get(n)]
        if m: ch.append(k.type)
        if k.type in ('LX96Lut492;', 'Lacquire;'): d = [l for n in m for l in difflib.unified_diff(p[n], q[n], n=0, lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---')]; ok('   %s one text: %s ...' % (k.type, d[1][:95]), len(d) == 2 and all('const-string' in l for l in d) and len(m) == 1)
    ok('classes5: changed %s' % ', '.join(ch), sorted(ch) == ['LX96Look533;', 'LX96Lut492;', 'LX96Panel533;', 'Lacquire;']); return {('b', '5'): Q}


def crash(t):
    jt = ME / 'java/test'; r = []
    for n in ('X96_533', 'X96_534'):
        c = t / n; c.mkdir(); subprocess.run(['javac', '-nowarn', '-Xlint:none', '-d', c] + list((jt / 'fake').rglob('*.java')) + list((ME.parent / n / 'java/src').glob('*.java')) + [jt / 'Test534.java', jt / 'Crash534.java'], check=True, capture_output=True); r.append(subprocess.run(['java', '-cp', c, 'Crash534'], check=True, capture_output=True, text=True).stdout)
    ok('the crash: 533 dies in the walk over the views, when the window goes and when the screen is thrown away, as in his report', r[0].count('NullPointerException') == 2 and '.window(' in r[0] and '.tree(' in r[0] and 'fine' not in r[0], r[0]); ok('   534 does not', r[1].count('fine') == 2 and 'Exception' not in r[1] and r[1].count('card open: true') == 2, r[1])


def walk(D, t):
    """the made-up phone is translated too; the three classes under test come out of the package"""
    jt = ME / 'java/test'; src = [p for p in (jt / 'fake').rglob('*.java') if p.name != 'Canvas.java'] + list((jt / 'walk').rglob('*.java')) + list((ME / 'java/src').glob('*.java')); c = t / 'c'; c.mkdir()
    subprocess.run(['javac', '-nowarn', '-Xlint:none', '--release', '8', '-XDstringConcat=inline', '-g:none', '-d', c] + src, check=True, capture_output=True); box = t / 'box'; box.mkdir()
    for p in c.rglob('*.class'):
        n, s = javack.java2smali.smali(p.read_bytes())
        if n[1:-1] not in NEW: (box / (n[1:-1].replace('/', '_') + '.smali')).write_text(s)
    for n in NEW: (box / (n + '.smali')).write_text(D['b', '5'].text('L%s;' % n))
    total = 0; seen = set(); g = []
    for first, n in ((1, 120), (2, 120), (3, 120), (4, 120), (5, 120), (6, 120)):
        j = subprocess.run(['java', '-cp', c, 'Walk534', str(n), str(first)], check=True, capture_output=True, text=True).stdout.split('\n'); v = Java(box); o = v.call('LWalk534;->go(II)Ljava/lang/String;', n, first).split('\n'); total += len(j); seen |= {k.split('->')[1].split('(')[0] for k in v.count if k.startswith('LX96Panel533;')}
        o[-1] += v.call('LWalk534;->colours()Ljava/lang/String;') if first == 1 else ''; j[-1] = j[-1] if first == 1 else ''
        if first == 1: x, y = ([int(i) for i in q[-1].split()] for q in (j, o)); ok('the still: 680 colours, the package against the Java machine: at most %d of 65535' % max(abs(p - q) for p, q in zip(x, y)), len(x) == len(y) == 2040 and max(abs(p - q) for p, q in zip(x, y)) <= 1); j.pop(); o.pop()
        if j != o: g.append([i for i in range(min(len(j), len(o))) if j[i] != o[i]][:1] and next((i, j[i], o[i]) for i in range(min(len(j), len(o))) if j[i] != o[i]))
        say = [l for l in o if l.startswith('X96_533')]; g += [l for l in say if 'Exception' in l or 'Error' in l]
    ok('720 steps of somebody who touches everything: %d lines drawn, touched, logged, the same on both' % total, not g, g[:3]); W = {m.split('(')[0].split()[-1] for m in methods((box / 'X96Panel533.smali').read_text())}; ok('   every method of the card was used', not W - seen, W - seen)


class Cam(Java):
    """the viewfinder step and the photo step with what the phone gives them"""
    def __init__(s, folder, files=(), kept=None):
        s.files, s.kept, s.lines, s.shows, s.parts, s.t, s.broken, s.threads, s.gl, s.loaded = files, dict(kept or {}), [], [], [], 10_000_000, '', [], [], []; super().__init__(folder); s.static['Lmod/lens/mdmitriev/AuxButtonsLayout;->GetMode:I'] = 0
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'LX96Lut492;' and name == 'show': s.shows.append((v[2], b2f(v[3]))); return Obj('LX96Lut492$Out;', hb='swapped')
        if cls == 'LX96Lut492;' and name == '<init>': return
        if cls == 'LX96Lut492;' and name == 'ask': return None
        if cls == 'Lows;': return
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def android(s, c, name, params, ret, v, sig):
        k = c.split('/')[-1] + '.' + name
        if k == 'acquire.flag154': return int(v[0] in s.files)
        if k == 'acquire.lg': s.lines.append(v[0]); return
        if k == 'SystemClock.elapsedRealtime': return s.t
        if k == 'ActivityThread.currentApplication': return Obj('Landroid/app/Application;')
        if name == 'getSharedPreferences': return Obj('Landroid/content/SharedPreferences;') if s.broken != 'settings' else s.oops()
        if k == 'SharedPreferences.getInt': return s.kept.get(v[1], v[2])
        if k == 'SharedPreferences.edit': return Obj('Landroid/content/SharedPreferences$Editor;', e={})
        if name == 'putInt': v[0].f['e'][v[1]] = v[2]; return v[0]
        if name == 'apply': s.kept.update(v[0].f['e']); return
        if k == 'ByteBuffer.allocateDirect': return Obj('Ljava/nio/ByteBuffer;', n=v[0])
        if k == 'System.loadLibrary':
            s.loaded.append(v[0])
            if s.broken == 'library': raise JThrow('Ljava/lang/UnsatisfiedLinkError;', 'a test')
            return
        if name == 'part': s.parts.append(tuple(v)); return v[3] - v[2]
        if name == 'start':
            if s.broken == 'threads': raise JThrow('Ljava/lang/OutOfMemoryError;', 'a test')
            s.threads.append(v[0]); s.call(s.find(v[0].cls, 'run()V'), v[0]); return
        if name == 'join': return
        if k == 'GLES30.glGetUniformLocation': return {'e0': 5, 'e1': 6}[v[1]]
        if k.startswith('GLES30.glUniform'): s.gl.append((v[0], [round(b2f(x), 6) for x in v[1:]])); return
        raise NotImplementedError(c + '.' + name + sig)
    def oops(s): raise JThrow('Ljava/lang/IllegalStateException;', 'a test')
    def sget(s, ref): return s.static.setdefault(ref, 0) if ref.endswith(':I') else super().sget(ref)
    def put(s, *v):
        for i, x in enumerate(v): s.call(K + 'set(II)Z', i, x)


def camera(D, t):
    f = t / 'cam'; f.mkdir(); [(f / (n + '.smali')).write_text(D['b', '5'].text('L%s;' % n)) for n in ('X96Look533', 'X96Lut492')]; tab = Obj('Ljava/nio/ByteBuffer;', n='his LUT'); N = U + 'next(Landroid/hardware/HardwareBuffer;Lows;)Landroid/hardware/HardwareBuffer;'
    g = []; n = 0
    for lut in ('off', 'on', 'not read yet', 'another one is read'):
        for sl in ((0,) * 7, (4, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, -1, 0, 0), (0, 0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0, -20)):
            for mode in (0, 1, 6, 2, 3, 10):
                for dead in (0, 1):
                    c = Cam(f); c.static[U + 'dead:Z'] = dead; c.static[U + 'name:Ljava/lang/String;'] = '' if lut == 'off' else 'a.cube'; c.static[U + 'tab:Ljava/nio/ByteBuffer;'] = None if lut in ('off', 'not read yet') else tab; c.static[U + 'tabFor:Ljava/lang/String;'] = {'on': 'a.cube', 'another one is read': 'b.cube'}.get(lut); c.static[U + 'amount:F'] = f2b(.75); c.static['Lmod/lens/mdmitriev/AuxButtonsLayout;->GetMode:I'] = mode
                    c.put(*sl); a = c.call(N, 'his picture', Obj('Lows;')), [(x.f['n'], y) for x, y in c.shows]
                    n += 1; photo = mode in (0, 1, 6, 10); want = ('his picture', []) if dead or not photo or not any(sl) and lut != 'on' else ('swapped', [('his LUT', .75)] if lut == 'on' else [(64 ** 3 * 4, 0)])
                    if a != want: g.append((lut, sl, mode, dead, a, want))
    ok('viewfinder, %d cases (LUT, sliders, modes, failed before): all at 0 only his LUT, or the picture GCam brought; sliders alone: a table that is not looked at, strength 0' % n, not g, g[:3])
    c = Cam(f); c.put(4, -2, 20, -20, 7, 5, -6); c.call(K + 'draw(I)V', 1); ok('   numbers for the shader: %s' % c.gl, c.gl == [(5, [.35, -.1, .2, 1]), (6, [-1, 1, .25, -.3])], c.gl); c = Cam(f); c.call(K + 'draw(I)V', 1); ok('   all at 0: the shader leaves the colours alone', c.gl == [(5, [0, 0, 0, 0]), (6, [0, 0, 0, 0])], c.gl)
    # ---- the photo
    P, G = K + 'press()V', K + 'go(JIIIIII)V'; pic = (0x7000000000, 8160, 6120, 3, 24480, 1, 3)
    c = Cam(f); c.call(P); c.call(G, *pic); ok('a photo with all at 0: not touched, library not loaded, nothing in the log', not c.parts and not c.loaded and not c.lines, c.lines)
    c.put(4, -2); c.call(K + 'keep()V'); c.call(P); c.t += 4000; c.call(G, *pic); q = sorted(c.parts, key=lambda x: x[2]); ok('contrast +2.0, shadows -1.0: four pieces, every row once: %s' % [(x[2], x[3]) for x in q], [x[2] for x in q] == [0] + [x[3] for x in q][:3] and q[3][3] == 6120 and all(x[:2] + x[4:] == (pic[0], 8160, 24480, 4, -2, 0, 0, 0, 0, 0) for x in q) and c.loaded == ['x96look533']); ok('   log: ' + c.lines[-1], c.lines == ['X96_533 sliders: Contrast +2.0, Shadows -1.0', c.lines[-1]] and 'in the photo: Contrast +2.0, Shadows -1.0; 6120 of 6120 rows' in c.lines[-1]); ok('   kept for the next start: %s' % c.kept, Cam(f, kept=c.kept).call(K + 'get()[I').a == [4, -2, 0, 0, 0, 0, 0]); c = Cam(f, kept={'Contrast': 4, 'Shadows': -2, 'Saturation': 0, 'Vibrance': 3, 'Tint': 1}); ok('   what 533 kept is there, exposure and WB at 0', c.call(K + 'get()[I').a == [4, -2, 0, 3, 1, 0, 0]); c = Cam(f); c.put(0, 0, 0, 0, 0, 7, -9); c.call(P); c.call(G, *pic); ok('   exposure and WB alone reach the photo: ' + c.lines[-1], c.parts[0][5:] == (0, 0, 0, 0, 0, 7, -9) and 'Exposure +3.5, WB -4.5;' in c.lines[-1])
    c = Cam(f); got = []; want = []
    for i in range(5): c.put(i, 0, 0, 0, 0); c.call(P); c.t += 700; want.append(i)
    c.put(19, 0, 0, 0, 0)
    for i in range(5): c.parts.clear(); c.call(G, *pic); got.append(c.parts[0][5] if c.parts else 0)
    ok('five photos one after the other while the slider moves on: each gets what was seen when it was taken %s' % got, got == want); c.parts.clear(); c.call(G, *pic); ok('   a picture without a press: as the sliders stand', c.parts[0][5] == 19)
    c = Cam(f); c.put(3); c.call(P); c.t += 95000; c.put(9); c.call(P); c.call(G, *pic); ok('a photo that never came does not pass its values on (after 90 s)', c.parts[0][5] == 9); c = Cam(f); c.put(3); [c.call(P) for _ in range(40)]; ok('   at most 16 wait', len(c.static[K + 'shots:Ljava/util/ArrayDeque;'].f['d']) == 16)
    c = Cam(f); c.put(5); c.static['Lmod/lens/mdmitriev/AuxButtonsLayout;->GetMode:I'] = 2; c.call(P); c.call(G, *pic); ok('a mode where the viewfinder has no sliders: the photo has none either', not c.parts)
    c = Cam(f); c.put(5); c.call(P); c.call(G, pic[0], 8160, 6120, 4, 32640, 1, 4); ok('another kind of picture: left alone, a line: ' + c.lines[-1], not c.parts and 'not known' in c.lines[-1])
    for w in ('library', 'threads', 'settings'): c = Cam(f); c.broken = w; c.put(5); c.call(P); c.call(G, *pic); c.call(P); c.call(G, *pic); ok('what goes wrong, %s: %s' % (w, c.lines[:1]), (len(c.parts) == (0 if w == 'library' else 8)) and len(c.loaded) == 1 and (w != 'library' or 'without the sliders' in c.lines[0]), (c.parts, c.lines))
    c = Cam(f, ('x96_look533_off.txt',), {'Contrast': 9}); c.put(5, 5); c.call(P); c.call(G, *pic); ok('x96_look533_off.txt: all 0, nothing can be set, no button, photo untouched: %s' % c.lines, c.call(K + 'get()[I').a == [0] * 7 and c.call(K + 'gone()Z') == 1 and not c.parts and c.call(K + 'on()Z') == 0)
    c = Cam(f, kept={'Contrast': 999, 'Tint': -999}); ok('nonsense in the settings is cut to the ends', c.call(K + 'get()[I').a == [20, 0, 0, 0, -20, 0, 0])


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t: t = Path(t); D = text(*sys.argv[1:3]); crash(t); camera(D, t); walk(D, t)
    print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bad)
