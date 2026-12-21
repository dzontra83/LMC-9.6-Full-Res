#!/usr/bin/env python3
"""X96_447b = 446c + LMC JPG Uncompressed switch per profile, DCG on / main off by default (temp447b.py, replaces 447; classes5 only).
Usage: python3 build447b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_447b_UNSIGNED.apk (parent checked by dex / lib hashes)."""
import difflib, hashlib, subprocess, sys, shutil, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from dex import Dex
from repack import repack
PARENT = {'classes5.dex': '1c26b5a08eb675d0972e216cb8ddca9474b7346098954853782ba7c04081f8dc'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)) == h, n
    c5 = z.read('classes5.dex')
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp446.py', 'temp447b.py', 'dex.py'): shutil.copyfile(ROOT / n, w / n)
    subprocess.run([sys.executable, '-c', 'from temp447b import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'], cwd=w, check=True)
    c5n = (w / 'new.dex').read_bytes()
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    assert set(ka) == set(kb)
    diff = sorted(k for k in ka if ka[k] != kb[k])
    assert diff == ['Lacquire;->pf()Z', 'Lacquire;->run()V'], diff
    xr = [l for l in difflib.unified_diff(ka['Lacquire;->run()V'].split('\n'), kb['Lacquire;->run()V'].split('\n'), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
    assert len(xr) == 2 and all('X96_305 exact' in l for l in xr) and xr[1].endswith("; X96_447b JPG uncompressed per profile (DCG on, main off)'"), xr
    print('classes5 changed methods:', diff)
    (w / 'pf447b.txt').write_text(b.dis(b.find('Lacquire;', 'pf')[0]))
    shutil.copyfile(w / 'pf447b.txt', ROOT / 'pf447b.txt')
repack(src, out, {'classes5.dex': c5n})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
