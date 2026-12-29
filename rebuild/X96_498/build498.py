#!/usr/bin/env python3
"""X96_498 = X96_497 + patch498.py (classes2: nip, nrj, pne, pdn; classes5: acquire, X96View498 and X96Str498 are new; libx96str498.so is new); nothing else in the APK changes

Usage: python3 build498.py XENIUS_X96_497_UNSIGNED.apk XENIUS_X96_498_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489 (classes2 is dex 039)."""
import filecmp, os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch498 import NEW, STR, patch2, patch5
PARENT = {'classes.dex': '27835b833ff8', 'classes2.dex': '8c9bcbab9e65', 'classes4.dex': '435781fce25a', 'classes5.dex': 'b4136feb47cc', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b',
          'lib/arm64-v8a/libtbin.so': 'd553adb6b032', 'lib/arm64-v8a/libx96soft496.so': 'd546fe282162', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1', 'lib/arm64-v8a/libx96cfa187.so': 'f723ffc9a3b1',
          'lib/arm64-v8a/libx96hl382.so': '12b7b1aa71c1', 'lib/arm64-v8a/libx96fin497.so': '064c18583af5'}


def files(d): return {str(p.relative_to(d)) for p in Path(d).rglob('*.smali')}
def differ(a, b): x, y = files(a), files(b); return sorted(x ^ y) + sorted(f for f in x & y if not filecmp.cmp(Path(a) / f, Path(b) / f, False))


def make(old, patch, w, asm):
    """-> new dex; the folders o (before) and q (new dex read back) stay for the checks"""
    w.mkdir(); (w / 'old.dex').write_bytes(old)
    for d in 'op': java(*asm, 'd', w / 'old.dex', w / d)
    patch(w / 'p'); java(*asm, 'a', w / 'p', w / 'new.dex'); java(*asm, 'd', w / 'new.dex', w / 'q'); n = (w / 'new.dex').read_bytes(); assert n[:8] == old[:8], 'dex version'; return n


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert STR not in z.namelist(); c2, c5 = z.read('classes2.dex'), z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); subprocess.run(['sh', ROOT / 'native/build.sh', w / 'str.so'], check=True); so = (w / 'str.so').read_bytes()
        java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489' / 'Asm28.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        n2, n5 = make(c2, patch2, w / '2', run[:-1] + ('Asm28',)), make(c5, patch5, w / '5', run)
        assert differ(w / '2/o', w / '2/q') == ['nip.smali', 'nrj.smali', 'pdn.smali', 'pne.smali'], differ(w / '2/o', w / '2/q'); assert differ(w / '5/o', w / '5/q') == NEW + ['acquire.smali'], differ(w / '5/o', w / '5/q')
        for d, m in (('2', {'Lnip;->b', 'Lnrj;->u', 'Lpne;->onConfigured', 'Lpne;->onConfigureFailed', 'Lpne;->onClosed', 'Lpdn;->onError'}), ('5', {'Lacquire;->run', 'Lacquire;->stripe283'})):
            a, b = code(w / d / 'old.dex'), code(w / d / 'new.dex'); ch = {k.split('(')[0] for k in a if k in b and a[k] != b[k]}; new = set(b) - set(a)
            assert ch == m and not set(a) - set(b) and all(k.startswith(('LX96View498', 'LX96Str498;')) for k in new), (ch, new); print('classes%s changed:' % d, ', '.join(sorted(ch)), '| new:', len(new), 'methods')
    rebuild_apk(str(src), str(out), {'classes2.dex': n2, 'classes5.dex': n5}, {STR: so})
    for n, v in (('classes2.dex', n2), ('classes5.dex', n5), ('libx96str498.so', so), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
