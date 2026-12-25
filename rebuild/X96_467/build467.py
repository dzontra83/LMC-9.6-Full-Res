#!/usr/bin/env python3
"""X96_467 = X96_466 + patch467.py (classes5 as smali) + one number in classes2; classes4 / classes8 unchanged

Usage: python3 build467.py XENIUS_X96_466_UNSIGNED.apk XENIUS_X96_467_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)

classes2: GCam waits for each of its own two frames of a shot, Lldx;->b(Lpge;)V: CountDownLatch.await(500 ms) -> 2000 ms.
          They are only triggers in 50 MP and now come after our whole burst; in the dark that is more than half a second."""
import hashlib, os, struct, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parent.parent / 'tools' / 'dex'))
from dex import Dex
from xasm import rebuild_apk, fix_hdr
from patch467 import patch
PARENT = {'classes2.dex': 'b19594868386', 'classes4.dex': '480c9ec9e1d2', 'classes5.dex': '484cd1d93d1f', 'classes8.dex': '38269069d86b'}
CHANGED = {'X96C': {'onCaptureBufferLost', 'onCaptureFailed'}, 'X96V': {'rz', 'trace152'},
           'acquire': {'accept150', 'apply', 'dump258', 'exit259', 'fire150', 'gate', 'gate0', 'lg', 'log225', 'lvl225', 'marker153', 'mem259', 'mode217', 'rst', 'run'}}
def sha(b): return hashlib.sha256(b).hexdigest()
def code(p):
    d = Dex(str(p)); return {d.mname(m): d.dis(m).split('\n', 1)[1] for m in d.code}
def java(*a):
    env = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')}
    subprocess.run([str(x) for x in a], check=True, env=env)


def make5(old, jar, w):
    (w / 'old5.dex').write_bytes(old); cls = w / 'cls'; java('javac', '-cp', jar, '-d', cls, ROOT / 'Asm.java')
    run = ('java', '-Xmx2g', '-cp', '%s%s%s' % (jar, os.pathsep, cls), 'Asm')
    java(*run, 'd', w / 'old5.dex', w / 's'); patch(w / 's'); java(*run, 'a', w / 's', w / 'new5.dex')
    a, b = code(w / 'old5.dex'), code(w / 'new5.dex')
    ch = {}
    for k in a:
        if k in b and a[k] != b[k]: ch.setdefault(k.split(';')[0][1:], set()).add(k.split('->')[1].split('(')[0])
    print('classes5 changed:', {k: sorted(v) for k, v in ch.items()})
    new, gone = sorted(set(b) - set(a)), sorted(set(a) - set(b)); print('new:', new); print('gone:', gone)
    assert ch == CHANGED, ch
    assert all(k.startswith('LX96E;->') for k in gone) and len(gone) == 3, gone
    assert all(k.startswith(('LX96Key;->', 'LX96Dump;->', 'Lacquire;->in467(', 'Lacquire;->whole467(', 'Lacquire;->loss467(')) for k in new) and len(new) == 9, new
    return (w / 'new5.dex').read_bytes()


def make2(old, w):
    (w / 'old2.dex').write_bytes(old); d = Dex(str(w / 'old2.dex'))
    m, = [m for m in d.code if d.mname(m) == 'Lldx;->b(Lpge;)V']
    a = d.code[m] + 16 + 21 * 2; new = bytearray(old)          # code unit 21: const-wide/16 v2, 500
    assert old[a:a + 4] == struct.pack('<HH', 0x0216, 500), old[a:a + 4].hex()
    new[a:a + 4] = struct.pack('<HH', 0x0216, 2000); fix_hdr(new); (w / 'new2.dex').write_bytes(new)
    x, y = code(w / 'old2.dex'), code(w / 'new2.dex'); ch = [k for k in x if x[k] != y[k]]
    print('classes2 changed:', ch); assert set(x) == set(y) and ch == ['Lldx;->b(Lpge;)V'], ch
    print('\n'.join('  ' + l for l in y[ch[0]].split('\n') if 'const-wide' in l or 'await' in l))
    return bytes(new)


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), n
        c2, c5 = z.read('classes2.dex'), z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t: c5n, c2n = make5(c5, jar, Path(t)), make2(c2, Path(t))
    rebuild_apk(str(src), str(out), {'classes2.dex': c2n, 'classes5.dex': c5n}, {})
    for n, b in (('classes2.dex', c2n), ('classes5.dex', c5n)): print(n, 'SHA-256', sha(b))
    print('APK SHA-256', sha(out.read_bytes()))
