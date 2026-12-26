#!/usr/bin/env python3
"""X96_487 = X96_486 + patch487.py (classes5, one call in classes.dex); nothing else in the APK changes

Usage: python3 build487.py XENIUS_X96_486_UNSIGNED.apk XENIUS_X96_487_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import filecmp, os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch487 import patch1, patch5
PARENT = {'classes.dex': '8e03f06c5ec0', 'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '1a171b089f7a', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96cfa187.so': '791d5c86a312'}


def differ(a, b):
    """smali files that are not the same in both folders"""
    x, y = ({str(p.relative_to(d)) for p in Path(d).rglob('*.smali')} for d in (a, b)); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c1, c5 = z.read('classes.dex'), z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT / 'Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); run1 = run[:-1] + ('Asm28',)
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); a, b = code(w / 'old.dex'), code(w / 'new.dex'); n5 = (w / 'new.dex').read_bytes()
        (w / 'old1.dex').write_bytes(c1); java(*run1, 'd', w / 'old1.dex', w / 'o'); java(*run1, 'd', w / 'old1.dex', w / 'p'); patch1(w / 'p'); java(*run1, 'a', w / 'p', w / 'new1.dex'); java(*run1, 'd', w / 'new1.dex', w / 'q')
        n1 = (w / 'new1.dex').read_bytes(); assert n1[:8] == c1[:8] == b'dex\n039\0' and n5[:8] == c5[:8], 'dex version'; assert differ(w / 'p', w / 'q') == [] and differ(w / 'o', w / 'q') == ['ila.smali']
        x, y = ((w / d / 'ila.smali').read_text().splitlines() for d in 'oq'); ch1 = [(i, j) for i, j in zip(x, y) if i != j]; assert len(x) == len(y) and len(ch1) == 1; print('classes.dex, one line:', *(l.strip() for l in ch1[0]), sep='\n   ')
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('classes5 changed:', sorted(ch)); print('new:', len(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == {'Lacquire;->run', 'Lacquire;->apply'} and all(k.startswith('LX96Wb487') for k in set(a) ^ set(b))
    rebuild_apk(str(src), str(out), {'classes.dex': n1, 'classes5.dex': n5}, {})
    print('classes.dex SHA-256', sha(n1)); print('classes5.dex SHA-256', sha(n5)); print('APK SHA-256', sha(out.read_bytes()))
