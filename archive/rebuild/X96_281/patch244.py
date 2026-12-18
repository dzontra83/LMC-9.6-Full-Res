#!/usr/bin/env python3
"""X96_244 = X96_243 + neutral dark whites option (helper part; native: x242_nr.glsl neut uniform, cfa187.c flags 32/64).
crg212: x96_neutral244_on.txt -> flags |= 32 (pull 0.5), x96_neutral244_strong.txt -> flags |= 64 (0.75); only with the
GPU path (x96_gpunr242_off.txt also turns this off) and the X96_213 white point. GPU_NR log line gets n(17)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_244' in src: sys.exit('already patched for 244')
assert hashlib.sha256(src.encode()).hexdigest().startswith('dee07c93'), 'expected the exact X96_243 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("    a.L('l1242'); a.raw(0xe0|9<<8,9|8<<8); a.raw(0xb6|8<<8|9<<12); a.raw(0xde|8<<8,8|16<<8)\n",
"""    a.L('l1242'); a.raw(0xe0|9<<8,9|8<<8); a.raw(0xb6|8<<8|9<<12); a.raw(0xde|8<<8,8|16<<8)
    # X96_244: neutral dark whites (opt-in): strong 64 (0.75) before on 32 (0.5)
    a.cs(9,S('x96_neutral244_strong.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'nt1244'); a.raw(0xde|8<<8,8|64<<8); a.go('nogpu242')
    a.L('nt1244'); a.cs(9,S('x96_neutral244_on.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x38,9,'nogpu242'); a.raw(0xde|8<<8,8|32<<8)
""")
rep("ctx (1 surfaceless, 2 pbuffer) priority failed-stage GL-error (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,17);",
    "ctx (1 surfaceless, 2 pbuffer) priority failed-stage GL-error neutral-pull x100 (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,18);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
