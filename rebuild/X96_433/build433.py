"""X96_433 = 432 + the camera id actually follows the soft lens switch.
classes7 v4: soft switch also stores the chosen id in System property 'GetCurrentLens' (walk cap 3000).
classes5: acquire.apply('open', id) returns that id for rear opens (not 1 / 6).
classes2: Lpee;->b (CameraDeviceOpenerImpl#open) now opens the id the hook returns (and stores it in Lpee.a).
Usage: python3 build433.py XENIUS_X96_432_UNSIGNED.apk XENIUS_X96_433_UNSIGNED.apk"""
import hashlib, subprocess, sys, os
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = '8f9cb6828153c0aa4eb6b560986f5a3c3a7264964e38dae6ff5d436b3314dba3'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert sha(src.read_bytes()) == PARENT_APK and not out.exists()
sys.path.insert(0, str(ROOT)); import patch433
c7 = '/tmp/classes7_433.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast433.py'), c7], check=True)
with ZipFile(src) as z: c2, c5 = z.read('classes2.dex'), z.read('classes5.dex')
new = {'classes2.dex': patch433.c2(c2), 'classes5.dex': patch433.c5(c5), 'classes7.dex': open(c7, 'rb').read()}
sys.path.insert(0, str(ROOT.parent / 'X96_406_410')); import build404
cur = src
for i, (n, data) in enumerate(new.items()):
    dst = out if i == len(new) - 1 else Path(f'/tmp/_b433_{i}.apk')
    if dst.exists(): dst.unlink()
    build404.DEX = n; build404.repack(cur, dst, data); cur = dst
with ZipFile(out) as z, ZipFile(src) as s:
    assert z.testzip() is None
    for n in s.namelist():
        assert z.read(n) == (new[n] if n in new else s.read(n)), n
for n, b in new.items(): print(n, 'SHA-256', sha(b))
print('APK SHA-256', sha(out.read_bytes()))
