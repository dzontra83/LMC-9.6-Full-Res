#!/usr/bin/env python3
"""X96_266 helper part: log the camera's stock noise profile (SENSOR_NOISE_PROFILE pairs, normalized S, O per CFA
channel) once per shot, next to the requested ISO, where the noise hook scales it (every ZSL / HDR+e branch and the
X96_211 dark-ZSL stock branch). Needed to compare the owner's measured noise (tools/analysis/noise) with what GCam is
told. Nothing else changes."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_266' in src: sys.exit('already patched for 266')
assert hashlib.sha256(src.encode()).hexdigest().startswith('fb34c86009f3'), 'expected the exact X96_265 helper_gen.py'
def prof(lab):
    return ("a.iof(1, 14, tOA); a.b21(0x38, 1, '%s'); a.raw(0x07 | 1 << 8 | 14 << 12); a.t21(0x1f, 1, tOA)   # X96_266\n" % lab +
            "a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 6, 'X96_266 stock noise profile requestedISO=')\n"
            "a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.inv(0x6e, sbo, [0, 7])\n"
            "app(a, 0, 6, ' (S, O per CFA channel, normalized to white - black): '); a.inv(0x71, ats, [1]); a.mro(1); a.inv(0x6e, sbs, [0, 1])\n"
            "a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0]); a.L('%s')\n" % lab)
def ind(s, n): return ''.join(' ' * n + l + '\n' for l in s.splitlines())
# 1. nzloop: after its once-per-shot message
old = "        a.cs(0, S(msg)); a.inv(0x71, lg, [0])\n        a.L('nzq' + sfx); a.raw(0x11 | 3 << 8)\n"
assert src.count(old) == 1
new = ("        a.cs(0, S(msg)); a.inv(0x71, lg, [0])\n" +
       ind(prof('PFLAB'), 8).replace("'PFLAB'", "'pf266' + sfx") +
       "        a.L('nzq' + sfx); a.raw(0x11 | 3 << 8)\n")
src = src.replace(old, new)
# 2. X96_211 dark-ZSL stock branch
old = "        a.cs(0, S('X96_211 ZSL noise model stock (dark: requested ISO >= 800)')); a.inv(0x71, lg, [0]); a.go('nzr')\n"
assert src.count(old) == 1
src = src.replace(old, "        a.cs(0, S('X96_211 ZSL noise model stock (dark: requested ISO >= 800)')); a.inv(0x71, lg, [0])\n" +
                  ind(prof('pf266z'), 8) + "        a.go('nzr')\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
