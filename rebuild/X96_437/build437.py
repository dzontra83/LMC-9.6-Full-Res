"""X96_437 = 436 + LMC camera id list = (current back, current front, other rear lenses) when x96_lens430_on.txt is set,
so GCam's app-wide setup (Gcam static metadata / stream sizes) covers every rear lens; activity recreate picks the lens.
classes4: IdentifyIds.getCameraIdList -> camera_fast_restart.getCameraIdList (in place). classes7 v8.
Usage: python3 build437.py XENIUS_X96_436_UNSIGNED.apk XENIUS_X96_437_UNSIGNED.apk"""
import hashlib, subprocess, sys
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = '4045c078bebca1c7bfbeae838c77ffa975ed97e6ea5cd3bafd7f9b526f79f15c'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert sha(src.read_bytes()) == PARENT_APK and not out.exists()
sys.path.insert(0, str(ROOT)); import patch437
c7 = '/tmp/classes7_437.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast437.py'), c7], check=True)
with ZipFile(src) as z: c4 = z.read('classes4.dex')
new = {'classes4.dex': patch437.c4(c4), 'classes7.dex': open(c7, 'rb').read()}
sys.path.insert(0, str(ROOT.parent / 'X96_406_410')); import build404
cur = src
for i, (n, data) in enumerate(new.items()):
    dst = out if i == len(new) - 1 else Path(f'/tmp/_b437_{i}.apk')
    if dst.exists(): dst.unlink()
    build404.DEX = n; build404.repack(cur, dst, data); cur = dst
with ZipFile(out) as z, ZipFile(src) as s:
    assert z.testzip() is None
    for n in s.namelist(): assert z.read(n) == (new[n] if n in new else s.read(n)), n
for n, b in new.items(): print(n, 'SHA-256', sha(b))
print('APK SHA-256', sha(out.read_bytes()))
