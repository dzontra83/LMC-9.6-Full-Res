#!/usr/bin/env python3
"""X96_489 = X96_488 + patch489.py (classes5; one call each in classes.dex and classes7.dex); nothing else in the APK changes

Usage: python3 build489.py XENIUS_X96_488_UNSIGNED.apk XENIUS_X96_489_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467."""
import filecmp, os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch489 import patch1, patch5, patch7
PARENT = {'classes.dex': 'b9a04d339935', 'classes2.dex': 'c60fbed5f643', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '69908ac87998', 'classes7.dex': '760799074b18', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96cfa187.so': '791d5c86a312'}
CH5 = {'Lacquire;->' + m for m in ('run', 'retry272', 'fire150', 'next150', 'balET254', 'balISO254', 'accept150', 'apply')} | {'LX96V;->pv', 'LX96V;->vf', 'LX96Dark483;->fits'}


def differ(a, b):
    """smali files that are not the same in both folders"""
    x, y = ({str(p.relative_to(d)) for p in Path(d).rglob('*.smali')} for d in (a, b)); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


def make(old, patch, w, asm):
    """-> new dex; the folders o (before) and q (new dex read back) stay for the checks"""
    w.mkdir(); (w / 'old.dex').write_bytes(old); java(*asm, 'd', w / 'old.dex', w / 'o'); java(*asm, 'd', w / 'old.dex', w / 'p'); patch(w / 'p')
    java(*asm, 'a', w / 'p', w / 'new.dex'); java(*asm, 'd', w / 'new.dex', w / 'q'); n = (w / 'new.dex').read_bytes(); assert n[:8] == old[:8], 'dex version'
    return n


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c1, c5, c7 = (z.read('classes%s.dex' % n) for n in ('', '5', '7'))
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT / 'Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        n1, n5, n7 = make(c1, patch1, w / '1', run[:-1] + ('Asm28',)), make(c5, patch5, w / '5', run), make(c7, patch7, w / '7', run)
        assert differ(w / '1/o', w / '1/q') == ['hoh.smali'] and differ(w / '1/p', w / '1/q') == [] and differ(w / '7/o', w / '7/q') == ['camera_fast_restart.smali']
        x, y = ((w / '1' / d / 'hoh.smali').read_text().splitlines() for d in 'oq'); c = [(i.strip(), j.strip()) for i, j in zip(x, y) if i != j]; assert len(x) == len(y) and len(c) == 1; print('classes.dex, one line:', *c[0], sep='\n   ')
        x, y = ([l.strip() for l in (w / '7' / d / 'camera_fast_restart.smali').read_text().splitlines() if l.strip()] for d in 'oq'); assert len(y) == len(x) + 1 and [l for l in y if '489' not in l] == x; print('classes7.dex, one line more:', *[l for l in y if '489' in l])
        a, b = code(w / '5/old.dex'), code(w / '5/new.dex')
    ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; print('classes5 changed:', sorted(ch)); print('new:', len(set(b) - set(a)), 'gone:', sorted(set(a) - set(b)))
    assert ch == CH5 and all(k.startswith('LX96Mem489') for k in set(a) ^ set(b))
    rebuild_apk(str(src), str(out), {'classes.dex': n1, 'classes5.dex': n5, 'classes7.dex': n7}, {})
    for n, v in (('classes.dex', n1), ('classes5.dex', n5), ('classes7.dex', n7), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
