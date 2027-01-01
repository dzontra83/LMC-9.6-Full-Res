#!/usr/bin/env python3
"""X96_523 = X96_522, and the tone curve of the settings reaches white without a jump (LMC's RamPatcher.setToneCurve in classes4 asks the new X96Top523), by day the sun is drawn as Ray and RawR draw it: a small core,
a soft glow in the colour of its light. classes5 (X96Light521, X96Top523, X96Fine507.go, start line in acquire), libx96light521.so, libx96fin507.so.

Usage: python3 build523.py XENIUS_X96_522_UNSIGNED.apk XENIUS_X96_523_UNSIGNED.apk      (clang and ld.lld (LLVM 18); no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch523 import patch4, patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '8029a6e6f24b', 'classes3.dex': '920b3f027e50', 'classes4.dex': 'd8f8db06e849', 'classes5.dex': 'd399b8847a53', 'lib/arm64-v8a/libx96light521.so': '992b26874fbe', 'lib/arm64-v8a/libx96haze519.so': 'a45b9d5d1fb4', 'lib/arm64-v8a/libx96tone520.so': '8e35b9dccf5e',
          'lib/arm64-v8a/libx96cfa187.so': '50d0abe34e3e', 'lib/arm64-v8a/libx96fin507.so': 'bef0f338fc93', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1'}
SO, FIN = 'lib/arm64-v8a/libx96light521.so', 'lib/arm64-v8a/libx96fin507.so'
sha = lambda b: hashlib.sha256(b).hexdigest()


def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}
def rest(D): return {k.type: tuple(map(repr, (k.values, k.acc, k.sup, k.ifs, k.sf, k.inf, k.ann))) for k in D.K}               # starting values, fields, parents, annotations


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5, c4 = z.read('classes5.dex'), z.read('classes4.dex')
    with tempfile.TemporaryDirectory() as t: subprocess.run(['sh', ROOT / 'native/build.sh', Path(t) / 'l.so', Path(t) / 'f.so'], check=True); so, fin = ((Path(t) / n).read_bytes() for n in ('l.so', 'f.so'))
    def through(name, old, patch):
        """-> the new file, methods that differ, classes with new methods, classes whose fields, parents or starting values differ"""
        D = PyDex(old); assert D.write() == old, 'the tool does not write the parent the same'
        patch(D); new = D.write(); N = PyDex(new); assert N.write() == new and new[:8] == old[:8]; O = PyDex(old); a, b, x, y = code(O), code(N), rest(O), rest(N); assert not set(a) - set(b) and not set(x) - set(y)
        r = sorted(k.split('(')[0][1:] for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1]))), {k.split(';->')[0][1:] for k in set(b) - set(a)}, {k for k in y if x.get(k) != y[k]}
        print(name + ': changed', ', '.join(r[0]), '| new', ', '.join(sorted(r[1])) or 'nothing'); return (new, x, y) + r
    n5, x, y, differ, new, other = through('classes5', c5, patch5); L, T = 'LX96Light521;', 'LX96Top523;'
    assert differ == ['X96Fine507;->go', 'X96Light521;->press', 'X96Light521;->tell', 'acquire;->run'] and new == {'X96Light521', 'X96Top523'} and other == {L, T} and T not in x and x[L][:4] == y[L][:4], (differ, new, other)
    n4, x, y, differ, new, other = through('classes4', c4, patch4); assert differ == ['com/RamPatcher;->setToneCurve'] and not new and not other, (differ, new, other)
    rebuild_apk(str(src), str(out), {'classes4.dex': n4, 'classes5.dex': n5, SO: so, FIN: fin}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(p) == set(q) and {k for k in p if p[k] != q[k]} == {'classes4.dex', 'classes5.dex', SO, FIN} and y.testzip() is None; print('APK: %d files, 4 changed' % len(q))
    for n, v in (('classes4.dex', n4), ('classes5.dex', n5), (SO.split('/')[-1], so), (FIN.split('/')[-1], fin), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
