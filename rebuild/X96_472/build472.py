#!/usr/bin/env python3
"""X96_472 = X96_471 + patch472.py (classes5 as smali; three classes of 471 compiled again from java/src, one line in X96F.close and X96R.close); nothing else in the APK changes

Usage: python3 build472.py XENIUS_X96_471_UNSIGNED.apk XENIUS_X96_472_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch472 import patch
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '6d36a8f3ad11', 'classes8.dex': '38269069d86b'}
CHANGED = {'acquire': {'run'}, 'X96F': {'close'}, 'X96R': {'close'}, 'X96Hold': {'begin', 'drop', 'split'}, 'X96Hold$Still': {'run'}, 'X96Pro471': {'a'}}
NEW, GONE = {'LX96Hold;->gone(J)V', 'LX96Pro471;-><clinit>()V'}, {'LX96Pro471;-><init>'}


def make5(old, jar, w):
    (w / 'old5.dex').write_bytes(old); cls = w / 'cls'; java('javac', '-cp', jar, '-d', cls, P467 / 'Asm.java')
    run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, cls), 'Asm')
    java(*run, 'd', w / 'old5.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new5.dex')
    a, b = code(w / 'old5.dex'), code(w / 'new5.dex'); ch = {}
    for k in a:
        if k in b and a[k] != b[k]: ch.setdefault(k.split(';')[0][1:], []).append(k.split('->')[1].split('(')[0])
    new, gone = sorted(set(b) - set(a)), sorted(set(a) - set(b))
    print('changed:', {k: sorted(x) for k, x in ch.items()}); print('new:', new); print('gone:', gone)
    assert {k: set(x) for k, x in ch.items()} == CHANGED and sum(len(x) for x in ch.values()) == sum(len(x) for x in CHANGED.values())
    assert {k for k in new if '<init>' not in k} == NEW and {k.split('(')[0] for k in gone} == GONE == {k.split('(')[0] for k in new if '<init>' in k}      # its constructor also gets the request
    return (w / 'new5.dex').read_bytes()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: new = make5(c5, jar, Path(t))
    rebuild_apk(str(src), str(out), {'classes5.dex': new}, {})
    print('classes5.dex SHA-256', sha(new)); print('APK SHA-256', sha(out.read_bytes()))
