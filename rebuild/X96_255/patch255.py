#!/usr/bin/env python3
"""X96_255 helper part (owner 15:41: "1 yes, on all modes, and do 2"):
1. The 254 longer-shutter rule (main camera ZSL: ET up to 33.3 ms, ISO down to 50, same ET x ISO) now applies in every
   50 MP mode (ER, SR, GR3, GR1), not only GR1: the quick_save check is gone. Main camera only (tele unchanged), no manual
   shutter, x96_zslslow254_off.txt still turns it off. Log: 'X96_255 main ZSL longer shutter ...'.
2. The X96_242 night-NR log line reads 9 more values from n(): n(24) (rc again) and n(25..32) = the new stage timings
   (ms): noise floors, context, low-res upload, a-trous + sigma + WB grid, strips total, upload, GPU wait, write-back."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_255' in src: sys.exit('already patched for 255')
assert hashlib.sha256(src.encode()).hexdigest().startswith('a5c3bb3d2eb8'), 'expected the exact X96_254 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("        a.cs(4,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[4]); a.mr(4); a.c4(5,3); a.b22(0x33,4,5,'keep')   # GR1\n",
    "        # X96_255: every 50 MP mode (was GR1 only)\n")
rep("app(a,3,4,'X96_254 GR1 ZSL longer shutter ET=')", "app(a,3,4,'X96_255 main ZSL longer shutter ET=')")
rep("(auto WB off above 5) (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,24);",
    "(auto WB off above 5) | rc again | X96_255 ms: floors context low-res-upload a-trous+sigma+grid strips (upload wait write-back) (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,33);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
