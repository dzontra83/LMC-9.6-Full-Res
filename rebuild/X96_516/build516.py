#!/usr/bin/env python3
"""X96_516 = X96_515 without the 200 MP mode and ER, and with blurred GR1 frames left out in little light too.

Usage: python3 build516.py XENIUS_X96_515_UNSIGNED.apk XENIUS_X96_516_UNSIGNED.apk      (needs clang, ld.lld, llvm-objcopy, llvm-readelf or readelf (LLVM 18). No JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch516 import GONE, LIB, LIBS, TOUCHED, TOUCHED2, back, patch5, patch_lib
from pysmali import PyDex, mtext
from xasm import rebuild_apk
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': 'e2925b65b84e', 'classes4.dex': 'd8f8db06e849', 'classes5.dex': '39b4aa6f21de', LIB: 'd3eafc5889a4', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', LIBS[0]: '539de93c0196', LIBS[1]: 'f323a5c756d4'}
CLASSES2_507 = '8029a6e6f24b0776b467f5411a2bab3704aa57952c3b776e509a000beaada741'                       # ../X96_504/SHA256SUMS.txt; the same up to 507
sha = lambda b: hashlib.sha256(b).hexdigest()


def native(o):
    """ae516.c -> its code, address and size of the way in"""
    subprocess.run(['sh', str(ROOT / 'native/build.sh'), o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('llvm-readelf', '-sW', o + '.elf').splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('llvm-readelf', '-r', o + '.elf'); return Path(o + '.bin').read_bytes(), int(s[1], 16), int(s[2])
def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c2, c5, lib = (z.read(n) for n in ('classes2.dex', 'classes5.dex', LIB))
    D2, D5 = PyDex(c2), PyDex(c5); assert D2.write() == c2 and D5.write() == c5, 'the tool does not write the parent the same'
    back(D2, D5); n2 = D2.write(); assert sha(n2) == CLASSES2_507, 'classes2 is not that of 507'; print('classes2: byte for byte as in 507, before the 200 MP mode')
    ch = patch5(D5); n5 = D5.write(); N = PyDex(n5); assert N.write() == n5 and n5[:8] == c5[:8]; a, b = code(PyDex(c5)), code(N); differ = {k for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1]))}
    cls = lambda k: k.split(';->')[0][1:]; gone, new = set(a) - set(b), set(b) - set(a); print('classes5: %d methods gone with %s; new: %s; changed in %s' % (len(gone), ', '.join(g[1:] for g in GONE), sorted(k.split('(')[0] for k in new), sorted({cls(k) for k in differ})))
    assert all(cls(k).split('$')[0] in [g[1:] for g in GONE] for k in gone) and {cls(k) for k in differ} == set(TOUCHED) | {'X96Sharp490', 'X96Dark483', 'X96Merge478', 'X96Fine507'} and {cls(k) for k in new} == {'X96Mode516', 'X96Sharp490'}
    with tempfile.TemporaryDirectory() as t: nl = patch_lib(lib, *native(t + '/ae'))
    rebuild_apk(str(src), str(out), {'classes2.dex': n2, 'classes5.dex': n5, LIB: nl}, {}, LIBS)
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(p) - set(q) == set(LIBS) and not set(q) - set(p) and {k for k in q if p[k] != q[k]} == {'classes2.dex', 'classes5.dex', LIB} and y.testzip() is None; print('APK: %d files, 3 changed, 2 gone (%s)' % (len(q), ', '.join(l.split('/')[-1] for l in LIBS)))
    for n, v in (('classes2.dex', n2), ('classes5.dex', n5), ('libx96cfa187.so', nl), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
