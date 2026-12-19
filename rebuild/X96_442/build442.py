"""X96_442 = 441 + libgcam re-patch on a soft switch waits for the previous photo's final RGB (classes5 acquire.rg
stamps X96RG442); LMC frame data (suffix, colour transform, AWB, black level, noise model) switches when the next shot
is planned (classes7 v13 lmcj). Fixes 441, whose wait ended at the new session's reset instead of the next shot.
Usage: python3 build442.py XENIUS_X96_441_UNSIGNED.apk XENIUS_X96_442_UNSIGNED.apk"""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
PARENT_APK = '445e5fcd89b44ea0e71feb5b8d40562dbfc70e925a167de8a78bf961d6a91d93'
PARENT_C5 = '9eb4df356cbde359d6adef05673c62eb3cf5426a12ddcd9ffd52082faf0ae4e5'
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert sha(src.read_bytes()) == PARENT_APK and not out.exists()
with ZipFile(src) as z: c5 = z.read('classes5.dex')
assert sha(c5) == PARENT_C5
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp442.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    r = subprocess.run([sys.executable, '-c', 'from temp442 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
c7 = '/tmp/classes7_442.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast442.py'), c7], check=True)
new = {'classes5.dex': c5n, 'classes7.dex': open(c7, 'rb').read()}
sys.path.insert(0, str(ROOT.parent / 'X96_406_410')); import build404
cur = src
for i, (n, data) in enumerate(new.items()):
    dst = out if i == len(new) - 1 else Path(f'/tmp/_b442_{i}.apk')
    if dst.exists(): dst.unlink()
    build404.DEX = n; build404.repack(cur, dst, data); cur = dst
with ZipFile(out) as z, ZipFile(src) as s:
    assert z.testzip() is None
    for n in s.namelist(): assert z.read(n) == (new[n] if n in new else s.read(n)), n
for n, b in new.items(): print(n, 'SHA-256', sha(b))
print('APK SHA-256', sha(out.read_bytes()))
