#!/usr/bin/env python3
"""X96_464 = X96_463 + patch464_c4.py (classes4: the running app keeps the old profile) + temp464.py (classes5: crash buffer after a segfault)

Usage: python3 build464.py XENIUS_X96_463_UNSIGNED.apk XENIUS_X96_464_UNSIGNED.apk"""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk
PARENT = {'classes4.dex': '55716dae39ce', 'classes5.dex': 'a19b958a58e8', 'classes8.dex': '38269069d86b'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
    c5 = z.read('classes5.dex'); c4 = z.read('classes4.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp464.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp464 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    diff = sorted(k for k in ka if ka[k] != kb[k]); print('classes5 changed methods:', diff)
    assert set(ka) == set(kb) and [k.split('(')[0] for k in diff] == ['Lacquire;->dump258', 'Lacquire;->exit259', 'Lacquire;->run'], diff
from patch464_c4 import patch
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'a.dex').write_bytes(c4); c4n, want = patch(str(w / 'a.dex')); (w / 'b.dex').write_bytes(c4n)
    a, b = Dex(str(w / 'a.dex')), Dex(str(w / 'b.dex'))
    assert a.strings == b.strings and a.types == b.types and a.methods == b.methods and a.fields == b.fields and set(a.code) == set(b.code)
    diff = {a.mname(m) for m in a.code if a.dis(m) != b.dis(m)}; print('classes4 changed methods:', sorted(diff)); assert diff == want
rebuild_apk(str(src), str(out), {'classes4.dex': c4n, 'classes5.dex': c5n}, {})
print('classes4.dex SHA-256', sha(c4n))
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
