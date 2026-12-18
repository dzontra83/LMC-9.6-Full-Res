#!/usr/bin/env python3
"""X96_421b = 420 + tele / 200 mm ZSL at the 50 MP HAL ceiling ISO 3200 (main as 420). Parent: X96_420 APK.
Usage: python3 build421.py XENIUS_X96_420_UNSIGNED.apk XENIUS_X96_421b_UNSIGNED.apk
Only classes5.dex changes; every other APK entry is copied byte for byte (repack from rebuild/X96_406_410)."""
import hashlib, shutil, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = '6b3f3bf3b2d232cdcfb951b89f256f9deeaf2c32870abb0e6bb8108a21e8a2a5'
PARENT_DEX = 'f0d90342bb072db7a3798b8432330fc7ed4906d45f84bbd0617d01268b818042'
DEX = 'classes5.dex'
def sha(b): return hashlib.sha256(b).hexdigest()


def make_dex(blob, work):
    assert sha(blob) == PARENT_DEX, 'parent is not X96_420 classes5'
    (work / 'base.dex').write_bytes(blob)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp421b.py', 'dex.py'):
        shutil.copyfile(ROOT / n, work / n)
    sys.path[:0] = [str(work)]
    from temp421b import assemble
    from dex import Dex
    data, changed, marker = assemble()
    dst = work / DEX; dst.write_bytes(data)
    old, new = Dex(work / 'base.dex'), Dex(dst)
    assert new.types == old.types and new.protos == old.protos
    assert new.methods == old.methods and new.fields == old.fields
    assert set(new.code) == set(old.code)
    assert new.strings == sorted(set(new.strings))
    listing = []
    for mi in sorted(old.code):
        before, after = old.dis(mi), new.dis(mi)
        if mi not in changed:
            assert after == before.replace(*marker), old.mname(mi)
        else:
            assert before != after; listing.append(after)
    print('Checked every unchanged method; changed:', sorted(changed))
    return dst, '\n\n'.join(listing) + '\n'


def main(src, out):
    assert __debug__ and not out.exists()
    raw = src.read_bytes(); assert sha(raw) == PARENT_APK, 'parent is not the X96_420 APK'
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
