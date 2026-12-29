#!/usr/bin/env python3
"""X96_505 = X96_504 + patch505.py: classes5 and libx96cfa187.so (native/ae505.c in place of ae490.c); nothing else in the APK changes

Usage: python3 build505.py XENIUS_X96_504_UNSIGNED.apk XENIUS_X96_505_UNSIGNED.apk apktool.jar      (needs a JDK, clang, ld.lld, llvm-objcopy, readelf (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT))
from build467 import code, java, sha, rebuild_apk
from patch505 import LIB, patch5, patch_lib
PARENT = {'classes.dex': '05cfb50f8c2c', 'classes2.dex': '8029a6e6f24b', 'classes5.dex': 'be63fc96f8c4', LIB: 'f723ffc9a3b1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1'}
OURS = ('LX96Dark483;', 'LX96Tap500;', 'LX96Wb487;', 'LX96Wb487$Kept;', 'LX96Sky505;')


def native(o):
    """ae505.c -> its code, address and size of the way in"""
    subprocess.run(['sh', ROOT / 'native/build.sh', o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('readelf', '-sW', '%s.elf' % o).splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('readelf', '-r', '%s.elf' % o)
    return Path('%s.bin' % o).read_bytes(), int(s[1], 16), int(s[2])


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); (w / 'old.dex').write_bytes(c5)
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]; nl = patch_lib(lib, *native(w / 'ae'))
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; own = lambda k: k.startswith(OURS)
        print('classes5 changed:', sorted(ch)); print('new:', sorted(set(b) - set(a))); print('gone:', sorted(set(a) - set(b))); assert {k for k in ch if not own(k)} == {'Lacquire;->apply', 'Lacquire;->run'} and all(own(k) for k in set(a) ^ set(b)), ch
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {'classes5.dex', LIB} and y.testzip() is None
    for n, v in (('classes5.dex', n5), (LIB, nl), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
