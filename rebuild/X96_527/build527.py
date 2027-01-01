#!/usr/bin/env python3
"""X96_527 = X96_526, and a room by day is no longer taken for outdoors at dusk: how high the sun stands and how much light that gives outside decide now, not only the colour of the light and the distance in focus.
classes5 only: X96Day527 new, X96Corner502.plan (and far, which X96Day527 calls), start line.

Usage: python3 build527.py XENIUS_X96_526_UNSIGNED.apk XENIUS_X96_527_UNSIGNED.apk      (no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch527 import patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import dex, tyck
L = 'lib/arm64-v8a/'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '279ac6b8b87b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': '677aaeed7445', L + 'libx96learn524.so': '65226ef5357a', L + 'libx96near526.so': '6d3e20828264', L + 'libx96res525.so': 'c446a9efbb75', L + 'libx96light521.so': '7db69276f6c5', L + 'libx96haze519.so': 'a45b9d5d1fb4',
          L + 'libx96tone520.so': '8e35b9dccf5e', L + 'libx96cfa187.so': '50d0abe34e3e', L + 'libx96fin507.so': 'b825d0bb0b24', L + 'libgcastartup.so': '2103c54ebba1'}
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
        for n, h in PARENT.items(): assert h and sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    n5, differ, new, other = change(c5, patch5); print('classes5: changed', ', '.join(differ), '| new', ', '.join(new))
    assert differ == ['X96Corner502;->far', 'X96Corner502;->plan', 'acquire;->run'], differ
    assert new == ['X96Day527;-><init>'] + ['X96Day527;->' + n for n in ('clear', 'height', 'more', 'out', 'part', 'place', 'say', 'sun')] and other == {'LX96Day527;'}, (new, other)
    a, b = typed(c5), typed(n5); assert a == b and len(b) == 3 and all(x.startswith('Lacquire; crg212(') for x in b), b; print('registers, classes5: nothing new, %d old notes in crg212' % len(b))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None; print('APK: %d files, 1 changed' % len(q))
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
