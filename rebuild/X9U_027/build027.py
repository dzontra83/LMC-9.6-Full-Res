#!/usr/bin/env python3
"""X9U_027 = X9U_026, and in the dark a photo of the ultrawide gets the white balance of 1x. classes5 only: X96Uw027 (new), X96Wb487 (one more question, one more constructor), one line and the start line in acquire

Usage: python3 build027.py XENIUS_X9U_026_UNSIGNED.apk XENIUS_X9U_027_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali
PARENT = {'classes.dex': '05cfb50f8c2c', 'classes2.dex': 'ea5dd5b6ccf9', 'classes5.dex': '595b6b106945'}
CHANGED = {'LX96Wb487;->k', 'Lacquire;->apply', 'Lacquire;->run'}
GAINS = '    sget-object v7, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;\n\n    invoke-interface {p2, v7}, Lpro;->a('


def patch5(d):
    d = Path(d); new = sorted((ROOT / 'smali').glob('*.smali')); assert [p.name for p in new if not (d / p.name).exists()] == ['X96Uw027.smali']
    for p in new: (d / p.name).write_bytes(p.read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub(GAINS, '    invoke-static {p2}, LX96Uw027;->seen(Lpro;)V\n\n' + GAINS)
    a.sub('X9U_026 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_027 OPPO Find X9 Ultra, everything else as X96_499: white balance of 1x for the ultrawide in the dark, no blue night sky (off: x9u_uwsky027_off.txt), '); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); (w / 'old.dex').write_bytes(c5)
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; added = {k.split('(')[0] for k in set(b) - set(a)}
        print('classes5 changed:', sorted(ch)); print('new:', sorted(added)); assert ch == CHANGED and not set(a) - set(b) and added and all(k.startswith('LX96Uw027;') or k == 'LX96Wb487;-><init>' for k in added), (ch ^ CHANGED, added)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
