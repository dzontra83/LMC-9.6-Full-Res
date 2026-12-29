#!/usr/bin/env python3
"""X9U_020 = X9U_019, and: the grid of the four-pixel cells out of 14 and 230 mm (X96Grid020, libx96grid020.so), 230 mm sharper, colour edges of the 14 mm (X96Uw497.edges), GCam keeps more frames of these two (X96Phone.noise), no vignette of GCam's

Usage: python3 build020.py XENIUS_X9U_019_UNSIGNED.apk XENIUS_X9U_020_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali, P
PARENT = {'classes2.dex': '08fbc36299f2', 'classes5.dex': '8e4fa60d3321', 'classes8.dex': '66626d7d48b2', 'lib/arm64-v8a/libx96raw10.so': 'c2c7de1d51a8', 'lib/arm64-v8a/libx96lines019.so': 'bc1936e0eced', 'lib/arm64-v8a/libx96fin497.so': '064c18583af5'}
SO = 'lib/arm64-v8a/libx96grid020.so'
CHANGED = {'LX96Phone;->' + m for m in ('<clinit>', 'burst', 'noise')} | {'Lacquire;->' + m for m in ('run', 'apply', 'rg')}


def patch5(d):
    d = Path(d); a = Smali(d / 'acquire.smali')
    for n in 'X96Phone', 'X96Grid020', 'X96Uw497': (d / (n + '.smali')).write_bytes((ROOT / 'smali' / (n + '.smali')).read_bytes())
    a.sub('X9U_019 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_020 OPPO Find X9 Ultra, everything else as X96_499: 14 and 230 mm: no grid (off: x9u_grid020_off.txt), more frames merged (off: x9u_merge020_off.txt); 230 mm sharper (off: '
          'x9u_sharp020_off.txt); 14 mm without colour edges (off: x9u_edges020_off.txt); brighter corners (off: x9u_corner020_off.txt GCam\'s vignette, x9u_even020_off.txt lens correction), ')
    k = 'invoke-static/range {v3 .. v10}, LX96Lines019;->go(JIIIIII)V'; a.swap('rg', k, k + '\ninvoke-static/range {v3 .. v10}, LX96Grid020;->go(JIIIIII)V')      # v3 first pixel, v5 .. v10 width, height, steps, colours
    k = 'invoke-static {p1}, LX96Dark483;->shot(Ljava/lang/Object;)V'; a.swap('apply', k, k + '\ninvoke-static {p1}, ' + P + 'corner(Ljava/lang/Object;)V'); a.save()


def patch2(d):
    """tbt, the camera's lens correction for GCam: every value through X96Phone.even (v10 column, v15 row, v2 / v3 how many; v4 to v8 are free there)"""
    p = Path(d) / 'tbt.smali'; t = p.read_text(); k = 'Landroid/hardware/camera2/params/LensShadingMap;->getGainFactor(III)F\n\n    move-result v16\n'; assert t.count(k) == 1
    p.write_text(t.replace(k, k + '\n    move v4, v10\n\n    move v5, v15\n\n    move v6, v2\n\n    move v7, v3\n\n    move/from16 v8, v16\n\n    invoke-static/range {v4 .. v8}, ' + P + 'even(IIIIF)F\n\n    move-result v16\n'))


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); c5 = z.read('classes5.dex'); c2 = z.read('classes2.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'l.so'], check=True); so = (w / 'l.so').read_bytes(); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        run = run[:-1] + ('Asm28',); (w / 'o2.dex').write_bytes(c2); java(*run, 'd', w / 'o2.dex', w / 's2'); patch2(w / 's2'); java(*run, 'a', w / 's2', w / 'n2.dex'); n2 = (w / 'n2.dex').read_bytes(); assert n2[:8] == c2[:8]
        a, b = code(w / 'o2.dex'), code(w / 'n2.dex'); ch = {k.split('(')[0] for k in set(a) | set(b) if a.get(k) != b.get(k)}; print('classes2 changed:', sorted(ch)); assert len(ch) == 1 and all(k.startswith('Ltbt;->') for k in ch), ch
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = {k.split('(')[0] for k in set(b) - set(a)}; print('classes5 changed:', sorted(ch), '| new:', sorted(new))
        assert ch <= CHANGED and not set(a) - set(b) and all(k.startswith('LX96Grid020;') or k in ('LX96Phone;->note', 'LX96Phone;->photo', 'LX96Phone;->corner', 'LX96Phone;->even', 'LX96Phone;->stops', 'LX96Uw497;->edges') for k in new), (ch ^ CHANGED, new)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, 'classes2.dex': n2}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex', 'classes2.dex'} and y.testzip() is None
    for n, v in (('classes2.dex', n2), ('classes5.dex', n5), ('libx96grid020.so', so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
