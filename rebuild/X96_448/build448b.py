#!/usr/bin/env python3
"""X96_448b = 446c + LMC JPG Uncompressed always off (temp448b_pf.py, replaces 447/447b) + X96_339 off on
tele / 200 mm (temp448b_ap.py = 448's change). classes5 only.
Usage: python3 build448b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_448b_UNSIGNED.apk (parent checked by dex hash)."""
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
APPLY = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
with tempfile.TemporaryDirectory() as t:
    w = Path(t)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'temp446.py', 'temp448b_pf.py', 'temp448b_ap.py', 'dex.py'):
        shutil.copyfile(ROOT / n, w / n)
    cur = c5
    for stage, mod, changed in ((1, 'temp448b_pf', 'Lacquire;->pf()Z'), (2, 'temp448b_ap', APPLY)):
        (w / 'base.dex').write_bytes(cur)
        subprocess.run([sys.executable, '-c', f'from {mod} import assemble; d,c,m=assemble(); open("new.dex","wb").write(d)'],
                       cwd=w, check=True)
        nxt = (w / 'new.dex').read_bytes()
        a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
        ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
        kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
        assert set(ka) == set(kb)
        diff = sorted(k for k in ka if ka[k] != kb[k])
        assert diff == sorted([changed, 'Lacquire;->run()V']), diff
        xr = [l for l in difflib.unified_diff(ka['Lacquire;->run()V'].split('\n'), kb['Lacquire;->run()V'].split('\n'), lineterm='', n=0)
              if l[:1] in '+-' and l[:3] not in ('+++', '---')]
        assert len(xr) == 2 and all('X96_305 exact' in l for l in xr), xr
        print('stage', stage, 'changed', diff)
        cur = nxt
    c5n = cur
repack(src, out, {'classes5.dex': c5n})
print('classes5.dex SHA-256', sha(c5n)); print('APK SHA-256', sha(out.read_bytes()))
