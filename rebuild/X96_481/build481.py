#!/usr/bin/env python3
"""X96_481 = X96_480 + patch481.py (libtbin.so: two instructions, libx96cfa187.so: one, classes5: the start line in the log)

Usage: python3 build481.py XENIUS_X96_480_UNSIGNED.apk XENIUS_X96_481_UNSIGNED.apk apktool.jar      (needs a JDK, ../X96_467; apktool.jar 2.12.1 brings smali / baksmali)"""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch481 import CFA, TBIN, patch, patch5
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '22318bb24427', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b', CFA: 'bc5a0e785bf2', TBIN: '133ede3d75b2'}

if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex'); libs = {n: z.read(n) for n in (TBIN, CFA)}
    new = {n: patch(b, n) for n, b in libs.items()}
    for n, k in ((TBIN, 2), (CFA, 1)): assert len(new[n]) == len(libs[n]) and sum(x != y for x, y in zip(new[n], libs[n])) == k, n
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); new['classes5.dex'] = (w / 'new.dex').read_bytes()
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); print('new:', sorted(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == {'Lacquire;->run'} and set(a) == set(b)
    rebuild_apk(str(src), str(out), new, {})
    for n in new: print(n, 'SHA-256', sha(new[n]))
    print('APK SHA-256', sha(out.read_bytes()))
