"""X96_426 = 425 + LMC profile 2 DCG = 12 MP (Experimental off). Parent: X96_425 APK.
Usage: python3 build426.py XENIUS_X96_425_UNSIGNED.apk XENIUS_X96_426_UNSIGNED.apk
Only classes5.dex changes; every other APK entry is copied byte for byte (repack from rebuild/X96_406_410)."""
import hashlib, shutil, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = '776776714b4341c365a31fee6889484da6ac384e5f76e07acbcfbf28adf6bab2'
PARENT_DEX = '45764d7c2f9c1ae6e6db2557690a0252127dfc16ac39c836d318d3ab8d6c3a05'
DEX = 'classes5.dex'
def sha(b): return hashlib.sha256(b).hexdigest()


def make_dex(blob, work):
    assert sha(blob) == PARENT_DEX, 'parent is not X96_425 classes5'
    (work / 'base.dex').write_bytes(blob)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp426.py', 'dex.py'):
        shutil.copyfile(ROOT / n, work / n)
    sys.path[:0] = [str(work)]
    from temp426 import assemble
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
    raw = src.read_bytes(); assert sha(raw) == PARENT_APK, 'parent is not the X96_425 APK'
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
