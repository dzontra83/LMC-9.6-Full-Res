#!/usr/bin/env python3
"""X9U_028 = X9U_027, and an Ultra HDR photo stays one with a LUT: X96Uhdr506 (new, classes5), one line in LutHelper (classes4)

Usage: python3 build028.py XENIUS_X9U_027_UNSIGNED.apk XENIUS_X9U_028_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses patch506.py and smali/ of X96_506, Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X96_506'))
from build467 import code, java, sha, rebuild_apk
from patch506 import CHANGED, NOTE, patch4, patch5
PARENT = {'classes4.dex': 'dcd288bcef72', 'classes5.dex': '739943a6d27d'}
OLD = 'X9U_027 OPPO Find X9 Ultra, everything else as X96_499: '
NEW = OLD.replace('027', '028') + NOTE + ', '


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); new = {}
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        old = {n: z.read(n) for n in CHANGED}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); added = set()
        for n, asm, patch in ('classes4.dex', 'Asm28', patch4), ('classes5.dex', 'Asm', lambda d: patch5(d, OLD, NEW)):
            run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), asm); o, d, m = w / ('o' + n), w / n[:-4], w / ('n' + n); o.write_bytes(old[n]); java(*run, 'd', o, d); patch(d); java(*run, 'a', d, m); new[n] = m.read_bytes(); assert new[n][:8] == old[n][:8]
            a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; added |= {k.split('(')[0] for k in set(b) - set(a)}; print(n, 'changed:', sorted(ch)); assert ch == CHANGED[n] and not set(a) - set(b), ch ^ CHANGED[n]
        print('new:', sorted(added)); assert added and all(k.startswith('LX96Uhdr506') for k in added), added
    rebuild_apk(str(src), str(out), new, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == set(new) and y.testzip() is None
    for n in new: print(n, 'SHA-256', sha(new[n]))
    print('APK SHA-256', sha(out.read_bytes()))
