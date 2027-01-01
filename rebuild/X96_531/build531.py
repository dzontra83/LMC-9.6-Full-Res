#!/usr/bin/env python3
"""X96_531 = X96_530, whose step for bright hair never ran on the phone: it called a private method of another class. Now it may, and the code is checked for access rights before the APK is made (tools/dex/accck.py).
classes5 (acquire, X96Base529, X96Bright530).

Usage: python3 build531.py XENIUS_X96_530_UNSIGNED.apk XENIUS_X96_531_UNSIGNED.apk      (no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch531 import patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import accck, dex, tyck
L = 'lib/arm64-v8a/'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '279ac6b8b87b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': 'd224f841bc63', 'lib/arm64-v8a/libx96cfa187.so': 'ba34704b4c32', 'lib/arm64-v8a/libx96fin507.so': 'f319dc0aace8', 'lib/arm64-v8a/libx96learn524.so': '65226ef5357a', 'lib/arm64-v8a/libx96near526.so': '6d3e20828264', 'lib/arm64-v8a/libx96res525.so': 'c446a9efbb75', 'lib/arm64-v8a/libx96light521.so': '49128f73d07e', 'lib/arm64-v8a/libx96haze519.so': 'a45b9d5d1fb4', 'lib/arm64-v8a/libx96tone520.so': '8e35b9dccf5e', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96soft496.so': 'd546fe282162'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def code(D): return {mtext(e[0]): (e[1], e[2]) for k in D.K for e in k.dm + k.vm}
def rest(D): return {k.type: tuple(map(repr, (k.values, k.acc, k.sup, k.ifs, k.sf, k.inf, k.ann))) for k in D.K}               # starting values, fields, parents, annotations
def typed(b, cls=None):
    """what the register check says about every method (of one class); Android refuses a class with such a mistake"""
    with tempfile.TemporaryDirectory() as t: p = Path(t) / 'x.dex'; p.write_bytes(b); d = dex.Dex(str(p))
    d.b = b; d.static = tyck.static_map(d); c = tyck.Checker(d); return sorted({str(e) for m in d.code if cls is None or d.mname(m).startswith(cls) for e in c.check(m)})
def change(old, patch):
    """-> the new file, the methods that differ, new ones, classes whose fields or the like differ"""
    D = PyDex(old); assert D.write() == old, 'the tool does not write the parent the same'
    patch(D); new = D.write(); N = PyDex(new); assert N.write() == new and new[:8] == old[:8]; O = PyDex(old); a, b, x, y = code(O), code(N), rest(O), rest(N); assert not set(a) - set(b) and not set(x) - set(y)
    return new, sorted(k.split('(')[0][1:] for k in set(a) & set(b) if a[k][0] != b[k][0] or (a[k][1] is None) != (b[k][1] is None) or (a[k][1] and not a[k][1].same(b[k][1]))), sorted(k.split('(')[0][1:] for k in set(b) - set(a)), {k for k in y if x.get(k) != y[k]}


if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5, rest_ = z.read('classes5.dex'), [z.read(n) for n in ('classes.dex', 'classes2.dex', 'classes3.dex', 'classes4.dex')]
    n5, differ, new, other = change(c5, patch5); print('classes5: changed', ', '.join(differ), '| new', ', '.join(new))
    assert differ == ['X96Base529;->light', 'X96Bright530;->half', 'acquire;->run'], differ
    assert new == [] and other == set(), (new, other)
    a, b = typed(c5), typed(n5); assert a == b and len(b) == 3 and all(x.startswith('Lacquire; crg212(') for x in b), b; print('registers, classes5: nothing new, %d old notes in crg212' % len(b))
    with tempfile.TemporaryDirectory() as t:
        d = []; [(Path(t) / str(i)).write_bytes(b_) and d.append(dex.Dex(str(Path(t) / str(i)))) for i, b_ in enumerate([n5, c5] + rest_)]; no = accck.check(d[0], d[2:]); was = accck.check(d[1], d[2:]); assert not no and len(was) == 2, (no, was); print('access rights, classes5: nothing wrong; 530 had', len(was))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None; print('APK: %d files, 1 changed' % len(q))
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
