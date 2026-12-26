"""Host check for X96_492. python3 -I verify492.py XENIUS_X96_491_UNSIGNED.apk XENIUS_X96_492_UNSIGNED.apk apktool.jar        (needs a JDK)
 1. The package: only classes2.dex and classes5.dex differ, same order, nothing lost.
 2. The code: our photo code is that of 491, letter by letter, except the start line; in classes2 one class differs, nrj, by the lines of patch492.py only.
 3. The step in nrj.u comes before anything else there, and its answer is the picture for all that follows; the camera session and the viewfinder surface are not touched at all.
 4. Everything X96Lut492 calls in the app exists there, static and public, with that signature."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
A, B, JAR = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve(); R = Path(__file__).resolve().parent.parent; bad = 0


def ok(what, good):
    global bad; bad += not good; print('%-6s %s' % ('ok' if good else 'WRONG', what))


def java(*a): subprocess.run([str(x) for x in a], check=True, env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')})
def lines(p): return [l.strip() for l in p.read_text().split('\n') if l.strip()]


a, b = ZipFile(A), ZipFile(B); x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in (a, b))
ch = [q[0] for p, q in zip(x, y) if p != q]; ok('package: %d entries, same order, changed: %s' % (len(y), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y] and ch == ['classes2.dex', 'classes5.dex']); ok('every entry can be read', b.testzip() is None)
raw = open(B, 'rb'); al = []
for i in b.infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al)
with tempfile.TemporaryDirectory() as t:
    t = Path(t); java('javac', '-cp', JAR, '-d', t / 'c', R / 'X96_467/Asm.java', R / 'X96_489/Asm28.java'); run = ['java', '-Xmx3g', '-cp', '%s:%s' % (JAR, t / 'c')]
    for z, n in ((a, 'a'), (b, 'b')):
        for d in '2345': (t / (n + d + '.dex')).write_bytes(z.read('classes%s.dex' % d)); (n == 'a' and d in '34') or java(*run, 'Asm28' if d in '234' else 'Asm', 'd', t / (n + d + '.dex'), t / (n + d))
    for d, want in (('5', ['acquire']), ('2', ['nrj'])):
        p, q = ({str(f.relative_to(t / (n + d)))[:-6]: f for f in (t / (n + d)).rglob('*.smali')} for n in 'ab'); new = sorted(set(q) - set(p)); same = sum(p[k].read_bytes() == q[k].read_bytes() for k in p if k in q)
        ok('classes%s: %d classes unchanged, changed: %s, new: %s' % (d, same, ', '.join(want), ', '.join(new) or 'none'), sorted(k for k in p if k not in q or p[k].read_bytes() != q[k].read_bytes()) == want and all(k.startswith('X96Lut492') for k in new) and bool(new) == (d == '5'))
    p, q = lines(t / 'a5/acquire.smali'), lines(t / 'b5/acquire.smali'); c = [(i, j) for i, j in zip(p, q) if i != j]; ok('acquire: %d lines, one differs, a text: %s...' % (len(q), c[0][1][:90]), len(p) == len(q) and len(c) == 1 and all(s.startswith('const-string') for s in c[0]))
    p, q = ((t / n / 'nrj.smali').read_text() for n in ('a2', 'b2')); L = 'LX96Lut492;->'; H, M = 'Landroid/hardware/HardwareBuffer;', 'Landroid/graphics/Bitmap;'
    add = ('    invoke-static {}, %sbegin()V\n\n' % L, '    invoke-static/range {p2 .. p3}, %slook(%sLows;)%s\n\n    move-result-object p2\n\n' % (L, H, H), '    invoke-static/range {p2 .. p2}, %sstill(%s)V\n\n' % (L, M)); s = q
    for l in add: assert s.count(l) == 1, l; s = s.replace(l, '')
    ok('nrj without the three added calls = 491', s == p)
    def m(name): return re.search(r'^\.method [^\n]*%s.*?^\.end method' % re.escape(name), q, re.S | re.M)[0]
    u = m('final u(Lprw;'); ok('nrj.u: the step is the first thing', re.match(r'\.method [^\n]*\n    \.locals 32\n\n' + re.escape(add[1]), u) is not None); r = u.split(add[1])[1]; ok('nrj.u: what follows asks this picture for its size and shows this one', r.count('/range {p2 .. p2}') == 3 and r.count('{v20 .. ') == 0 and r.count('move-object/from16 v20, p2') == 1 and r.count('nativeDisplayBuffer') == 1 and '{v18 .. v29}' in r and not re.search(r'(move|const|get|new)\S* p2[,\n]', r))
    e = m('final e(' + H); ok('nrj.e: the still is coloured just before it is returned', add[2] + '    return-object p2\n' in e); c = m('constructor <init>(Ljava/util/concurrent/Executor;'); ok('nrj: the LUT is read ahead when the pipeline is made', add[0] in c)
    use = set(); have = {}
    for f in (t / 'b5').glob('X96Lut492*.smali'): use |= set(re.findall(r'(invoke-static|invoke-virtual|invoke-direct|iget|sget|sput)(?:-\w+)*(?:/range)? \{?[^L]*(L[\w/$]+;)->(\S+)', f.read_text()))
    for k, c, n in sorted(use):
        if c.startswith(('Landroid/', 'Ljava/', 'LX96Lut492')): continue
        f = [t / d / (c[1:-1] + '.smali') for d in ('b2', 'b3', 'b4', 'b5') if (t / d / (c[1:-1] + '.smali')).exists()]; l = [x for x in f[0].read_text().split('\n') if x.startswith(('.method', '.field')) and x.split(' = ')[0].endswith(' ' + n)] if f else []; ok('%s%s  %s' % (c, n, ' '.join(l[0].split()[1:-1]) if l else 'MISSING'), len(l) == 1 and 'public' in l[0] and ('static' in l[0]) == (k in ('invoke-static', 'sget', 'sput')) and '.class public' in f[0].read_text())
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
