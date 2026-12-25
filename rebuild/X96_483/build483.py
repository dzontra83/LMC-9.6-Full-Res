#!/usr/bin/env python3
"""X96_483 = X96_482 + patch483.py (classes5; libx96cfa187.so: the text of the merge shader); nothing else in the APK changes

Usage: python3 build483.py XENIUS_X96_482_UNSIGNED.apk XENIUS_X96_483_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467 and the shader texts of ../X96_474, ../X96_477, ../X96_478 and ../X96_479."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch483 import LIB, patch5, patch_lib
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '457e8702a6ef', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', LIB: 'c72c93f4d388'}

if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes()
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); print('new:', len(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    own = lambda k: k.startswith(('LX96Text478;', 'LX96Merge478;', 'LX96Merge478$Frame;', 'LX96Dark483;'))
    assert {k for k in ch if not own(k)} == {'Lacquire;->' + k for k in ('run', 'apply', 'zsl186', 'bracket149', 'fire150', 'accept150', 'clear150')} and all(own(k) for k in set(a) ^ set(b))
    nl = patch_lib(lib); rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    print('classes5.dex SHA-256', sha(n5)); print('libx96cfa187.so SHA-256', sha(nl)); print('APK SHA-256', sha(out.read_bytes()))
