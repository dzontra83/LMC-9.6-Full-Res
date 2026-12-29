#!/usr/bin/env python3
"""X9U_016 = X96_499 on the OPPO Find X9 Ultra: patch016.py (classes5, classes2 pmz.d as smali; X96Phone and X96Raw10 new, X96Key replaced, java/src), libx96raw10.so (new, native/raw10.c) + the zoom chain of X9U_007 with the OPPO's lenses (classes8). All else is X96_499

Usage: python3 build016.py XENIUS_X96_499_UNSIGNED.apk XENIUS_X9U_016_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, mkzoom_x9u007.py of ../X9U_015."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
import patch016 as p
LIB = 'lib/arm64-v8a/libx96raw10.so'
PARENT = {'classes.dex': '27835b833ff8', 'classes2.dex': '0ab032881aa8', 'classes4.dex': '435781fce25a', 'classes5.dex': 'a2239b52a6f8', 'classes6.dex': '079070138b1a', 'classes7.dex': '2b6598dbc1ce', 'classes8.dex': '38269069d86b'}
NOTE = ('X9U_016 OPPO Find X9 Ultra, everything else as X96_499: 50 MP only (no DCG, profile 2 is a second set of 50 MP settings), roles 2>3 3>4 4>5 5>9, SR = OPPO remosaic (3x: GR1), off: x9u_vfois007_off.txt, x9u_oplusis012_off.txt, '
        'x9u_ses32777_015_off.txt, x9u_3xnoise013_off.txt, x9u_lensskip005_off.txt; stripe fix on: x9u_stripe283_on.txt; ')


def changed(a, b):
    ch = {}
    for k in a:
        if k in b and a[k] != b[k]: ch.setdefault(k.split(';')[0][1:], set()).add(k.split('->')[1].split('(')[0])
    return ch, {k.split(';')[0][1:] for k in set(b) - set(a)}, set(a) - set(b)


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c2, c5 = z.read('classes2.dex'), z.read('classes5.dex'); assert LIB not in z.namelist()
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); run = lambda c, *a: java('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), c, *a); new = {}
        (w / 'o5.dex').write_bytes(c5); run('Asm', 'd', w / 'o5.dex', w / 's5'); p.common5(w / 's5', NOTE); p.oppo5(w / 's5'); p.add(w / 's5', 'X96Phone', 'X96Raw10'); p.add(w / 's5', 'X96Key', new=False); run('Asm', 'a', w / 's5', w / 'n5.dex')
        ch, added, gone = changed(code(w / 'o5.dex'), code(w / 'n5.dex')); print('classes5 changed:', {k: sorted(v) for k, v in ch.items()}); assert added == {'X96Phone', 'X96Raw10'} and not gone and set(ch) == {'acquire', 'X96V', 'X96Dark483', 'X96Merge478', 'X96Plan475', 'X96Key'}, (added, gone)
        assert ch['X96V'] == {'pv', 'ztemp404'} and ch['X96Dark483'] == {'look', 'shot'} and ch['X96Merge478'] == {'way'} and ch['X96Plan475'] == {'both'}
        (w / 'o2.dex').write_bytes(c2); run('Asm28', 'd', w / 'o2.dex', w / 's2'); p.oppo2(w / 's2'); run('Asm28', 'a', w / 's2', w / 'n2.dex')
        ch, added, gone = changed(code(w / 'o2.dex'), code(w / 'n2.dex')); print('classes2 changed:', {k: sorted(v) for k, v in ch.items()}); assert ch == {'pmz': {'d'}} and not added and not gone, (ch, added, gone)
        subprocess.run([sys.executable, str(ROOT.parent / 'X9U_015/mkzoom_x9u007.py'), str(w / 'n8.dex')], check=True)
        subprocess.run(['sh', str(ROOT / 'native/build.sh'), str(w / 'raw10.so')], check=True); so = (w / 'raw10.so').read_bytes()
        new = {n: (w / f).read_bytes() for n, f in (('classes2.dex', 'n2.dex'), ('classes5.dex', 'n5.dex'), ('classes8.dex', 'n8.dex'))}
    assert sha(new['classes8.dex']).startswith('66626d7d48b2')          # as in X9U_007 to 015
    assert new['classes2.dex'][:8] == c2[:8] and new['classes5.dex'][:8] == c5[:8]
    rebuild_apk(str(src), str(out), new, {LIB: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        a, b = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(b) - set(a) == {LIB} and not set(a) - set(b) and {k for k in a if a[k] != b[k]} == set(new) and y.testzip() is None
    for n, v in list(new.items()) + [('libx96raw10.so', so)]: print(n, 'SHA-256', sha(v))
    print('APK SHA-256', sha(out.read_bytes()))
