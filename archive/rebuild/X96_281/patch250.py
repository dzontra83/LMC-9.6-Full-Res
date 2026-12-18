#!/usr/bin/env python3
"""X96_250 = X96_249 + the local white balance at strong (1.0) by default in really low light (helper part; native: flag 128 =
automatic, skipped when the frame holds a light source). crg212 with no WB marker: viewfinder ISO >= 3200 -> flags |= 100 << 16
| 128. x96_wb247_off.txt: none. x96_wb247_strong.txt / _on.txt: 100 / 70 at any ISO, without the light-source gate (as 248).
GPU_NR log line gets n(23): share of samples with luma >= 200, x10000."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_250' in src: sys.exit('already patched for 250')
assert hashlib.sha256(src.encode()).hexdigest().startswith('e1e95b1f'), 'expected the exact X96_248 / 249 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("""    a.cs(9,S('x96_wb247_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb1247');""",
"""    # X96_250: x96_wb247_off.txt -> none; no marker -> 100 | 128 (automatic: native skips it with a light source in the frame)
    #   when the viewfinder ISO (v12) >= 3200
    a.cs(9,S('x96_wb247_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'wb2247')
    a.cs(9,S('x96_wb247_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb1247');""")
rep("""a.b21(0x38,9,'wb2247'); a.raw(0x15|9<<8,70); a.raw(0xb6|8<<8|9<<12)
    a.L('wb2247')""", """a.b21(0x38,9,'wb3250'); a.raw(0x15|9<<8,70); a.raw(0xb6|8<<8|9<<12); a.go('wb2247')
    a.L('wb3250'); a.c16(9,3200); a.b22(0x34,12,9,'wb2247'); a.raw(0x15|9<<8,100); a.raw(0xb6|8<<8|9<<12); a.raw(0xd6|8<<8|8<<12,128)
    a.L('wb2247')""")
rep("share x1000, tiles (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,23);",
    "share x1000, tiles | X96_250 luma >= 200 share x10000 (auto WB off above 5) (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,24);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
