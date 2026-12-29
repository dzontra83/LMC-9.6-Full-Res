#!/usr/bin/env python3
"""X96_515 = X96_514 with a better sense for outdoors at dusk. classes5 only: X96Corner502, X96Sky505, X96Tap500, one call in acquire.apply and the start line.

Usage: python3 build515.py XENIUS_X96_514_UNSIGNED.apk XENIUS_X96_515_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import filecmp, os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.dont_write_bytecode = True; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(P467))
from build467 import code, java, sha, rebuild_apk
from patch515 import MINE, patch5
PARENT = {'classes.dex': 'f0a99f47b48a', 'classes2.dex': 'e2925b65b84e', 'classes4.dex': 'd8f8db06e849', 'classes5.dex': '86aaacb5c2e6', 'lib/arm64-v8a/libx96cfa187.so': 'd3eafc5889a4', 'lib/arm64-v8a/libgcastartup.so': '2103c54ebba1'}
NEW = {'LX96Corner502;->' + x for x in ('byDay', 'deep', 'ev', 'far', 'part', 'seen')} | {'LX96Sky505;->focus', 'LX96Tap500;->state'}; MUST = {'Lacquire;->run', 'Lacquire;->apply', 'LX96Corner502;->plan', 'LX96Corner502;->dusk', 'LX96Sky505;->seen', 'LX96Tap500;->frames', 'LX96Tap500;->set', 'LX96Tap500;->shot'}


def files(d): return {p.name for p in Path(d).glob('*.smali')}


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm'); (w / 'old.dex').write_bytes(c5)
        for d in 'op': java(*run, 'd', w / 'old.dex', w / d)
        patch5(w / 'p'); java(*run, 'a', w / 'p', w / 'new.dex'); java(*run, 'd', w / 'new.dex', w / 'q'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        o, q = files(w / 'o'), files(w / 'q'); assert q == o and sorted(f for f in o if not filecmp.cmp(w / 'o' / f, w / 'q' / f, False)) == [c + '.smali' for c in MINE] + ['acquire.smali']
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); name = lambda k: k.split('(')[0]; ch = {name(k) for k in set(a) | set(b) if a.get(k) != b.get(k)}; print('classes5 changed:', sorted(ch - NEW), 'new:', sorted(ch & NEW))
        assert MUST | NEW <= ch and all(k.split(';')[0][1:] in MINE for k in ch - {'Lacquire;->run', 'Lacquire;->apply'}), ch
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in (x, y)); assert [i[0] for i in p] == [i[0] for i in q] and [j[0] for i, j in zip(p, q) if i != j] == ['classes5.dex'] and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))
