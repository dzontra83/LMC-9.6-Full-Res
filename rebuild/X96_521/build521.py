#!/usr/bin/env python3
"""X96_521 = X96_520, and GCam's finish no longer cuts red, green and blue one by one at white: lamps, the sun and bright windows without burnt patches. classes5 (X96Light521 new, one line in acquire, two in X96Soft496), libx96light521.so (new).

Usage: python3 build521.py XENIUS_X96_520_UNSIGNED.apk XENIUS_X96_521_UNSIGNED.apk      (clang and ld.lld (LLVM 18); no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch521 import patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '8029a6e6f24b', 'classes3.dex': '920b3f027e50', 'classes4.dex': 'd8f8db06e849', 'classes5.dex': '2eb3e2030b3d', 'lib/arm64-v8a/libx96haze519.so': 'a45b9d5d1fb4', 'lib/arm64-v8a/libx96tone520.so': '8e35b9dccf5e',
          'lib/arm64-v8a/libx96cfa187.so': '50d0abe34e3e', 'lib/arm64-v8a/libx96fin507.so': 'bef0f338fc93', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1'}
SO = 'lib/arm64-v8a/libx96light521.so'
sha = lambda b: hashlib.sha256(b).hexdigest()


def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}
def rest(D): return {k.type: tuple(map(repr, (k.values, k.acc, k.sup, k.ifs, k.sf, k.inf, k.ann))) for k in D.K}               # starting values, fields, parents, annotations


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: subprocess.run(['sh', ROOT / 'native/build.sh', Path(t) / 'l.so'], check=True); so = (Path(t) / 'l.so').read_bytes()
    D5 = PyDex(c5); assert D5.write() == c5, 'the tool does not write the parent the same'
    patch5(D5); n5 = D5.write(); N = PyDex(n5); assert N.write() == n5 and n5[:8] == c5[:8]; O = PyDex(c5); a, b = code(O), code(N); differ = sorted(k.split('(')[0][1:] for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1])))
    new = {k.split(';->')[0][1:] for k in set(b) - set(a)}; print('classes5: changed', ', '.join(differ), '| new', ', '.join(sorted(new))); assert not set(a) - set(b) and new == {'X96Light521'} and differ == ['X96Soft496;->y', 'acquire;->apply', 'acquire;->run'], differ
    x, y = rest(O), rest(N); assert set(y) - set(x) == {'LX96Light521;'} and all(x[k] == y[k] for k in x), 'the old classes'
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None; print('APK: %d files, 1 changed, 1 new' % len(q))
    for n, v in (('classes5.dex', n5), (SO.split('/')[-1], so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
