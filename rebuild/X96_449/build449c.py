#!/usr/bin/env python3
"""X96_449c = X96_449 + mkzoom449c.py (classes8: zoom chain with finger-span pinch-out, zoom re-set only at the
minimum) + patch449c_c4.py (classes4: LMC swipe menus ignore two-finger gestures). classes5 unchanged.
(449b was an intermediate with mkzoom449b.py; 449c replaces it.)
Usage: python3 build449c.py XENIUS_X96_449_UNSIGNED.apk XENIUS_X96_449c_UNSIGNED.apk"""
import hashlib, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from xasm import rebuild_apk
from patch449c_c4 import patch
PARENT = {'classes4.dex': '4c90a135ec83', 'classes5.dex': '8c7048aca31a', 'classes8.dex': '36ed2889a416'}
def sha(b): return hashlib.sha256(b).hexdigest()
src, out = Path(sys.argv[1]), Path(sys.argv[2]); assert not out.exists()
with ZipFile(src) as z:
    for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
    c4 = patch(z.read('classes4.dex'))
with tempfile.TemporaryDirectory() as t:
    subprocess.run([sys.executable, str(ROOT / 'mkzoom449c.py'), str(Path(t) / 'c8.dex')], check=True)
    c8 = (Path(t) / 'c8.dex').read_bytes()
rebuild_apk(str(src), str(out), {'classes4.dex': c4, 'classes8.dex': c8}, {})
print('classes4.dex SHA-256', sha(c4)); print('classes8.dex SHA-256', sha(c8)); print('APK SHA-256', sha(out.read_bytes()))
