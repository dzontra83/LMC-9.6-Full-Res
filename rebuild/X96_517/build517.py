#!/usr/bin/env python3
"""X96_517 = X96_516 with the room planned less far over a lamp in GR1, and with blurred SR and GR3 frames left out in little light too.

Usage: python3 build517.py XENIUS_X96_516_UNSIGNED.apk XENIUS_X96_517_UNSIGNED.apk      (needs clang, ld.lld, llvm-objcopy, llvm-readelf (LLVM 18). No JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch517 import LIB, TOUCHED, patch5, patch_lib
from pysmali import PyDex, mtext
from xasm import rebuild_apk
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '8029a6e6f24b', 'classes3.dex': '920b3f027e50', 'classes4.dex': 'd8f8db06e849', 'classes5.dex': 'b250fd82734d', LIB: '9513d8725291', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def native(o):
    """ae517.c -> its code, address and size of the way in"""
    subprocess.run(['sh', str(ROOT / 'native/build.sh'), o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('llvm-readelf', '-sW', o + '.elf').splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('llvm-readelf', '-r', o + '.elf'); return Path(o + '.bin').read_bytes(), int(s[1], 16), int(s[2])
def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    D5 = PyDex(c5); assert D5.write() == c5, 'the tool does not write the parent the same'
    patch5(D5); n5 = D5.write(); N = PyDex(n5); assert N.write() == n5 and n5[:8] == c5[:8]; a, b = code(PyDex(c5)), code(N); differ = sorted(k.split('(')[0][1:] for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1])))
    new = {k.split(';->')[0][1:] for k in set(b) - set(a)}; print('classes5: changed', ', '.join(differ), '| new', ', '.join(new)); assert not set(a) - set(b) and new == {'X96Room517'} and differ == ['X96Dark483;->ask', 'X96Dark483;->told', 'X96Sharp490;->dim', 'acquire;->run']
    with tempfile.TemporaryDirectory() as t: nl = patch_lib(lib, *native(t + '/ae'))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(p) == set(q) and {k for k in q if p[k] != q[k]} == {'classes5.dex', LIB} and y.testzip() is None; print('APK: %d files, 2 changed' % len(q))
    for n, v in (('classes5.dex', n5), ('libx96cfa187.so', nl), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
