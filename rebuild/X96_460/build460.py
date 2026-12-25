#!/usr/bin/env python3
"""X96_460 = X96_459 + temp460.py (classes5: 375 off by default, DCG black = the XML manual black); classes4 / classes8 unchanged

Usage: python3 build460.py XENIUS_X96_459_UNSIGNED.apk XENIUS_X96_460_UNSIGNED.apk"""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk
PARENT = {'classes4.dex': '55716dae39ce', 'classes5.dex': '18c29f19', 'classes8.dex': '38269069d86b'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
    c5 = z.read('classes5.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp460.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp460 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    diff = sorted(k for k in ka if ka[k] != kb[k]); print('classes5 changed methods:', diff)
    assert set(ka) == set(kb) and [k.split('(')[0] for k in diff] == ['Lacquire;->apply', 'Lacquire;->run'], diff
rebuild_apk(str(src), str(out), {'classes5.dex': c5n}, {})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
