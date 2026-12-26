#!/usr/bin/env python3
"""X96_491 = X96_490 + patch491.py (classes5); nothing else in the APK changes

Usage: python3 build491.py XENIUS_X96_490_UNSIGNED.apk XENIUS_X96_491_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch491 import patch5
PARENT = {'classes.dex': 'c6c2717af73d', 'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '7acbfaf6f1b1', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96cfa187.so': 'f723ffc9a3b1'}


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8], 'dex version'
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; gone, new = set(a) - set(b), set(b) - set(a); print('classes5 changed:', sorted(ch)); print('gone:', sorted(gone), 'new:', sorted(new))
    assert ch == {'Lacquire;->' + m for m in ('apply', 'dump258', 'exit259', 'freeze212', 'run')} and new == {'LX96Move490;->noisy(Ljava/lang/Object;)Ljava/lang/Object;'} and gone and all(k.startswith('LX96Lamp490;') for k in gone)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    print('classes5.dex SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
