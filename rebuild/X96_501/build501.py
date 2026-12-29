#!/usr/bin/env python3
"""X96_501 = X96_500 + patch501.py (classes5: acquire.rg, start line, X96Glow497, X96Saved495; X96Sky501 and X96Report501 are new; libx96sky501.so is new); nothing else in the APK changes

Usage: python3 build501.py XENIUS_X96_500_UNSIGNED.apk XENIUS_X96_501_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import filecmp, os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch501 import SKY, patch5
PARENT = {'classes.dex': '27835b833ff8', 'classes2.dex': '0ab032881aa8', 'classes4.dex': '435781fce25a', 'classes5.dex': '1bc56343a184',
          'lib/arm64-v8a/libx96fin497.so': '064c18583af5', 'lib/arm64-v8a/libx96soft496.so': 'd546fe282162', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libtbin.so': 'd553adb6b032'}


def files(d): return {str(p.relative_to(d)) for p in Path(d).rglob('*.smali')}
def differ(a, b): x, y = files(a), files(b); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert SKY not in z.namelist(); c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'sky.so'], check=True); sky = (w / 'sky.so').read_bytes()
        (w / 'old.dex').write_bytes(c5); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        for d in 'op': java(*run, 'd', w / 'old.dex', w / d)
        patch5(w / 'p'); java(*run, 'a', w / 'p', w / 'new.dex'); java(*run, 'd', w / 'new.dex', w / 'q'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8], 'dex version'
        assert differ(w / 'o', w / 'q') == ['X96Report501.smali', 'X96Sky501.smali', 'X96Glow497.smali', 'X96Saved495.smali', 'acquire.smali'], differ(w / 'o', w / 'q')
        a, b = code(w / 'old.dex'), code(w / 'new.dex')
    ch, new, gone = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}, set(b) - set(a), set(a) - set(b); print('classes5 changed:', ', '.join(sorted(ch)), '| new:', ', '.join(sorted(k.split('(')[0] for k in new)))
    assert ch <= {'Lacquire;->rg', 'Lacquire;->run', 'LX96Glow497;->go', 'LX96Saved495;->apply'} and not gone and all(k.startswith(('LX96Sky501;', 'LX96Report501;', 'LX96Glow497;->lit')) for k in new), (ch, new, gone)
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {SKY: sky})
    for n, v in (('classes5.dex', n5), ('libx96sky501.so', sky), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
