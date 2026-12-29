#!/usr/bin/env python3
"""X96_512 = X96_511 with higher memory limits for 4 and more frames and a second test of the camera. classes5.dex only: X96Big508, X96Raw512 in place of X96Raw511

Usage: python3 build512.py XENIUS_X96_511_UNSIGNED.apk XENIUS_X96_512_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses patch512.py and smali/ of this folder, Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT))
from build467 import code, java, sha, rebuild_apk
from patch512 import CHANGED, GONE, MINE, patch5
PARENT = {'classes2.dex': 'e2925b65b84e', 'classes5.dex': '7edc75040598'}


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); n = 'classes5.dex'; own = lambda k: k.startswith(tuple('L' + c for c in MINE + (GONE,)))
    with ZipFile(src) as z:
        for k, h in PARENT.items(): assert sha(z.read(k)).startswith(h), (k, sha(z.read(k))[:12])
        old = z.read(n)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); o, d, m = w / 'old.dex', w / 's', w / 'new.dex'
        o.write_bytes(old); java(*run, 'd', o, d); patch5(d); java(*run, 'a', d, m); new = m.read_bytes(); assert new[:8] == old[:8]
        a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k] and not own(k)}; print('changed:', sorted(ch)); assert ch == CHANGED[n] and all(own(k) for k in set(a) ^ set(b)), ch ^ CHANGED[n]
        print('own classes: new', sorted(k.split('->')[1].split('(')[0] for k in set(b) - set(a)), 'gone', sorted(k.split('->')[1].split('(')[0] for k in set(a) - set(b)))
    rebuild_apk(str(src), str(out), {n: new}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {n} and y.testzip() is None
    print(n, 'SHA-256', sha(new)); print('APK SHA-256', sha(out.read_bytes()))
