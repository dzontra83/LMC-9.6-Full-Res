#!/usr/bin/env python3
"""X96_221 = X96_219 rev 2 + 30-frame HDR+e in GR1 and GR3 (test).
Owner 15:13: 'Can we try 30f?' ... 'But only for GR1 and GR3'. (X96_220, GR1 without the Sabre MTK fix, gave black
pictures and is not included.)
- X96_076 max payload frames in 50 MP HDR+e: GR3 / GR1 (quick_save >= 2) -> 30 frames, whatever LMC's HDR+e frames
  setting is; ER / SR unchanged (LMC's setting, max 25). x96_gr30f221_off.txt = GR back to LMC's setting (max 25).
  Long manual shutter keeps its 6 frames (X96_145 runs after).
- X96_157 TRIM: plans 26..30 now get a burst of plan + 2 (30 -> 32 = the 50 MP ImageReader's 32 images); up to 25
  stays plan + 3. Before, a plan above 25 kept the 20 + 8 = 28 burst, two short of a 30-frame plan.
- Memory: 30 RAW16 50 MP frames are ~3 GB of buffers (20 frames ~2 GB)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_221' in src: sys.exit('already patched for 221')
assert hashlib.sha256(src.encode()).hexdigest() == '5406eb1c1e29accf206f534e9b22fb0f3c2d9e4e46a947467e709b16b4d698bf', 'expected the exact X96_219 rev 2 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

rep("    a.c16(3, 25); a.b22(0x37, 2, 3, 'mfk'); a.c16(2, 25)\n    a.L('mfk')\n",
    "    a.cs(3, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [3]); a.mr(3); a.c4(1, 2); a.b22(0x34, 3, 1, 'cap221')   # X96_221: GR3 / GR1 -> 30\n"
    "    a.cs(3, S('x96_gr30f221_off.txt')); a.inv(0x71, flag154, [3]); a.mr(3); a.b21(0x39, 3, 'cap221'); a.c16(2, 30); a.go('mfk')\n"
    "    a.L('cap221'); a.c16(3, 25); a.b22(0x37, 2, 3, 'mfk'); a.c16(2, 25)\n    a.L('mfk')\n")
rep("    app(a, 10, 0, ' (LMC HDR+e frames, max 25)')\n",
    "    app(a, 10, 0, ' (LMC HDR+e frames, max 25; X96_221: GR3 / GR1 30)')\n")
rep("    a.raw(0x16|2<<8,25); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3c,5,'trimdone157')\n",
    "    a.raw(0x16|2<<8,30); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3c,5,'trimdone157')   # X96_221: plans up to 30 get plan + 3\n")
rep("    a.raw(0x84|3<<8|6<<12); a.raw(0xd8|1<<8,3|0xef<<8)  # plan+3-20 = plan-17\n",
    "    a.raw(0x84|3<<8|6<<12); a.raw(0xd8|1<<8,3|0xef<<8)  # plan+3-20 = plan-17\n"
    "    a.raw(0x16|2<<8,25); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3d,5,'tr221'); a.raw(0xd8|1<<8,1|0xff<<8); a.L('tr221'); a.raw(0x84|3<<8|6<<12)   # X96_221: plan 26..30 -> plan+2 (ImageReader 32)\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
