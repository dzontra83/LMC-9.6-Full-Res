#!/usr/bin/env python3
"""X96_490 = X96_489 + patch490.py (classes5; libx96cfa187.so: native/ae490.c in place of ae485.c); nothing else in the APK changes

Usage: python3 build490.py XENIUS_X96_489_UNSIGNED.apk XENIUS_X96_490_UNSIGNED.apk apktool.jar      (needs a JDK, clang, ld.lld, llvm-objcopy, readelf (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch490 import LIB, patch5, patch_lib
PARENT = {'classes.dex': 'c6c2717af73d', 'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': 'ea27dd51cfba', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', LIB: '791d5c86a312'}
CH5 = {'Lacquire;->' + m for m in ('run', 'apply', 'zsl186', 'bracket149', 'crg212')} | {'LX96Hold;->gone'}


def native(o):
    """ae490.c -> its code, address and size of the way in"""
    subprocess.run(['sh', ROOT / 'native/build.sh', o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('readelf', '-sW', '%s.elf' % o).splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('readelf', '-r', '%s.elf' % o)
    return Path('%s.bin' % o).read_bytes(), int(s[1], 16), int(s[2])


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); nl = patch_lib(lib, *native(w / 'ae')); assert n5[:8] == c5[:8], 'dex version'
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('classes5 changed:', sorted(ch)); print('new:', len(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == CH5 and set(a) <= set(b) and all(k.startswith(('LX96Sharp490;', 'LX96Lamp490;', 'LX96Move490;')) for k in set(b) - set(a))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    for n, v in (('classes5.dex', n5), ('libx96cfa187.so', nl), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
