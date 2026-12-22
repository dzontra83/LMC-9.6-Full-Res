#!/usr/bin/env python3
"""X96_448d = X96_448b + temp448d.py (per-lens LMC state in GCam's static metadata). Fast lens switch stays on.
Usage: python3 build448d.py XENIUS_X96_448b_UNSIGNED.apk XENIUS_X96_448d_UNSIGNED.apk"""
import difflib, hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from dex import Dex
from repack import repack
PARENT = {'classes5.dex': '8114c83d7cfdb8d9105fc530fd71654b0a9e1cc9f77830ab684508712ec6f1e6'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)) == h, n
    c5 = z.read('classes5.dex')
APPLY = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
with tempfile.TemporaryDirectory() as t:
    w = Path(t)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp448d.py', 'dex.py'):
        shutil.copyfile(ROOT / n, w / n)
    (w / 'base.dex').write_bytes(c5)
    subprocess.run([sys.executable, '-c', 'from temp448d import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'],
                   cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    assert set(ka) == set(kb)
    diff = sorted(k for k in ka if ka[k] != kb[k])
    assert diff == sorted([APPLY, 'Lacquire;->run()V']), diff
    xr = [l for l in difflib.unified_diff(ka['Lacquire;->run()V'].split('\n'), kb['Lacquire;->run()V'].split('\n'), lineterm='', n=0)
          if l[:1] in '+-' and l[:3] not in ('+++', '---')]
    assert len(xr) == 2 and all('X96_305 exact' in l for l in xr), xr
    print('changed', diff)
repack(src, out, {'classes5.dex': c5n})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
