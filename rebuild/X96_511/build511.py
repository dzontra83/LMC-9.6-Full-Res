#!/usr/bin/env python3
"""X96_511 = X96_510 with more frames, a longer shutter and more detail at 200 MP. classes5.dex: X96Big508, X96Big511 and X96Raw511 (new), one call in acquire; libx96big511.so (new)

Usage: python3 build511.py XENIUS_X96_510_UNSIGNED.apk XENIUS_X96_511_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses patch511.py, smali/ and native/ of this folder, Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT))
from build467 import code, java, sha, rebuild_apk
from patch511 import CHANGED, MINE, patch5
PARENT = {'classes2.dex': 'e2925b65b84e', 'classes5.dex': '618fb7e10b01'}
SO = 'lib/arm64-v8a/libx96big511.so'


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists(); n = 'classes5.dex'; own = lambda k: k.startswith(tuple('L' + c for c in MINE))
    with ZipFile(src) as z:
        for k, h in PARENT.items(): assert sha(z.read(k)).startswith(h), (k, sha(z.read(k))[:12])
        assert SO not in z.namelist(); old = z.read(n)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'l.so'], check=True); so = (w / 'l.so').read_bytes(); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); o, d, m = w / 'old.dex', w / 's', w / 'new.dex'
        o.write_bytes(old); java(*run, 'd', o, d); patch5(d); java(*run, 'a', d, m); new = m.read_bytes(); assert new[:8] == old[:8]
        a, b = code(o), code(m); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k] and not own(k)}; print('changed:', sorted(ch)); assert ch == CHANGED[n] and all(own(k) for k in set(a) ^ set(b)), ch ^ CHANGED[n]
        print('own classes: new', sorted(k.split('->')[1].split('(')[0] for k in set(b) - set(a)), 'gone', sorted(k.split('->')[1].split('(')[0] for k in set(a) - set(b)))
    rebuild_apk(str(src), str(out), {n: new}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {n} and y.testzip() is None
    print(n, 'SHA-256', sha(new)); print('libx96big511.so SHA-256', sha(so)); print('APK SHA-256', sha(out.read_bytes()))
