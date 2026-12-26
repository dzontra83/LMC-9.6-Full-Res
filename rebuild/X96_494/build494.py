#!/usr/bin/env python3
"""X96_494 = X96_493 + patch494.py (classes: ikh; classes2: pnt, tbt; classes4: LensValue, update_data, c2a; classes5: acquire, X96Side494 is new)

Usage: python3 build494.py XENIUS_X96_493_UNSIGNED.apk XENIUS_X96_494_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489 (classes, classes2 and classes4 are dex 039)."""
import filecmp, os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch494 import patch1, patch2, patch4, patch5
PARENT = {'classes.dex': 'c6c2717af73d', 'classes2.dex': '966354763d0b', 'classes4.dex': '92a63805f8e4', 'classes5.dex': 'd25b7a021a0a', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b',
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
        old = {n: z.read('classes%s.dex' % n) for n in ('', '2', '4', '5')}
    U = 'Lmod/update_data;->'; V = 'Lmod/lens/LensValue;->'; new = {}
    CH = {'': (['ikh.smali'], {'Likh;->a'}), '2': (['pnt.smali', 'tbt.smali'], {'Lpnt;->l', 'Ltbt;-><init>', 'Ltbt;->x'}), '4': (['MC/c2a.smali', 'mod/lens/LensValue.smali', 'mod/update_data.smali'], {'LMC/c2a;->getC2apiPref', U + 'UpdateData', U + 'UpdateGawbData'} | {V + m for m in ('CurrentLens', 'CurrentLensID', 'GetCurrentLens', 'SetLensValueLog', 'getLensSpecificKey')}), '5': (['acquire.smali'], {'Lacquire;->run', 'Lacquire;->apply'})}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489' / 'Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'))
        for n, p in (('', patch1), ('2', patch2), ('4', patch4), ('5', patch5)):
            d = w / ('d' + n); new[n] = make(old[n], p, d, run + ('Asm' if n == '5' else 'Asm28',)); k = sorted(f.name for f in (ROOT / 'smali').glob('*')) if n == '5' else []
            assert sorted(differ(d / 'o', d / 'q')) == sorted(CH[n][0] + k), differ(d / 'o', d / 'q'); a, b = code(d / 'old.dex'), code(d / 'new.dex'); ch = {i.split('(')[0] for i in a if i in b and a[i] != b[i]}
            assert ch == CH[n][1] and not set(a) - set(b) and all(i.startswith(('LX96Side494', 'Ltbt;->x494(')) for i in set(b) - set(a)), (ch ^ CH[n][1], set(a) ^ set(b)); print('classes%s changed:' % n, ', '.join(sorted(ch)), '| new:', len(set(b) - set(a)), 'methods')
    rebuild_apk(str(src), str(out), {'classes%s.dex' % n: v for n, v in new.items()}, {})
    for n, v in [('classes%s.dex' % n, v) for n, v in new.items()] + [('APK', out.read_bytes())]: print(n, 'SHA-256', sha(v))
