#!/usr/bin/env python3
"""X9U_019 = X9U_018, and: the session of 016 again (X96Phone.type), brighter shadows in daylight (shade), the lens still during a burst of 3x and 10x (focus), fine lines out of the 50 MP pictures (X96Lines019, libx96lines019.so)

Usage: python3 build019.py XENIUS_X9U_018_UNSIGNED.apk XENIUS_X9U_019_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali, P
PARENT = {'classes2.dex': '08fbc36299f2', 'classes5.dex': '655bcb732fe7', 'classes8.dex': '66626d7d48b2', 'lib/arm64-v8a/libx96raw10.so': 'c2c7de1d51a8'}
SO = 'lib/arm64-v8a/libx96lines019.so'
CHANGED = {'LX96Phone;->type', 'LX96Phone;-><clinit>'} | {'Lacquire;->' + m for m in ('run', 'apply', 'fire150', 'rg')}


def patch5(d):
    d = Path(d); a = Smali(d / 'acquire.smali')
    for n in 'X96Phone', 'X96Lines019': (d / (n + '.smali')).write_bytes((ROOT / 'smali' / (n + '.smali')).read_bytes())
    a.sub('X9U_018 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_019 OPPO Find X9 Ultra, everything else as X96_499: session of 016 (off: x9u_ses019_off.txt), shadows brighter in daylight (off: x9u_shade019_off.txt), '
          '3x and 10x still during the burst (off: x9u_focus019_off.txt), no fine lines (off: x9u_lines019_off.txt), ')
    k = 'invoke-virtual {v11}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;'; a.swap('fire150', k, 'invoke-static {v12}, ' + P + 'focus(Landroid/hardware/camera2/CaptureRequest$Builder;)V\n' + k)
    k = 'invoke-static {}, LX96Dark483;->base()V'; a.swap('apply', k, k + '\ninvoke-static {p1}, ' + P + 'shade(Ljava/lang/Object;)V')
    k = 'invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J\nmove-result-wide v0\nnew-instance v2, Ljava/lang/StringBuilder;'      # before the log line "X96_394 RGB_OUT"
    a.swap('rg', k, 'invoke-static/range {v3 .. v10}, LX96Lines019;->go(JIIIIII)V\n' + k); a.save()      # v3 first pixel, v5 .. v10 width, height, steps, colours


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'l.so'], check=True); so = (w / 'l.so').read_bytes(); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = {k.split('(')[0] for k in set(b) - set(a)}; print('classes5 changed:', sorted(ch), '| new:', sorted(new))
        assert ch <= CHANGED and not set(a) - set(b) and all(k.startswith('LX96Lines019;') or k in ('LX96Phone;->focus', 'LX96Phone;->shade', 'LX96Phone;->bright') for k in new), (ch ^ CHANGED, new)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('libx96lines019.so', so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
