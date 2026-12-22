#!/usr/bin/env python3
"""X96_449 = X96_448d + temp449.py (classes5: open hook) + new classes8.dex (mkzoom449.py: Lx96zoom;).
Usage: python3 build449.py XENIUS_X96_448d_UNSIGNED.apk XENIUS_X96_449_UNSIGNED.apk"""
import difflib, hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk
PARENT = {'classes5.dex': '9b459808a6f5ed049c9f65fcd8cdb0d05ce8a41b577f6b49d2126ee7c5edc2d2'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)) == h, n
    assert 'classes8.dex' not in z.namelist()
    c5 = z.read('classes5.dex')
APPLY = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
with tempfile.TemporaryDirectory() as t:
    w = Path(t)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp449.py', 'dex.py'):
        shutil.copyfile(ROOT / n, w / n)
    (w / 'base.dex').write_bytes(c5)
    subprocess.run([sys.executable, '-c', 'from temp449 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    assert set(ka) == set(kb)
    diff = sorted(k for k in ka if ka[k] != kb[k])
    assert diff == sorted([APPLY, 'Lacquire;->run()V']), diff
    subprocess.run([sys.executable, str(ROOT / 'mkzoom449.py'), str(w / 'c8.dex')], check=True)
    c8 = (w / 'c8.dex').read_bytes()
rebuild_apk(str(src), str(out), {'classes5.dex': c5n}, {'classes8.dex': c8})
print('classes5.dex SHA-256', sha(c5n)); print('classes8.dex SHA-256', sha(c8)); print('APK SHA-256', sha(out.read_bytes()))
