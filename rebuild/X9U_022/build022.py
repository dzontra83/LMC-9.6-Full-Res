#!/usr/bin/env python3
"""X9U_022 = X9U_021, and 12 MP photos are no longer white: LMC's setting for 16-bit frames is not used there (X96Phone.deep, called in RamPatcher.NoiseModelLock, classes4)

Usage: python3 build022.py XENIUS_X9U_021_UNSIGNED.apk XENIUS_X9U_022_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali, P
PARENT = {'classes2.dex': 'dbb58a7307ed', 'classes4.dex': 'a98fbfea3921', 'classes5.dex': '0c1cce862a17'}
CHANGED = {'classes4.dex': {'Lcom/RamPatcher;->NoiseModelLock'}, 'classes5.dex': {'Lacquire;->run'}}
NEW = {'LX96Phone;->deep'}


def patch4(d):
    p = Path(d) / 'com/RamPatcher.smali'; t = p.read_text(); i = t.index('.method public NoiseModelLock()V'); j = t.index('.end method', i); m = t[i:j]; k = '    :cond_0\n    if-eqz v0, :cond_1\n'; assert m.count(k) == 1 and m.count('"lib_merge3_sabre_fix_key"') == 1
    p.write_text(t[:i] + m.replace(k, '    :cond_0\n    invoke-static {v0}, ' + P + 'deep(I)I\n\n    move-result v0\n\n    if-eqz v0, :cond_1\n') + t[j:])
def patch5(d):
    d = Path(d); (d / 'X96Phone.smali').write_bytes((ROOT / 'smali/X96Phone.smali').read_bytes()); a = Smali(d / 'acquire.smali')
    a.sub('X9U_021 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_022 OPPO Find X9 Ultra, everything else as X96_499: 12 MP not white (off: x9u_12mp022_off.txt), '); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); new = {}
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        old = {n: z.read(n) for n in CHANGED}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); added = set()
        for n, asm, patch in ('classes4.dex', 'Asm28', patch4), ('classes5.dex', 'Asm', patch5):
            run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), asm); o, d, m = w / ('o' + n), w / n[:-4], w / ('n' + n); o.write_bytes(old[n]); java(*run, 'd', o, d); patch(d); java(*run, 'a', d, m); new[n] = m.read_bytes()
            a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; added |= {k.split('(')[0] for k in set(b) - set(a)}; print(n, 'changed:', sorted(ch)); assert ch == CHANGED[n] and not set(a) - set(b) and new[n][:8] == old[n][:8], ch ^ CHANGED[n]
        print('new:', sorted(added)); assert added == NEW, added ^ NEW
    rebuild_apk(str(src), str(out), new, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == set(new) and y.testzip() is None
    for n in new: print(n, 'SHA-256', sha(new[n]))
    print('APK SHA-256', sha(out.read_bytes()))
