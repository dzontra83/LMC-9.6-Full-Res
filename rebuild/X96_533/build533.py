#!/usr/bin/env python3
"""X96_533 = X96_532 with five sliders for the look of a photo (contrast, shadows, saturation, vibrance, tint): a round button in the viewfinder, a card under the shutter button, live in the viewfinder, the same in the photo before its JPEG is made.
classes5 (X96Look533, X96Panel533, X96Back533 new, X96Lut492, acquire), classes4 (LMC's AuxButtonsLayout), libx96look533.so (new).

Usage: python3 build533.py XENIUS_X96_532_UNSIGNED.apk XENIUS_X96_533_UNSIGNED.apk      (clang and ld.lld (LLVM 18); no apktool.jar, no D8. smali/ comes from java/ by java/build.sh, which needs javac)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch533 import patch4, patch5
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import accck, dex, tyck
L = 'lib/arm64-v8a/'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '279ac6b8b87b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': '22efead42eca', 'lib/arm64-v8a/libx96cfa187.so': 'ba34704b4c32', 'lib/arm64-v8a/libx96fin507.so': 'f319dc0aace8', 'lib/arm64-v8a/libx96learn524.so': '65226ef5357a', 'lib/arm64-v8a/libx96near526.so': '6d3e20828264', 'lib/arm64-v8a/libx96res525.so': 'c446a9efbb75', 'lib/arm64-v8a/libx96light521.so': '49128f73d07e', 'lib/arm64-v8a/libx96haze519.so': 'a45b9d5d1fb4', 'lib/arm64-v8a/libx96tone520.so': '8e35b9dccf5e', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96soft496.so': 'd546fe282162'}
SO = L + 'libx96look533.so'; AUX = 'mod/lens/mdmitriev/AuxButtonsLayout;'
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
    with tempfile.TemporaryDirectory() as t: p = Path(t) / 'so'; subprocess.run(['sh', ROOT / 'native/build.sh', p], check=True); so = p.read_bytes()
    n5, differ, new, other = change(c5, patch5); print('classes5: changed', ', '.join(differ), '| new', ', '.join(new))
    assert differ == ['X96Lut492;->draw', 'X96Lut492;->next', 'X96Lut492;->start', 'X96Lut492;->still', 'acquire;->apply', 'acquire;->rg', 'acquire;->run'], differ
    assert other == {'LX96Look533;', 'LX96Panel533;', 'LX96Back533;'} and all(n.split(';')[0] in ('X96Look533', 'X96Panel533', 'X96Back533') for n in new), (new, other)
    a, b = typed(c5), typed(n5); assert a == b and len(b) == 3 and all(x.startswith('Lacquire; crg212(') for x in b), b; print('registers, classes5: nothing new, %d old notes in crg212' % len(b))
    c4 = rest_[3]; n4, differ, new, other = change(c4, patch4); print('classes4: changed', ', '.join(differ)); assert differ == [AUX + '->onLayout'] and not new and not other, (differ, new, other); assert typed(c4, 'L' + AUX) == typed(n4, 'L' + AUX)
    with tempfile.TemporaryDirectory() as t:
        d = []; [(Path(t) / str(i)).write_bytes(b_) and d.append(dex.Dex(str(Path(t) / str(i)))) for i, b_ in enumerate([n5] + rest_[:3] + [n4])]; no = accck.check(d[0], d[1:]) + accck.check(d[4], d[:4]); assert not no, no; print('access rights, classes5 and 4: nothing wrong')
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, 'classes4.dex': n4}, {SO: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) - set(p) == {SO} and not set(p) - set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex', 'classes4.dex'} and y.testzip() is None; print('APK: %d files, 2 changed, 1 new' % len(q))
    for n, v in (('classes5.dex', n5), ('classes4.dex', n4), (SO.split('/')[-1], so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
