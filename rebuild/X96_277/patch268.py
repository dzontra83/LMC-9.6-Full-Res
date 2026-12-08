#!/usr/bin/env python3
"""X96_268 helper part (native: tbin/tint268.h in libtbin's rgb_run). Owner 23:15: the green tint of the dark pictures is
also on every shot with light sources (the 247-250 WB shift only runs in really dark frames without a light source).
The final-RGB call N.y gets bit 8 of its strength argument (green tint removal on the near-neutral areas, warmth kept)
unless Download/x96_tint268_off.txt exists; the X96_123 log line gets 'X96_268 tint x1000=' (N.t(): ln green removed x1000,
0 = not applied)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_268' in src: sys.exit('already patched for 268')
assert hashlib.sha256(src.encode()).hexdigest().startswith('886f934d8f82'), 'expected the exact X96_267 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("    a.c16(11, DFS)\n    a.invr(0x77, g.M(NCL, 'y', '(JIIIIIII)I'), 3, 9); a.mr(0)\n",
    "    a.c16(11, DFS)\n"
    "    a.cs(2, S('x96_tint268_off.txt')); a.inv(0x71, flag154, [2]); a.mr(2); a.b21(0x39, 2, 'nt268'); a.raw(0xd6 | 11 << 8 | 11 << 12, 256); a.L('nt268')   # X96_268\n"
    "    a.invr(0x77, g.M(NCL, 'y', '(JIIIIIII)I'), 3, 9); a.mr(0)\n")
rep("    app(a, 1, 2, ' | highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(0); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0])\n",
    "    app(a, 1, 2, ' | highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(0); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0])\n"
    "    app(a, 1, 2, ' | X96_268 tint x1000='); a.inv(0x71, g.M(NCL, 't', '()I'), []); a.mr(0); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0])   # X96_268\n")
rep("('x', '(JIIIIJIIIIII)I', 0x109, None),", "('x', '(JIIIIJIIIIII)I', 0x109, None), ('t', '()I', 0x109, None),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
