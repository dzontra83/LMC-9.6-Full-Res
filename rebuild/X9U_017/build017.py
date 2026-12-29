#!/usr/bin/env python3
"""X9U_017 = X9U_016 with GCam's normal session in the viewfinder (X96Phone.type, java/src) and a new start line (classes5: acquire.run); nothing else in the APK changes

Usage: python3 build017.py XENIUS_X9U_016_UNSIGNED.apk XENIUS_X9U_017_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch467 import Text
PARENT = {'classes2.dex': '08fbc36299f2', 'classes5.dex': '05a0c01e24af', 'classes8.dex': '66626d7d48b2', 'lib/arm64-v8a/libx96raw10.so': 'c2c7de1d51a8'}


def patch5(d):
    d = Path(d); (d / 'X96Phone.smali').write_bytes((ROOT / 'smali/X96Phone.smali').read_bytes()); t = Text(d / 'acquire.smali')
    t.sub('X9U_016 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_017 OPPO Find X9 Ultra, everything else as X96_499: normal session in the viewfinder (32777 as in X9U_015 and 016: x9u_ses32777_on.txt), ')
    t.sub('x9u_ses32777_015_off.txt, ', ''); t.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if a[k] != b.get(k)}; print('classes5 changed:', sorted(ch)); assert ch == {'Lacquire;->run', 'LX96Phone;->type'} and set(a) == set(b), ch
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(p) == set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
