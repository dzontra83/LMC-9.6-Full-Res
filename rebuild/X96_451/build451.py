#!/usr/bin/env python3
"""X96_451 = X96_449c + temp451.py (classes5: CameraActivity.onStop logs why the window stopped) + mkzoom451.py
(classes8 = 449c's x96zoom + static stopinfo()).
Usage: python3 build451.py XENIUS_X96_449c_UNSIGNED.apk XENIUS_X96_451_UNSIGNED.apk"""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk
PARENT = {'classes4.dex': '55716dae39ce', 'classes5.dex': '8c7048aca31a', 'classes8.dex': 'ef4444aa35fb'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
    c5 = z.read('classes5.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp451.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp451 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    diff = sorted(k for k in ka if ka[k] != kb[k]); print('classes5 changed methods:', diff)
    assert set(ka) == set(kb) and diff == ['Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', 'Lacquire;->run()V'], diff
    subprocess.run([sys.executable, str(ROOT / 'mkzoom451.py'), str(w / 'c8.dex')], check=True)
    c8 = (w / 'c8.dex').read_bytes()
rebuild_apk(str(src), str(out), {'classes5.dex': c5n, 'classes8.dex': c8}, {})
print('classes5.dex SHA-256', sha(c5n)); print('classes8.dex SHA-256', sha(c8)); print('APK SHA-256', sha(out.read_bytes()))
