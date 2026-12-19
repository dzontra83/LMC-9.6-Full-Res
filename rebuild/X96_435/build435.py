"""X96_435 = 434 with classes7 v6: the start lens Lpnt (held by kog and GCam's modules) gets every instance field of a fresh Lpnt for the new lens.
Lpoi.a(Lpnx.b(LensValue.CurrentLensID())), the runtime equivalent of MSL's Lpoh.j / Lkzv.a CurrentLensID patches).
Usage: python3 build431.py XENIUS_X96_430_UNSIGNED.apk XENIUS_X96_431_UNSIGNED.apk  (only classes7.dex changes)"""
import hashlib, subprocess, sys
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = 'ca814003adbb1585a4261273c42ad339cbe62ca85c6529316161300af2288aba'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert sha(src.read_bytes()) == PARENT_APK and not out.exists()
c7 = '/tmp/classes7_435.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast435.py'), c7], check=True); c7b = open(c7, 'rb').read()
sys.path.insert(0, str(ROOT.parent / 'X96_406_410')); import build404
build404.DEX = 'classes7.dex'; build404.repack(src, out, c7b)
with ZipFile(out) as z, ZipFile(src) as s:
    assert z.testzip() is None and z.read('classes7.dex') == c7b
    for n in s.namelist():
        if n != 'classes7.dex': assert z.read(n) == s.read(n), n
print('classes7 SHA-256', sha(c7b)); print('APK SHA-256', sha(out.read_bytes()))
