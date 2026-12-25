#!/usr/bin/env python3
"""X96_480 = X96_479 + patch480.py (classes5 only)

Usage: python3 build480.py XENIUS_X96_479_UNSIGNED.apk XENIUS_X96_480_UNSIGNED.apk apktool.jar      (needs a JDK, ../X96_467; apktool.jar 2.12.1 brings smali / baksmali)"""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch480 import patch5
LIB = 'lib/arm64-v8a/libx96cfa187.so'
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '13cbf35432ff', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b', LIB: 'bc5a0e785bf2'}

if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes()
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); print('new:', sorted(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == {'Lacquire;->run', 'Lacquire;->apply'} and not set(b) - set(a) and {k.split(';')[0] for k in set(a) - set(b)} == {'LX96Tele477'}
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    print('classes5.dex SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
