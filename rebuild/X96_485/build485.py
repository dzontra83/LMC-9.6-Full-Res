#!/usr/bin/env python3
"""X96_485 = X96_484 + patch485.py (classes5; libx96cfa187.so: native/ae485.c in place of ae484.c); nothing else in the APK changes

Usage: python3 build485.py XENIUS_X96_484_UNSIGNED.apk XENIUS_X96_485_UNSIGNED.apk apktool.jar      (needs a JDK, clang, ld.lld, llvm-objcopy, readelf (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch485 import LIB, patch5, patch_lib
PARENT = {'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '3ecceed7d654', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', LIB: 'b9268a8d61f5'}


def native(o):
    """ae485.c -> its code, address and size of the way in"""
    subprocess.run(['sh', ROOT / 'native/build.sh', o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('readelf', '-sW', '%s.elf' % o).splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('readelf', '-r', '%s.elf' % o)
    return Path('%s.bin' % o).read_bytes(), int(s[1], 16), int(s[2])


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); nl = patch_lib(lib, *native(w / 'ae'))
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('changed:', sorted(ch)); print('new:', sorted(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    own = lambda k: k.startswith('LX96Dark483;')
    assert {k for k in ch if not own(k)} == {'Lacquire;->run', 'Lacquire;->hl469', 'Lacquire;->bracket149'} and all(own(k) for k in set(a) ^ set(b))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    print('classes5.dex SHA-256', sha(n5)); print('libx96cfa187.so SHA-256', sha(nl)); print('APK SHA-256', sha(out.read_bytes()))
