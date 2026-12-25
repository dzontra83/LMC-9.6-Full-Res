#!/usr/bin/env python3
"""X96_469 = X96_468 + patch469.py (classes5 as smali); nothing else in the APK changes

Usage: python3 build469.py XENIUS_X96_468_UNSIGNED.apk XENIUS_X96_469_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch469 import patch, NEW, CLASS
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '7233dc8a6cf7', 'classes8.dex': '38269069d86b'}
CHANGED = {'apply', 'balET254', 'balISO254', 'bracket149', 'etmax468', 'fire150', 'gain161', 'run', 'zsl186'}


def make5(old, jar, w):
    (w / 'old5.dex').write_bytes(old); cls = w / 'cls'; java('javac', '-cp', jar, '-d', cls, P467 / 'Asm.java')
    run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, cls), 'Asm')
    java(*run, 'd', w / 'old5.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new5.dex')
    a, b = code(w / 'old5.dex'), code(w / 'new5.dex')
    ch, new, gone = sorted(k for k in a if k in b and a[k] != b[k]), sorted(set(b) - set(a)), sorted(set(a) - set(b))
    print('changed:', ch); print('new:', new); print('gone:', gone)
    name = lambda k: k.split('->')[1].split('(')[0]; faces = [k for k in new if k.startswith('L%s;->' % CLASS)]; new = [k for k in new if k not in faces]
    assert not gone and {name(k) for k in ch} == CHANGED and len(ch) == len(CHANGED) and all(k.startswith('Lacquire;->') for k in ch + new)
    assert {name(k) for k in new} == set(NEW) and len(new) == len(NEW) and sorted(map(name, faces)) == ['<init>', 'a', 'b', 'd', 'dy', 'e', 'f', 'g', 'h', 'i', 'j']
    return (w / 'new5.dex').read_bytes()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: new = make5(c5, jar, Path(t))
    rebuild_apk(str(src), str(out), {'classes5.dex': new}, {})
    print('classes5.dex SHA-256', sha(new)); print('APK SHA-256', sha(out.read_bytes()))
