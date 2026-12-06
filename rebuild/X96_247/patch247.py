#!/usr/bin/env python3
"""X96_247 = X96_246 + white-balance shift towards neutral (helper part; native: x247_cast + wbc uniform in x242_nr.glsl).
crg212: x96_wb247_on.txt -> flags |= 50 << 16 (half way to neutral), x96_wb247_strong.txt -> 80 << 16; GPU path only
(x96_gpunr242_off.txt turns it off too). GPU_NR log line gets n(18..21): shift x100, cast (B-Y)/Y (R-Y)/Y x1000, share."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_247' in src: sys.exit('already patched for 247')
assert hashlib.sha256(src.encode()).hexdigest().startswith('57d43cde'), 'expected the exact X96_245 / 246 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("""    a.cs(9,S('x96_neutral244_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'nt1244'); a.raw(0xde|8<<8,8|64<<8); a.go('nogpu242')
""", """    # X96_247: white balance towards neutral for the measured cast (bits 16-23 = shift x100), strong 80 before on 50
    a.cs(9,S('x96_wb247_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb1247'); a.raw(0x15|9<<8,80); a.raw(0xb6|8<<8|9<<12); a.go('wb2247')
    a.L('wb1247'); a.cs(9,S('x96_wb247_on.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'wb2247'); a.raw(0x15|9<<8,50); a.raw(0xb6|8<<8|9<<12)
    a.L('wb2247')
    a.cs(9,S('x96_neutral244_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'nt1244'); a.raw(0xde|8<<8,8|64<<8); a.go('nogpu242')
""")
rep("GL-error neutral-pull x100 (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,18);",
    "GL-error neutral-pull x100 | X96_247 WB shift x100, cast (B-Y)/Y (R-Y)/Y x1000, share x1000 (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,22);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
