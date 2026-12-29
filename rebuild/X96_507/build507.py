#!/usr/bin/env python3
"""X96_507 = X96_506, and three steps on GCam's finished picture: the blur of the lens taken out (85 and 14 mm, 50 MP), bright clouds that fade to white instead of yellow (outdoors by day), the glow map of a UHDR photo
of the 14 mm in its place. X96Fine507, X96Map507 (new), X96Sky505 (one method more), one line each in inl and iix (classes), four in acquire (classes5), libx96fin507.so (new)

Usage: python3 build507.py XENIUS_X96_506_UNSIGNED.apk XENIUS_X96_507_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses patch507.py, smali/ and native/ of this folder, Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, the class Smali of ../X9U_016/patch016.py."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT))
from build467 import code, java, sha, rebuild_apk
from patch507 import CHANGED, patch1, patch5
PARENT = {'classes.dex': '05cfb50f8c2c', 'classes5.dex': '4a5768c63c67'}
SO = 'lib/arm64-v8a/libx96fin507.so'


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); new = {}
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); old = {n: z.read(n) for n in CHANGED}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'l.so'], check=True); so = (w / 'l.so').read_bytes(); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); added = set()
        for n, asm, patch in ('classes.dex', 'Asm28', patch1), ('classes5.dex', 'Asm', patch5):
            run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), asm); o, d, m = w / ('o' + n), w / n[:-4], w / ('n' + n); o.write_bytes(old[n]); java(*run, 'd', o, d); patch(d); java(*run, 'a', d, m); new[n] = m.read_bytes(); assert new[n][:8] == old[n][:8]
            a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; added |= {k.split('(')[0] for k in set(b) - set(a)}; print(n, 'changed:', sorted(ch)); assert ch == CHANGED[n] and not set(a) - set(b), ch ^ CHANGED[n]
        print('new:', sorted(added)); assert added and all(k.startswith(('LX96Fine507;', 'LX96Map507;')) or k == 'LX96Sky505;->ratio' for k in added), added
    rebuild_apk(str(src), str(out), new, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == set(new) and y.testzip() is None
    for n in new: print(n, 'SHA-256', sha(new[n]))
    print('libx96fin507.so SHA-256', sha(so)); print('APK SHA-256', sha(out.read_bytes()))
