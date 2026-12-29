#!/usr/bin/env python3
"""X9U_024 = X9U_023, and no 50 MP frame under ISO 100, where the gain of the OPPO's cameras begins: X96Phone.low / darker / root / note / least, X96Dark483.fits and noise (dark frames for lamps), acquire.balET254, balISO254 (normal mode), fire150. classes5 only

Usage: python3 build024.py XENIUS_X9U_023_UNSIGNED.apk XENIUS_X9U_024_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali
PARENT = '3a7bc97c0752'; D5 = 'classes5.dex'


def patch5(d):
    d = Path(d); P = 'LX96Phone;->'; (d / 'X96Phone.smali').write_bytes((ROOT / 'smali/X96Phone.smali').read_bytes())
    k = Smali(d / 'X96Dark483.smali'); low = ':cond_12\nconst/16 v3, 0x32\n:goto_a'; k.swap('fits', low, low + '\ninvoke-static {v3}, ' + P + 'low(I)I\nmove-result v3')
    k.swap('noise', 'mul-int/lit8 v2, v1, 0x4\niget v3, v0, LX96Dark483;->iso:I\nmul-int/lit8 v3, v3, 0x3\nif-gt v2, v3, :cond_4', 'iget v2, v0, LX96Dark483;->iso:I\niget-object v3, v0, LX96Dark483;->kind:[[J\ninvoke-static {v1, v2, v3}, ' + P + 'darker(II[[J)Z\nmove-result v2\nif-eqz v2, :cond_4')
    k.swap('noise', 'invoke-static {v3, v4}, Ljava/lang/Math;->sqrt(D)D', 'invoke-static {v3, v4}, ' + P + 'root(D)D'); k.save()
    a = Smali(d / 'acquire.smali'); v = '\ninvoke-static {<r>}, ' + P + 'low(I)I\nmove-result <r>'
    for m in 'balET254', 'balISO254': o = 'const/16 v4, 0x32\nif-le v2, v4, <z>'; a.swap(m, o, 'const/16 v4, 0x32' + v.replace('<r>', 'v4') + '\nif-le v2, v4, \\g<z>')          # normal mode: a longer shutter for less ISO
    o = 'const/16 v8, 0x32\nif-le v8, v0, <z>'; a.swap('fire150', o, 'const/16 v8, 0x32' + v.replace('<r>', 'v8') + '\nif-le v8, v0, \\g<z>', 2)                                                   # exposure of the viewfinder
    a.sub('X9U_023 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_024 OPPO Find X9 Ultra, everything else as X96_499: 50 MP frames from ISO 100 up, no patches round lamps (off: x9u_iso100_024_off.txt), '); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z: c5 = z.read(D5); assert sha(c5).startswith(PARENT), sha(c5)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); (w / 'o.dex').write_bytes(c5); java(*run, 'd', w / 'o.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'n.dex'); n5 = (w / 'n.dex').read_bytes()
        a, b = code(w / 'o.dex'), code(w / 'n.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = {k.split('(')[0] for k in set(b) - set(a)}; gone = {k.split('(')[0] for k in set(a) - set(b)}; print('changed:', sorted(ch), '| new:', sorted(new), '| gone:', sorted(gone)); assert n5[:8] == c5[:8]
        assert ch == {'Lacquire;->balET254', 'Lacquire;->balISO254', 'Lacquire;->fire150', 'LX96Dark483;->fits', 'LX96Dark483;->noise', 'LX96Phone;->gain', 'Lacquire;->run'} and new == {'LX96Phone;->' + m for m in ('low', 'darker', 'root', 'note', 'real', 'least')} and not gone, (ch, new, gone)
    rebuild_apk(str(src), str(out), {D5: n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {D5} and y.testzip() is None
    print(D5, 'SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
