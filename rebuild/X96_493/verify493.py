"""Host check for X96_493. python3 -I verify493.py XENIUS_X96_492_UNSIGNED.apk XENIUS_X96_493_UNSIGNED.apk apktool.jar        (needs a JDK)
 1. The package: only classes4.dex and classes5.dex differ, same order, nothing lost.
 2. Our photo and viewfinder code is that of 492, letter by letter, except the start line; in classes4 one class differs, r2.a, and only by the question at the start of c.
 3. LMC's reader is asked for in two places, the saved photo and the viewfinder: both get the new table."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
A, B, JAR = sys.argv[1], sys.argv[2], Path(sys.argv[3]).resolve(); R = Path(__file__).resolve().parent.parent; bad = 0


def ok(what, good):
    global bad; bad += not good; print('%-6s %s' % ('ok' if good else 'WRONG', what))


def java(*a): subprocess.run([str(x) for x in a], check=True, env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')})
def lines(p): return [l.strip() for l in p.read_text().split('\n') if l.strip()]


a, b = ZipFile(A), ZipFile(B); x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in (a, b))
ch = [q[0] for p, q in zip(x, y) if p != q]; ok('package: %d entries, same order, changed: %s' % (len(y), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y] and ch == ['classes4.dex', 'classes5.dex']); ok('every entry can be read', b.testzip() is None)
raw = open(B, 'rb'); al = []
for i in b.infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al)
with tempfile.TemporaryDirectory() as t:
    t = Path(t); java('javac', '-cp', JAR, '-d', t / 'c', R / 'X96_467/Asm.java', R / 'X96_489/Asm28.java'); run = ['java', '-Xmx3g', '-cp', '%s:%s' % (JAR, t / 'c')]
    for z, n in ((a, 'a'), (b, 'b')):
        for d in '45': (t / (n + d + '.dex')).write_bytes(z.read('classes%s.dex' % d)); java(*run, 'Asm28' if d == '4' else 'Asm', 'd', t / (n + d + '.dex'), t / (n + d))
    for d, want, add in (('5', ['acquire'], ['X96Cube493']), ('4', ['r2/a'], [])):
        p, q = ({str(f.relative_to(t / (n + d)))[:-6]: f for f in (t / (n + d)).rglob('*.smali')} for n in 'ab'); same = sum(p[k].read_bytes() == q[k].read_bytes() for k in p if k in q)
        ok('classes%s: %d classes unchanged, changed: %s, new: %s' % (d, same, ', '.join(want), ', '.join(add) or 'none'), sorted(k for k in p if k not in q or p[k].read_bytes() != q[k].read_bytes()) == want and sorted(set(q) - set(p)) == add)
    p, q = lines(t / 'a5/acquire.smali'), lines(t / 'b5/acquire.smali'); c = [(i, j) for i, j in zip(p, q) if i != j]; ok('acquire: %d lines, one differs, a text' % len(q), len(p) == len(q) and len(c) == 1 and all(s.startswith('const-string') for s in c[0]))
    p, q = ([re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l) for l in lines(t / n / 'r2/a.smali')] for n in ('a4', 'b4')); i = next(k for k, l in enumerate(q) if 'LX96Cube493;->c(' in l)
    ok('r2.a.c: asks first, returns a picture when there is one, else goes on as before', q[i - 2].startswith('.method public static c(') and q[i:i + 5] == ['invoke-static/range {p0 .. p0}, LX96Cube493;->c(Ljava/lang/String;)Landroid/graphics/Bitmap;', 'move-result-object v0', 'if-eqz v0, :cond', 'return-object v0', ':cond'] and q[:i] + q[i + 5:] == p)
    use = sorted('%s.%s' % (f.stem, m) for d in ('b4', 'b5') for f in (t / d).rglob('*.smali') if f.stem != 'a' for m in re.findall(r'^\.method [^\n]*?(\w+)\((?:(?!^\.end method).)*?Lr2/a;->c\(', f.read_text(), re.S | re.M)); ok('asked for by: ' + ', '.join(use), use == ['LutHelper.getCachedLutBitmap', 'X96Lut492.read'])
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
