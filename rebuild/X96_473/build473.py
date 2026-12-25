#!/usr/bin/env python3
"""X96_473 = X96_472 + patch473.py (classes5: three new classes, version text; classes7: one string); nothing else in the APK changes

Usage: python3 build473.py XENIUS_X96_472_UNSIGNED.apk XENIUS_X96_473_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch473 import CLASSES, patch5, patch7
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '3e4ae3fca464', 'classes7.dex': '49aaa8885d77', 'classes8.dex': '38269069d86b'}


def make(old, patch, jar, w, changed, new):
    w.mkdir(); (w / 'old.dex').write_bytes(old); cls = w / 'cls'; java('javac', '-cp', jar, '-d', cls, P467 / 'Asm.java')
    run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, cls), 'Asm')
    java(*run, 'd', w / 'old.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new.dex')
    a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch))
    assert ch == changed and not set(a) - set(b) and {k.split(';')[0][1:] for k in set(b) - set(a)} == new
    return (w / 'new.dex').read_bytes()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5, c7 = z.read('classes5.dex'), z.read('classes7.dex')
    with tempfile.TemporaryDirectory() as t:
        n5 = make(c5, patch5, jar, Path(t) / '5', {'Lacquire;->run'}, {k for k in CLASSES if '$' not in k} | {'X96Keys473$Place'})
        n7 = make(c7, patch7, jar, Path(t) / '7', {'Lcamera_fast_restart;->lmc'}, set())
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, 'classes7.dex': n7}, {})
    print('classes5.dex SHA-256', sha(n5)); print('classes7.dex SHA-256', sha(n7)); print('APK SHA-256', sha(out.read_bytes()))
