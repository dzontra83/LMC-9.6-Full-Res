#!/usr/bin/env python3
"""X96_471 = X96_470 + patch471.py (classes5 as smali, five new small classes from smali/, source in java/src); nothing else in the APK changes

Usage: python3 build471.py XENIUS_X96_470_UNSIGNED.apk XENIUS_X96_471_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch471 import patch, NEW
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '6145d57dbea6', 'classes8.dex': '38269069d86b'}
CHANGED = {'acquire': {'accept150', 'fi', 'fire150', 'in467', 'run', 'sb273', 'zsl186'}, 'X96V': {'hw', 'vf'}}


def make5(old, jar, w):
    (w / 'old5.dex').write_bytes(old); cls = w / 'cls'; java('javac', '-cp', jar, '-d', cls, P467 / 'Asm.java')
    run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, cls), 'Asm')
    java(*run, 'd', w / 'old5.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new5.dex')
    a, b = code(w / 'old5.dex'), code(w / 'new5.dex'); ch = {}
    for k in a:
        if k in b and a[k] != b[k]: ch.setdefault(k.split(';')[0][1:], []).append(k.split('->')[1].split('(')[0])
    new, gone = sorted(set(b) - set(a)), sorted(set(a) - set(b))
    print('changed:', {k: sorted(x) for k, x in ch.items()}); print('new:', ', '.join(sorted({k.split('->')[0] if k.split(';')[0][1:] in NEW else k for k in new}))); print('gone:', gone)
    assert not gone and {k: set(x) for k, x in ch.items()} == CHANGED and sum(len(x) for x in ch.values()) == sum(len(x) for x in CHANGED.values())
    assert {k for k in new if k.split(';')[0][1:] not in NEW} == {'Lacquire;->tga471()V', 'Lacquire;->tgb471()V'} and {k.split(';')[0][1:] for k in new if 'Lacquire;' not in k.split('->')[0]} == set(NEW)
    return (w / 'new5.dex').read_bytes()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: new = make5(c5, jar, Path(t))
    rebuild_apk(str(src), str(out), {'classes5.dex': new}, {})
    print('classes5.dex SHA-256', sha(new)); print('APK SHA-256', sha(out.read_bytes()))
