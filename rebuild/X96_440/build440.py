"""X96_440 = 439 + HDR+ uses the selected lens static metadata after a soft switch: classes.dex Lila.b reads
System property Gcam#provide (via rewritten dead Lgf.x), classes7 v11 sets it (gidx).
Usage: python3 build440.py XENIUS_X96_439_UNSIGNED.apk XENIUS_X96_440_UNSIGNED.apk"""
import hashlib, subprocess, sys
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = 'abc94b06d5a96535c16c4f7131c86485a967bacb351c88f8a48ac529f64e396b'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert sha(src.read_bytes()) == PARENT_APK and not out.exists()
sys.path.insert(0, str(ROOT)); import patch440
c7 = '/tmp/classes7_440.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast440.py'), c7], check=True)
with ZipFile(src) as z: c1 = z.read('classes.dex')
new = {'classes.dex': patch440.c1(c1), 'classes7.dex': open(c7, 'rb').read()}
sys.path.insert(0, str(ROOT.parent / 'X96_406_410')); import build404
cur = src
for i, (n, data) in enumerate(new.items()):
    dst = out if i == len(new) - 1 else Path(f'/tmp/_b440_{i}.apk')
    if dst.exists(): dst.unlink()
    build404.DEX = n; build404.repack(cur, dst, data); cur = dst
with ZipFile(out) as z, ZipFile(src) as s:
    assert z.testzip() is None
    for n in s.namelist(): assert z.read(n) == (new[n] if n in new else s.read(n)), n
for n, b in new.items(): print(n, 'SHA-256', sha(b))
print('APK SHA-256', sha(out.read_bytes()))
