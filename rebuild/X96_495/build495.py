#!/usr/bin/env python3
"""X96_495 = X96_494 + patch495.py (classes4: MyLutProcessor; classes5: X96Saved495 is new); nothing else in the APK changes

Usage: python3 build495.py XENIUS_X96_494_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489 (classes4 is dex 039)."""
import filecmp, os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch495 import patch4, patch5
PARENT = {'classes.dex': '27835b833ff8', 'classes2.dex': '8c9bcbab9e65', 'classes4.dex': '29a3be5d14cf', 'classes5.dex': '3fc87c987cbc', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': '1b312cbcccd1', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96cfa187.so': 'f723ffc9a3b1'}


def files(d): return {str(p.relative_to(d)) for p in Path(d).rglob('*.smali')}
def differ(a, b): x, y = files(a), files(b); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


def make(old, patch, w, asm):
    """-> new dex; the folders o (before) and q (new dex read back) stay for the checks"""
    w.mkdir(); (w / 'old.dex').write_bytes(old); java(*asm, 'd', w / 'old.dex', w / 'o'); java(*asm, 'd', w / 'old.dex', w / 'p'); patch(w / 'p')
    java(*asm, 'a', w / 'p', w / 'new.dex'); java(*asm, 'd', w / 'new.dex', w / 'q'); n = (w / 'new.dex').read_bytes(); assert n[:8] == old[:8], 'dex version'
    return n


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c4, c5 = z.read('classes4.dex'), z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489' / 'Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        n4, n5 = make(c4, patch4, w / '4', run[:-1] + ('Asm28',)), make(c5, patch5, w / '5', run)
        assert differ(w / '4/o', w / '4/q') == ['com/gcam/lut/processor/MyLutProcessor.smali']; print('classes4 changed: MyLutProcessor')
        k = sorted(p.name for p in (ROOT / 'smali').glob('*')); assert sorted(differ(w / '5/o', w / '5/q')) == sorted(k + ['acquire.smali']); print('classes5 changed: acquire, new:', ', '.join(k))
        L = 'Lcom/gcam/lut/processor/MyLutProcessor;->'
        for d, m in (('4', {L + 'awaitFileReady', L + 'run'}), ('5', {'Lacquire;->run'})):
            a, b = code(w / d / 'old.dex'), code(w / d / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; assert ch == m and not set(a) - set(b) and all(k.startswith('LX96Saved495') for k in set(b) - set(a)), (ch, set(a) ^ set(b))
    rebuild_apk(str(src), str(out), {'classes4.dex': n4, 'classes5.dex': n5}, {})
    for n, v in (('classes4.dex', n4), ('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
