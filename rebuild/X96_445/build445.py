#!/usr/bin/env python3
"""X96_445 = 444 + ultra-wide lens distortion correction on the final RGB (12 MP / DCG and 50 MP).
Changes: classes5.dex (acquire.rg + startup marker, temp445.py) and lib/arm64-v8a/libx96hl382.so (native/hl445.c =
X96_382 hl382.c byte-identical modes 1-3 + mode 4 from native/ldc445.h). Everything else byte-identical to 444.
Usage: python3 build445.py XENIUS_X96_444_UNSIGNED.apk XENIUS_X96_445_UNSIGNED.apk
Parent check is by dex / lib hashes (APK bytes differ between zlib builds)."""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
from repack import repack
ROOT = Path(__file__).resolve().parent
PARENT = {'classes5.dex': '395b1b9503ff6e54ecd4034b4d2b4139080542ee948aa47daaeb9da7fb08490b',
          'classes7.dex': '49aaa8885d77a7563913ac4fac31f058ff11d9fa168207838cd0bed21e3f6ba1',
          'lib/arm64-v8a/libx96hl382.so': '3b7ab5bcaba2adcddb3080c251fbe41080ac593495128613bf587c6b7b7cb598'}
LIB = 'lib/arm64-v8a/libx96hl382.so'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)) == h, n
    c5 = z.read('classes5.dex')
lib = (ROOT / 'libx96hl382.so').read_bytes()
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp445.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp445 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    # every method except acquire.rg disassembles identically (strings resolved)
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    assert ka.keys() == kb.keys()
    diff = sorted(k for k in ka if ka[k] != kb[k])
    marker = [k for k in diff if 'X96_305 exact' in ka[k]]
    assert set(diff) - set(marker) == {'Lacquire;->rg(Lcom/google/googlex/gcam/InterleavedImageU8;)V'}, diff
    for k in marker:
        if k != 'Lacquire;->rg(Lcom/google/googlex/gcam/InterleavedImageU8;)V':
            assert ka[k].replace('NO WARMUP', '') .split('X96_305')[0] == kb[k].split('X96_305')[0], k
    print('classes5 changed methods:', diff)
repack(src, out, {'classes5.dex': c5n, LIB: lib})
print('classes5.dex SHA-256', sha(c5n)); print(LIB, 'SHA-256', sha(lib)); print('APK SHA-256', sha(out.read_bytes()))
