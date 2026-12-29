#!/usr/bin/env python3
"""X9U_029 = X9U_028, and no round spots of grain and colour in the darkest places of a night photo: X96Dark029 (new, classes5), libx96dark029.so (new), one call after X96Grid020

Usage: python3 build029.py XENIUS_X9U_028_UNSIGNED.apk XENIUS_X9U_029_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali
PARENT = {'classes5.dex': '3f857eac6828', 'classes4.dex': 'f200d2c80b1b', 'lib/arm64-v8a/libx96grid020.so': ''}
SO = 'lib/arm64-v8a/libx96dark029.so'; CHANGED = {'Lacquire;->run', 'Lacquire;->rg'}
OLD = 'X9U_028 OPPO Find X9 Ultra, everything else as X96_499: '
NEW = OLD.replace('028', '029') + 'no spots of grain in the darkest places of night photos (off: x9u_dark029_off.txt), '
CALL = 'invoke-static/range {v3 .. v10}, LX96Grid020;->go(JIIIIII)V'                       # v3 first pixel, v5 .. v10 width, height, steps, colours


def patch5(d):
    d = Path(d); n = sorted((ROOT / 'smali').glob('*.smali')); assert n and all(not (d / p.name).exists() for p in n)
    for p in n: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); a.sub(OLD, NEW); a.swap('rg', CALL, CALL + '\n' + CALL.replace('X96Grid020', 'X96Dark029')); a.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'l.so'], check=True); so = (w / 'l.so').read_bytes(); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = {k.split('(')[0] for k in set(b) - set(a)}; print('classes5 changed:', sorted(ch), '| new:', sorted(new))
        assert ch == CHANGED and not set(a) - set(b) and new and all(k.startswith('LX96Dark029;') for k in new), (ch ^ CHANGED, new)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('libx96dark029.so', so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
