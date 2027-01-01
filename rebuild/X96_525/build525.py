#!/usr/bin/env python3
"""X96_525 = X96_524, and merge 1 (GR1) gets a last step made for quad frames: moving things keep their detail and colour.
classes5 (X96Res525 new, X96Learn524.press repaired, acquire.apply, X96Soft496.y, start line), libx96res525.so new.

Usage: python3 build525.py XENIUS_X96_524_UNSIGNED.apk XENIUS_X96_525_UNSIGNED.apk      (clang and ld.lld (LLVM 18); no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch525 import patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import dex, tyck
L = 'lib/arm64-v8a/'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '8029a6e6f24b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': '4a171a7d23f3', L + 'libx96learn524.so': '07f6715b7846', L + 'libx96light521.so': '7db69276f6c5', L + 'libx96haze519.so': 'a45b9d5d1fb4',
          L + 'libx96tone520.so': '8e35b9dccf5e', L + 'libx96cfa187.so': '50d0abe34e3e', L + 'libx96fin507.so': 'b825d0bb0b24', L + 'libgcastartup.so': '2103c54ebba1'}
SO = L + 'libx96res525.so'
sha = lambda b: hashlib.sha256(b).hexdigest()


def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}
def typed(b):
    """what the register check says about every method; Android refuses a class with such a mistake"""
    with tempfile.TemporaryDirectory() as t: p = Path(t) / 'x.dex'; p.write_bytes(b); d = dex.Dex(str(p))
    d.b = b; d.static = tyck.static_map(d); c = tyck.Checker(d); return sorted({str(e) for m in d.code for e in c.check(m)})
def rest(D): return {k.type: tuple(map(repr, (k.values, k.acc, k.sup, k.ifs, k.sf, k.inf, k.ann))) for k in D.K}               # starting values, fields, parents, annotations


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SO not in z.namelist(); c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: subprocess.run(['sh', ROOT / 'native/build.sh', Path(t) / 'l.so'], check=True); so = (Path(t) / 'l.so').read_bytes()
    D = PyDex(c5); assert D.write() == c5, 'the tool does not write the parent the same'
    patch5(D); n5 = D.write(); N = PyDex(n5); assert N.write() == n5 and n5[:8] == c5[:8]; O = PyDex(c5); a, b, x, y = code(O), code(N), rest(O), rest(N); assert not set(a) - set(b) and not set(x) - set(y)
    differ = sorted(k.split('(')[0][1:] for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1]))); new, other = {k.split(';->')[0][1:] for k in set(b) - set(a)}, {k for k in y if x.get(k) != y[k]}
    print('classes5: changed', ', '.join(differ), '| new', ', '.join(sorted(new)))
    assert differ == ['X96Learn524;->press', 'X96Soft496;->y', 'acquire;->apply', 'acquire;->run'] and new == {'X96Res525'} and other == {'LX96Res525;'}, (differ, new, other)
    e = typed(n5); assert len(e) == 3 and all(x.startswith('Lacquire; crg212(') for x in e), e; print('registers: nothing new, %d old notes in crg212' % len(e))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None; print('APK: %d files, 1 changed, 1 new' % len(q))
    for n, v in (('classes5.dex', n5), (SO.split('/')[-1], so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
