#!/usr/bin/env python3
"""Compare LMC patcher targets in two GCam libraries (e.g. the APK's libgcastartup.so vs a custom J0qZ lib).

The LMC patcher writes to fixed addresses: static int fields `adr_*` of `Lcom/RamPatcher$1;` in classes4.dex (values in
the class's static-values array). This prints, for every address where the two libraries differ, the patcher name and
both values (as float, and as an instruction when llvm-objdump is installed).

Usage: python3 tools/lib_patch_values.py classes4.dex libA.so libB.so [--all]
Same addresses landing on the same kind of code / data in both libs = the patcher works on that lib (checked for
J0qZ96x_2 on 2026-12-15; X96_377 also read the values back from the running process).
"""
import struct, subprocess, sys, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'dex'))
from dex import Dex, uleb   # noqa: E402


def adr_fields(dex_path):
    d = Dex(dex_path); b = d.b; u = lambda o: struct.unpack_from('<I', b, o)[0]
    for i in range(u(0x60)):
        o = u(0x64) + 32 * i
        if d.types[u(o)] == 'Lcom/RamPatcher$1;': cd, sv = u(o + 24), u(o + 28); break
    else: raise SystemExit('Lcom/RamPatcher$1; not in ' + dex_path)
    p = cd; sf, p = uleb(b, p); _, p = uleb(b, p); _, p = uleb(b, p); _, p = uleb(b, p)
    fids, fi = [], 0
    for _ in range(sf):
        dd, p = uleb(b, p); fi += dd; _, p = uleb(b, p); fids.append(fi)
    cnt, p = uleb(b, sv); out = {}
    for k in range(cnt):
        h = b[p]; p += 1; t, a = h & 31, h >> 5
        if t in (0x1e, 0x1f): continue
        v = int.from_bytes(b[p:p + a + 1], 'little'); p += a + 1
        name = d.fields[fids[k]][2]
        if name.startswith('adr_') and t == 4: out[name[4:]] = v
    return out


def segments(blob):
    eph, = struct.unpack_from('<Q', blob, 0x20); n, = struct.unpack_from('<H', blob, 0x38); segs = []
    for i in range(n):
        t, fl, off, va, pa, fs, ms, al = struct.unpack_from('<IIQQQQQQ', blob, eph + 56 * i)
        if t == 1: segs.append((va, off, fs))
    return lambda va: next((o + va - v for v, o, fs in segs if v <= va < v + fs), None)


def insn(path, a):
    if not shutil.which('llvm-objdump'): return ''
    r = subprocess.run(['llvm-objdump', '-d', '--start-address=%d' % a, '--stop-address=%d' % (a + 4), path],
                       capture_output=True, text=True).stdout
    line = [x for x in r.splitlines() if x.strip().startswith('%x:' % a)]
    return line[0].split('\t', 2)[-1].strip() if line else '(data)'


def main(argv):
    if len(argv) < 3: print(__doc__); return 2
    adr = adr_fields(argv[0]); A, B = Path(argv[1]).read_bytes(), Path(argv[2]).read_bytes()
    fa, fb = segments(A), segments(B); show_all = '--all' in argv; n = 0
    for name, a in sorted(adr.items(), key=lambda x: x[1]):
        oa, ob = fa(a), fb(a)
        if oa is None or ob is None: continue
        if A[oa:oa + 4] == B[ob:ob + 4] and not show_all: continue
        n += 1
        f1, f2 = struct.unpack_from('<f', A, oa)[0], struct.unpack_from('<f', B, ob)[0]
        print('%-45s %#10x  A: %-38s B: %-38s (float %g -> %g)' % (name, a, insn(argv[1], a), insn(argv[2], a), f1, f2))
    print(n, 'addresses', '' if show_all else 'differ')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
