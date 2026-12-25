#!/usr/bin/env python3
"""X96_475 = X96_473 + patch475.py (classes5 as smali); nothing else in the APK changes

Usage: python3 build475.py XENIUS_X96_473_UNSIGNED.apk XENIUS_X96_475_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch475 import patch
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': 'a5e973b6cbea', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b', 'lib/arm64-v8a/libx96cfa187.so': 'eb900dce8717'}
CHANGED = {'run', 'balET254', 'balISO254', 'zsl186', 'begin150', 'exif162'}

if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes()
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); own = lambda k: k.startswith(('LX96Clean473;', 'LX96Keys473;', 'LX96Plan475;', 'LX96Timer475;'))
    assert {k for k in ch if not own(k)} == {'Lacquire;->' + k for k in CHANGED} and all(own(k) for k in set(a) ^ set(b))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {}); print('classes5.dex SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
