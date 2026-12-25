#!/usr/bin/env python3
"""X96_482 = X96_481 + patch482.py (classes5 only)

Usage: python3 build482.py XENIUS_X96_481_UNSIGNED.apk XENIUS_X96_482_UNSIGNED.apk apktool.jar [XENIUS_X96_479_UNSIGNED.apk]      (needs a JDK, ../X96_467, ../X96_479; apktool.jar 2.12.1 brings smali / baksmali)
With the 479 APK as 4th argument: also checks that every method is that of 479, except the start line in the log."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch482 import patch5
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': 'a32c0192205e', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libx96cfa187.so': 'c72c93f4d388'}

if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes()
        if len(sys.argv) > 4:
            (w / '479.dex').write_bytes(ZipFile(sys.argv[4]).read('classes5.dex')); c = code(w / '479.dex'); assert set(c) == set(b); d = {k.split('(')[0] for k in c if c[k] != b[k]}; print('against 479, different:', sorted(d)); assert d == {'Lacquire;->run'}
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); print('new:', sorted(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == {'Lacquire;->run', 'Lacquire;->apply'} and not set(a) - set(b) and {k.split(';')[0] for k in set(b) - set(a)} == {'LX96Tele477'}
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    print('classes5.dex SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
