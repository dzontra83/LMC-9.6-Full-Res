#!/usr/bin/env python3
"""X200U_V3_0 = X96_499 on the vivo X200 Ultra: patch200.py (classes5, 2, 6 and 7 as smali) with X96Phone, X96Twin (new) and X96Hold (changed) from java/src, libx96twin.so (new, native/twin.c). All else is X96_499

Usage: python3 build200.py XENIUS_X96_499_UNSIGNED.apk XENIUS_X200U_V3_0_UNSIGNED.apk apktool.jar      (needs a JDK, clang and ld.lld (LLVM 18); apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, Asm28.java of ../X96_489, patch016.py of ../X9U_016."""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from build016 import PARENT, changed
import patch200 as p
LIB = 'lib/arm64-v8a/libx96twin.so'
NOTE = ('X200U_V3_0 vivo X200 Ultra, everything else as X96_499: 50 MP only (no DCG, profile 2 is a second set of 50 MP settings), every 50 MP photo in a camera session of its own (300 ms more after every session: x2_wait300_on.txt), '
        'main 8192x6144, 14 mm frames in order from the camera (as quad: x2_uwquad_on.txt); ')


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        assert LIB not in z.namelist(); old = {n: z.read('classes%s.dex' % n) for n in '2567'}
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java', ROOT.parent / 'X96_489/Asm28.java'); run = lambda c, *a: java('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), c, *a); new = {}
        subprocess.run(['sh', ROOT / 'native/build.sh', w / 'twin.so'], check=True); so = (w / 'twin.so').read_bytes(); mine = []
        def five(d): p.common5(d, NOTE); p.x200(d); mine.extend(p.add(d))
        want = {'2': {'pmz': {'d'}, 'pne': {'onClosed'}}, '6': {'set_progress$Gate': {'busy'}}, '7': {'camera_fast_restart': {'onRestart'}}}
        for n, f in (('5', five), ('2', p.x200_2), ('6', p.x200_6), ('7', p.x200_7)):
            asm = 'Asm28' if n in '26' else 'Asm'; a, b, s = w / ('o%s.dex' % n), w / ('n%s.dex' % n), w / ('s' + n); a.write_bytes(old[n]); run(asm, 'd', a, s); f(s); run(asm, 'a', s, b); v = new['classes%s.dex' % n] = b.read_bytes(); assert v[:8] == old[n][:8], 'dex version'
            ch, added, gone = changed(code(a), code(b)); print('classes%s changed:' % n, {k: sorted(v) for k, v in ch.items()})
            if n == '5':
                assert added == set(mine) - {'X96Twin-IA'} | {'X96Hold'} and not gone, (added, gone)          # (X96Hold: back, away)
                assert set(ch) == {'acquire', 'X96V', 'X96Dark483', 'X96Merge478', 'X96Meta153', 'X96F', 'X96R', 'X96U'} | {k for k in ch if k.startswith('X96Hold')}, set(ch)
                assert ch['X96V'] == {'pv', 'ztemp404'} and ch['X96Dark483'] == {'look', 'shot'} and ch['X96Merge478'] == {'way'} and ch['X96Meta153'] == {'a'} and ch['X96F'] == ch['X96R'] == ch['X96U'] == {'<init>'}
            else: assert ch == want[n] and not added and not gone, (n, ch, added, gone)
    rebuild_apk(str(src), str(out), new, {LIB: so})
    with ZipFile(src) as x, ZipFile(out) as y:
        a, b = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(b) - set(a) == {LIB} and not set(a) - set(b) and {k for k in a if a[k] != b[k]} == set(new) and y.testzip() is None
    for n, v in sorted(new.items()) + [('libx96twin.so', so)]: print(n, 'SHA-256', sha(v))
    print('APK SHA-256', sha(out.read_bytes()))
