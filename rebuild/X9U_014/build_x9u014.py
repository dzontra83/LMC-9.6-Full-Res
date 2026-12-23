#!/usr/bin/env python3
"""X9U_014 = X96_451 + OPPO (X9U_013 crash-fixed: OPPO keys merged into GCam session parameters + 3x noise model) Find X9 Ultra changes (temp_x9u014.py, classes5) + OPPO zoom chain (mkzoom_x9u007.py,
classes8) + one acquire call in GCam's session creation (mkc2_x9u012.py, classes2 Lpmz;->d). classes4 (449c swipe-menu fix), classes6 (progress ring), classes7 (soft lens switch) are X96_451's.

Usage: python3 build_x9u014.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_014_UNSIGNED.apk
Runs the dex checkers (tyck, outsck, dexlayck, refck) and compares every unchanged method with the parent."""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT.parent.parent / 'tools' / 'dex'
PATCH = ROOT                                         # dexinfo.py, reloc306.py, af383.py, dex.py (copies, same as 448-451)
sys.path.insert(0, str(TOOLS))
from xasm import rebuild_apk                           # noqa: E402
from dex import Dex                                    # noqa: E402

PARENT_APK = 'cf2bea8916f76e2edba37ff72f50ce93ff8c018fc750ad88f4c1528faac3f01e'
PARENT_C5 = '34b45933612a2f0cff824b49edd5f13fdd53758101c4b3df3b14ea5fc754f77b'


def sha(b): return hashlib.sha256(b).hexdigest()


src, out = Path(sys.argv[1]), Path(sys.argv[2])
assert not out.exists(), out
assert sha(src.read_bytes()) == PARENT_APK, 'parent is not exact X96_451'
with ZipFile(src) as z:
    c5 = z.read('classes5.dex'); c4 = z.read('classes4.dex'); c2 = z.read('classes2.dex')
assert sha(c5) == PARENT_C5
with tempfile.TemporaryDirectory() as t:
    w = Path(t); (w / 'base.dex').write_bytes(c5)
    for n in ('dexinfo.py', 'reloc306.py', 'af383.py', 'dex.py'):
        shutil.copyfile(PATCH / n, w / n)
    shutil.copyfile(ROOT / 'temp_x9u014.py', w / 'temp_x9u014.py')
    r = subprocess.run([sys.executable, '-c', 'import json,temp_x9u014 as m; b,c,(o,n)=m.assemble(); '
                        'open("new.dex","wb").write(b); import dexinfo as d; '
                        'print(json.dumps(sorted(d.methods[i][0]+"->"+d.methods[i][1] for i in c)))'],
                       cwd=w, check=True, capture_output=True, text=True)
    changed = set(__import__('json').loads(r.stdout.strip().splitlines()[-1]))
    print('classes5 changed methods:', sorted(changed))
    c5n = (w / 'new.dex').read_bytes()
    subprocess.run([sys.executable, str(ROOT / 'mkzoom_x9u007.py'), str(w / 'c8.dex')], check=True)
    c8 = (w / 'c8.dex').read_bytes()
    (w / 'c2base.dex').write_bytes(c2)
    subprocess.run([sys.executable, str(ROOT / 'mkc2_x9u012.py'), str(w / 'c2base.dex'), str(w / 'c2.dex')], check=True)
    c2n = (w / 'c2.dex').read_bytes()
    a2, b2 = Dex(str(w / 'c2base.dex')), Dex(str(w / 'c2.dex'))
    d2 = {a2.mname(m) for m in a2.code if a2.dis(m).split('\n', 1)[1] != b2.dis(m).split('\n', 1)[1]}
    assert d2 == {'Lpmz;->d(Lprr;)V'} and len(a2.code) == len(b2.code), d2
    print('classes2 changed methods:', sorted(d2))
    (w / 'c4.dex').write_bytes(c4)
    # unchanged methods identical (code text, string-independent)
    a, b = Dex(str(w / 'base.dex')), Dex(str(w / 'new.dex'))
    ka = {a.mname(m): a.dis(m).split('\n', 1)[1] for m in a.code}
    kb = {b.mname(m): b.dis(m).split('\n', 1)[1] for m in b.code}
    assert set(ka) == set(kb)
    diff = {k.split('(')[0] for k in ka if ka[k] != kb[k]}
    assert diff == changed, (sorted(diff - changed), sorted(changed - diff))
    def run(tool, *args):
        r = subprocess.run([sys.executable, str(TOOLS / tool), *args], cwd=w, capture_output=True, text=True)
        lines = r.stdout.strip().splitlines()
        return set(lines[:-1]), (lines or [''])[-1]
    for tool, args in (('tyck.py', ['new.dex']), ('outsck.py', ['new.dex']), ('dexlayck.py', ['new.dex']),
                       ('refck.py', ['new.dex', 'c4.dex']), ('tyck.py', ['c8.dex']), ('dexlayck.py', ['c8.dex']),
                       ('outsck.py', ['c2.dex']), ('dexlayck.py', ['c2.dex'])):
        probs, tail = run(tool, *args)
        base = run(tool, 'base.dex', *args[1:])[0] if args[0] == 'new.dex' else set()
        print(tool, args[0], '->', tail, '(%d already in X96_451)' % len(probs & base) if probs else '')
        assert probs <= base, sorted(probs - base)     # nothing new; X96_451's 3 crg212 null-array notes are tyck's
rebuild_apk(str(src), str(out), {'classes2.dex': c2n, 'classes5.dex': c5n, 'classes8.dex': c8}, {})
print('classes5.dex SHA-256', sha(c5n))
print('classes8.dex SHA-256', sha(c8))
print('classes2.dex SHA-256', sha(c2n))
print('APK SHA-256', sha(out.read_bytes()))
