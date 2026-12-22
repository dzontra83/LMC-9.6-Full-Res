#!/usr/bin/env python3
"""X96_455 = X96_452 + temp455.py (classes5: 12 MP DCG black from dark frames, tele - 6 and main - 0.5 / 1.0; replaces 453 / 454); classes4 / classes8 unchanged

Usage: python3 build455.py XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_455_UNSIGNED.apk"""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk
PARENT = {'classes4.dex': '55716dae39ce', 'classes5.dex': '133ab5d243f9', 'classes8.dex': '38269069d86b'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
    c5 = z.read('classes5.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp455.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp455 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    diff = sorted(k for k in ka if ka[k] != kb[k]); print('classes5 changed methods:', diff)
    assert set(ka) == set(kb) and diff == ['Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', 'Lacquire;->run()V'], diff
rebuild_apk(str(src), str(out), {'classes5.dex': c5n}, {})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
