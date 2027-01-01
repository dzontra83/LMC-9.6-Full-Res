#!/usr/bin/env python3
"""X96_530 = X96_529, and bright hair under lamps looks natural: GR1 lays the photo on a frame that holds it, as bright as before; the highlight step (496) no longer lifts it to white when nothing else in the picture is bright.
classes5 (X96Bright530 new; acquire, X96Dark483 and X96Soft496 ask it), libx96cfa187.so (native/ae530.c).

Usage: python3 build530.py XENIUS_X96_529_UNSIGNED.apk XENIUS_X96_530_UNSIGNED.apk      (clang, ld.lld, llvm-objcopy, llvm-readelf (LLVM 18); no JDK, no apktool.jar: tools/dex/pysmali.py)
Same file every time."""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT))
from patch530 import patch5, patch_lib
from pysmali import PyDex, mtext
from xasm import rebuild_apk
import dex, tyck
L = 'lib/arm64-v8a/'; LIB = L + 'libx96cfa187.so'
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': '279ac6b8b87b', 'classes3.dex': '920b3f027e50', 'classes4.dex': '85292bdddee9', 'classes5.dex': 'deae7eda8497', 'lib/arm64-v8a/libx96cfa187.so': '187a6a0a82d0', 'lib/arm64-v8a/libx96fin507.so': 'f319dc0aace8', 'lib/arm64-v8a/libx96learn524.so': '65226ef5357a', 'lib/arm64-v8a/libx96near526.so': '6d3e20828264', 'lib/arm64-v8a/libx96res525.so': 'c446a9efbb75', 'lib/arm64-v8a/libx96light521.so': '49128f73d07e', 'lib/arm64-v8a/libx96haze519.so': 'a45b9d5d1fb4', 'lib/arm64-v8a/libx96tone520.so': '8e35b9dccf5e', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96soft496.so': 'd546fe282162'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def native(o):
    """ae530.c -> its code, address and size of the way in"""
    subprocess.run(['sh', str(ROOT / 'native/build.sh'), o], check=True); out = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
    s, = [l.split() for l in out('llvm-readelf', '-sW', o + '.elf').splitlines() if l.endswith(' d484')]; assert 'There are no relocations' in out('llvm-readelf', '-r', o + '.elf'); return Path(o + '.bin').read_bytes(), int(s[1], 16), int(s[2])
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
        c5, lib = z.read('classes5.dex'), z.read(LIB)
    n5, differ, new, other = change(c5, patch5); print('classes5: changed', ', '.join(differ), '| new', ', '.join(new))
    assert differ == ['X96Dark483;->release', 'X96Soft496;->y', 'acquire;->run'], differ
    assert new == ['X96Bright530;-><init>'] + ['X96Bright530;->' + n for n in ('base', 'half', 'keep', 'lost', 'off', 'put', 'stretch')] and other == {'LX96Bright530;'}, (new, other)
    a, b = typed(c5), typed(n5); assert a == b and len(b) == 3 and all(x.startswith('Lacquire; crg212(') for x in b), b; print('registers, classes5: nothing new, %d old notes in crg212' % len(b))
    with tempfile.TemporaryDirectory() as t: nl = patch_lib(lib, *native(t + '/ae'))
    rebuild_apk(str(src), str(out), {'classes5.dex': n5, LIB: nl}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(q) == set(p) and {k for k in p if p[k] != q[k]} == {'classes5.dex', LIB} and y.testzip() is None; print('APK: %d files, 2 changed' % len(q))
    for n, v in (('classes5.dex', n5), ('libx96cfa187.so', nl), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
