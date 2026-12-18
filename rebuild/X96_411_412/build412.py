#!/usr/bin/env python3
"""X96_412 = 410 + warm same-session 329 skip, default ON (off: x96_warm411_off.txt). Parent: 410 classes5."""
import hashlib, shutil, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_DEX = '99d83d04b4daba1427787ec0ee59b132af3ad42298c1fc69cad4811c0db7947b'
DEX = 'classes5.dex'
def sha(b): return hashlib.sha256(b).hexdigest()

def make_dex(blob, work):
    assert sha(blob) == PARENT_DEX, 'parent is not X96_410 classes5'
    (work / 'base.dex').write_bytes(blob)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp412.py', 'dex.py'):
        shutil.copyfile(ROOT / n, work / n)
    sys.path[:0] = [str(work)]
    from temp412 import assemble
    from dex import Dex
    data, changed, marker = assemble()
    dst = work / DEX; dst.write_bytes(data)
    old, new = Dex(work / 'base.dex'), Dex(dst)
    sh = lambda i: i + (i >= 145)
    assert new.types == old.types and new.protos == old.protos
    assert new.methods[:145] + new.methods[146:] == old.methods
    assert new.mname(145) == 'LX96V;->ztemp411(Ljava/lang/Object;Ljava/lang/Object;)V'
    assert set(new.code) == {sh(i) for i in old.code} | {145}
    assert new.fields == old.fields
    assert new.strings == sorted(set(new.strings))
    listing = []
    for mi in old.code:
        before, after = old.dis(mi), new.dis(sh(mi))
        if mi not in changed:
            assert after == before.replace(*marker), old.mname(mi)
        else:
            assert before != after; listing.append(after)
    print('Checked every unchanged method; changed:', sorted(changed))
    listing.append(new.dis(145))
    return dst, '\n\n'.join(listing) + '\n'

def main(src, out):
    assert __debug__ and not out.exists()
    with ZipFile(src) as z: blob = z.read(DEX)
    sys.path.insert(0, str(ROOT.parent / 'X96_406_410'))
    from build404 import repack
    with tempfile.TemporaryDirectory() as t:
        dex, listing = make_dex(blob, Path(t))
        out.with_suffix('.methods.txt').write_text(listing)
        data = dex.read_bytes(); print('classes5 SHA-256', sha(data))
        repack(src, out, data)
    print('APK SHA-256', sha(out.read_bytes()))

if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
