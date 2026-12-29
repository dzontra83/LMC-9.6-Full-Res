#!/usr/bin/env python3
"""X96_499 = X96_498 with a corrected libx96str498.so (native/str498.c) and a new start line (classes5: acquire.run); nothing else in the APK changes

Usage: python3 build499.py XENIUS_X96_498_UNSIGNED.apk XENIUS_X96_499_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import filecmp, os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch499 import STR, patch5
PARENT = {'classes.dex': '27835b833ff8', 'classes2.dex': '0ab032881aa8', 'classes4.dex': '435781fce25a', 'classes5.dex': 'cda4e8f89c9e', STR: 'b6beda9d3233', 'lib/arm64-v8a/libx96cfa187.so': 'f723ffc9a3b1', 'lib/arm64-v8a/libx96fin497.so': '064c18583af5'}


def files(d): return {str(p.relative_to(d)) for p in Path(d).rglob('*.smali')}
def differ(a, b): x, y = files(a), files(b); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'str.so'], check=True); so = (w / 'str.so').read_bytes()
        (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        for d in 'op': java(*run, 'd', w / 'old.dex', w / d)
        patch5(w / 'p'); java(*run, 'a', w / 'p', w / 'new.dex'); java(*run, 'd', w / 'new.dex', w / 'q'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8] and differ(w / 'o', w / 'q') == ['acquire.smali']
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if a[k] != b.get(k)}; assert ch == {'Lacquire;->run'} and set(a) == set(b), ch
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, STR: so}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in (x, y)); assert [i[0] for i in p] == [i[0] for i in q] and [j[0] for i, j in zip(p, q) if i != j] and {j[0] for i, j in zip(p, q) if i != j} == {'classes5.dex', STR} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('libx96str498.so', so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
