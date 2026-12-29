#!/usr/bin/env python3
"""X9U_025 = X9U_024, and the viewfinder of 3x and 10x in the kind of session 32943, with a way back to 32777: X96Kind025 (new), X96Phone.type / colour / burst / moving, X96View498.seen (classes5), pmz.d (classes2)

Usage: python3 build025.py XENIUS_X9U_024_UNSIGNED.apk XENIUS_X9U_025_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali
PARENT = {'classes2.dex': 'dbb58a7307ed', 'classes5.dex': 'cd8fab0603f4'}
CHANGED = {'classes2.dex': {'Lpmz;->d'}, 'classes5.dex': {'LX96Phone;->type', 'LX96Phone;->colour', 'LX96Phone;->burst', 'LX96Phone;->moving', 'LX96Phone;-><clinit>', 'LX96View498;->seen', 'Lacquire;->run'}}


def patch2(d):
    a = Smali(Path(d) / 'pmz.smali'); D, C = 'Landroid/hardware/camera2/CameraDevice;', 'Landroid/hardware/camera2/params/SessionConfiguration;'
    a.swap('d', 'invoke-virtual {p0, v0}, ' + D + '->createCaptureSession(' + C + ')V', 'invoke-static {p0, v0}, LX96Kind025;->create(' + D + C + ')V'); a.save()
def patch5(d):
    d = Path(d); new = sorted((ROOT / 'smali').glob('*.smali')); assert [p.name for p in new if (d / p.name).exists()] == ['X96Phone.smali']
    for p in new: (d / p.name).write_bytes(p.read_bytes())
    v = Smali(d / 'X96View498.smali'); v.start('seen', 'invoke-static {}, LX96Kind025;->seen()V\n\n'); v.save()
    a = Smali(d / 'acquire.smali'); a.sub('X9U_024 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_025 OPPO Find X9 Ultra, everything else as X96_499: viewfinder of 3x and 10x in session kind 32943 (off: x9u_vfmode025_off.txt), '); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); new = {}
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        old = {n: z.read(n) for n in CHANGED}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); added = set()
        for n, asm, patch in ('classes2.dex', 'Asm28', patch2), ('classes5.dex', 'Asm', patch5):
            run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), asm); o, d, m = w / ('o' + n), w / n[:-4], w / ('n' + n); o.write_bytes(old[n]); java(*run, 'd', o, d); patch(d); java(*run, 'a', d, m); new[n] = m.read_bytes()
            a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; added |= {k.split('(')[0] for k in set(b) - set(a)}; print(n, 'changed:', sorted(ch)); assert ch == CHANGED[n] and not set(a) - set(b) and new[n][:8] == old[n][:8], ch ^ CHANGED[n]
        print('new:', sorted(added)); assert 'LX96Phone;->kind' in added and all(k.startswith('LX96Kind025') or k == 'LX96Phone;->kind' for k in added), added
    rebuild_apk(str(src), str(out), new, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == set(new) and y.testzip() is None
    for n in new: print(n, 'SHA-256', sha(new[n]))
    print('APK SHA-256', sha(out.read_bytes()))
