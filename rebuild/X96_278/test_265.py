#!/usr/bin/env python3
"""X96_265: every try range in the helper DEX must be non-empty and inside its method, and every handler address must
point inside the method (264 shipped probe161 with an empty try range -> ART VerifyError for the whole class).
Also re-runs test_264 on this DEX. Usage: python3 test_265.py [classes5_265.dex]"""
import struct, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
dexp = sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_265.dex')
def uleb(b, p):
    r = s = 0
    while True:
        x = b[p]; p += 1; r |= (x & 0x7f) << s; s += 7
        if x < 0x80: return r, p
def sleb(b, p):
    r = s = 0
    while True:
        x = b[p]; p += 1; r |= (x & 0x7f) << s; s += 7
        if x < 0x80:
            if x & 0x40: r -= 1 << s
            return r, p
d = Dex(dexp); b = d.b; bad = []; ntry = 0
for mi, co in d.code.items():
    (regs, ins, outs, tries), w = d.insns(mi)
    if not tries: continue
    size = len(w); t = co + 16 + size * 2
    if size % 2: t += 2
    hbase = t + tries * 8
    for k in range(tries):
        start, cnt, hoff = struct.unpack_from('<IHH', b, t + 8 * k); ntry += 1
        if cnt == 0 or start + cnt > size: bad.append((d.mname(mi), 'range', start, cnt, size)); continue
        n, p = sleb(b, hbase + hoff)
        for _ in range(abs(n)):
            _, p = uleb(b, p); addr, p = uleb(b, p)
            if addr >= size: bad.append((d.mname(mi), 'handler', addr, size))
        if n <= 0:
            addr, p = uleb(b, p)
            if addr >= size: bad.append((d.mname(mi), 'catch-all', addr, size))
for x in bad: print('BAD', x)
assert not bad, '%d bad try entries' % len(bad)
print('PASS %d try ranges in %d methods: all non-empty, inside their method, handlers inside' % (ntry, len(d.code)))
r = subprocess.run([sys.executable, str(here / 'test_264.py'), dexp], capture_output=True, text=True)
print(r.stdout.strip().splitlines()[-1]); assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
print('X96_265 checks PASS')
