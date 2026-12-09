#!/usr/bin/env python3
"""X96_280 helper part. Owner 14:53 (log ee84dcea): 279 confirmed (switch off -> offset back to -0.5, camera restart,
next shot at -0.5; on -> -1.5 with a lamp), "it's ok I would say... But shouldn't it work on HDR+e also?"
The 230/231 EV curve skips HDR+e (he() -> no offset), so 278 never ran there. Now in HDR+e: no curve (offset 0, as
before), but ev278 still applies its -1.0 EV while a clipped light source is in the viewfinder; with no lamp (or the
switch off) HDR+e stays untouched. The usual 'X96_230/231 ZSL EV offset' line is logged (viewfinder TET 0 = HDR+e)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_280' in src: sys.exit('already patched for 280')
assert hashlib.sha256(src.encode()).hexdigest().startswith('7cb668e1db76'), 'expected the exact X96_279 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8); a.b21(0x39, 8, 'aer')\n",
    "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8); a.b21(0x38, 8, 'nhe280')\n"
    "    # X96_280: HDR+e - no curve, only 278's highlight priority (rear main 3 / tele 5)\n"
    "    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'aer')\n"
    "    a.cs(6, S('3')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'he280')\n"
    "    a.cs(6, S('5')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.L('he280'); a.raw(0x16 | 0 << 8, 0); a.c4(9, 0); a.inv(0x71, g.M(ME, 'ev278', '(F)F'), [9]); a.mr(9); a.c4(8, 0); a.raw(0x2d | 8 << 8, 9 | 8 << 8); a.b21(0x38, 8, 'aer'); a.go('cv280')   # cmpl-float vs 0\n"
    "    a.L('nhe280')\n")
rep("    a.inv(0x71, g.M(ME, 'ev278', '(F)F'), [9]); a.mr(9)   # X96_278: highlight priority\n",
    "    a.inv(0x71, g.M(ME, 'ev278', '(F)F'), [9]); a.mr(9)   # X96_278: highlight priority\n    a.L('cv280')\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
