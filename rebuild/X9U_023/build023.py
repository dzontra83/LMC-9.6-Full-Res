#!/usr/bin/env python3
"""X9U_023 = X9U_022, and the viewfinder of 3x and 10x without the grey veil: X96View023 (new) in our live viewfinder step X96Lut492, X96Phone.tele / iso / normal

Usage: python3 build023.py XENIUS_X9U_022_UNSIGNED.apk XENIUS_X9U_023_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali
PARENT = '36c4640299d6'; D5 = 'classes5.dex'


def patch5(d):
    d = Path(d); new = sorted((ROOT / 'smali').glob('*.smali')); old = {p.name for p in d.glob('X96Lut492*.smali')}; assert old and old <= {p.name for p in new}
    for p in new: (d / p.name).write_bytes(p.read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub('X9U_022 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_023 OPPO Find X9 Ultra, everything else as X96_499: viewfinder of 3x and 10x without grey veil (off: x9u_view023_off.txt), '); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z: c5 = z.read(D5); assert sha(c5).startswith(PARENT), sha(c5)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); (w / 'o.dex').write_bytes(c5); java(*run, 'd', w / 'o.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'n.dex'); n5 = (w / 'n.dex').read_bytes()
        a, b = code(w / 'o.dex'), code(w / 'n.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = {k.split('(')[0] for k in set(b) - set(a)}; gone = {k.split('(')[0] for k in set(a) - set(b)}; print('changed:', sorted(ch), '| new:', sorted(new), '| gone:', sorted(gone)); assert n5[:8] == c5[:8]
        assert all(k.startswith('LX96Lut492') or k in ('LX96Phone;->colour', 'LX96Phone;-><clinit>', 'Lacquire;->run') for k in ch) and all(k.startswith(('LX96Lut492', 'LX96View023')) or k in ('LX96Phone;->tele', 'LX96Phone;->iso', 'LX96Phone;->normal') for k in new) and all(k.startswith('LX96Lut492') for k in gone)
    rebuild_apk(str(src), str(out), {D5: n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {D5} and y.testzip() is None
    print(D5, 'SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
