#!/usr/bin/env python3
"""X96_446 = 445d + front camera always on the main profile at 12 MP (temp446.py; classes5 only).
Usage: python3 build446.py XENIUS_X96_445d_UNSIGNED.apk XENIUS_X96_446_UNSIGNED.apk (parent checked by dex / lib hashes)."""
import hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from dex import Dex
from repack import repack
PARENT = {'classes5.dex': '1285309fd08fe75ade20bd9e470fccb6f4a226ceb3d466061a3d9f4a42eb1051',
          'lib/arm64-v8a/libx96hl382.so': '12b7b1aa71c1654dab11037bdd7d53c316e810e164cd22aaff1cf448413c8791'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)) == h, n
    c5 = z.read('classes5.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp446.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp446 import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    diff = sorted(k for k in ka if ka[k] != kb[k])
    assert set(diff) == {'Lacquire;->pf()Z', 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;',
                         'Lacquire;->run()V', 'Lacquire;->rst()V'}, diff
    print('classes5 changed methods:', diff)
repack(src, out, {'classes5.dex': c5n})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
