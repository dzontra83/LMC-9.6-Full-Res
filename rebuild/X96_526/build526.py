#!/usr/bin/env python3
"""X96_526 = X96_525, and near things (a star on the tree, twigs, flowers before a wall) are lined up too before merge 1 (GR1) puts the frames together; the 35 mm loses its green corners and pink middle (vivo's lens table put right before GCam reads it), and what the owner's lamp photos taught GCam counts under lamps only, not in rooms by day.
classes5 (X96Near526 and X96Tint526 new, X96Learn524.much new, press, two calls, start line), classes2 (GCam's tbt.q), libx96learn524.so, libx96near526.so (new).

Usage: python3 build526.py XENIUS_X96_525_UNSIGNED.apk XENIUS_X96_526_UNSIGNED.apk      (clang and ld.lld (LLVM 18); no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch526 import patch2, patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import dex, tyck
L = 'lib/arm64-v8a/'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '8029a6e6f24b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': 'f5321dea21cc', L + 'libx96learn524.so': '07f6715b7846', L + 'libx96res525.so': 'c446a9efbb75', L + 'libx96light521.so': '7db69276f6c5', L + 'libx96haze519.so': 'a45b9d5d1fb4',
          L + 'libx96tone520.so': '8e35b9dccf5e', L + 'libx96cfa187.so': '50d0abe34e3e', L + 'libx96fin507.so': 'b825d0bb0b24', L + 'libgcastartup.so': '2103c54ebba1'}
SO, NEAR = L + 'libx96learn524.so', L + 'libx96near526.so'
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
        c5, c2 = z.read('classes5.dex'), z.read('classes2.dex')
    with tempfile.TemporaryDirectory() as t: so, near = ((subprocess.run(['sh', ROOT / 'native/build.sh', k, Path(t) / k], check=True), (Path(t) / k).read_bytes())[1] for k in ('learn', 'near'))
    n5, differ, new, other = change(c5, patch5); print('classes5: changed', ', '.join(differ), '| new', ', '.join(new))
    assert [d for d in differ if d != 'X96Learn524;-><clinit>'] == ['X96Learn524;->press', 'X96Soft496;->y', 'acquire;->apply', 'acquire;->run'], differ
    assert [n for n in new if not n.startswith(('X96Tint526;', 'X96Near526;')) and n != 'X96Learn524;-><clinit>'] == ['X96Learn524;->much'] and other == {'LX96Learn524;', 'LX96Tint526;', 'LX96Near526;'}, (new, other)
    e = typed(n5); assert len(e) == 3 and all(x.startswith('Lacquire; crg212(') for x in e), e; print('registers, classes5: nothing new, %d old notes in crg212' % len(e))
    n2, differ, new, other = change(c2, patch2); print('classes2: changed', ', '.join(differ)); assert differ == ['tbt;->q'] and not new and not other, (differ, new, other); a, b = (typed(x, 'Ltbt;') for x in (c2, n2)); assert a == b, (a, b); print('registers, classes2: nothing new in tbt, %d old notes' % len(a))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, 'classes2.dex': n2, SO: so}, {NEAR: near})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {NEAR} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex', 'classes2.dex', SO} and y.testzip() is None; print('APK: %d files, 3 changed, 1 new' % len(q))
    for n, v in (('classes5.dex', n5), ('classes2.dex', n2), (SO.split('/')[-1], so), (NEAR.split('/')[-1], near), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
