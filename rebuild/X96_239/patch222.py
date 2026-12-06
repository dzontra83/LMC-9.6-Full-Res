#!/usr/bin/env python3
"""X96_222 = X96_221 with frame counts taken from LMC's settings in GR1 and GR3.
Owner 15:50: 'I want to follow LMC request, nothing hard coded' / 'see about ZSL 30f, also to control from LMC'.
- X96_076 HDR+e payload: GR3 / GR1 use LMC's HDR+e frames setting (was forced to 30 in 221), limited to 30 because
  the 50 MP ImageReader holds 32 images. ER / SR unchanged (LMC's setting, max 25). x96_gr30f221_off.txt is gone.
- X96_222 ZSL in GR3 / GR1: LMC's ZSL frames setting (Lmod/add;->setZSLFrames) is read at the burst start. If it is
  above the initial burst (20), the shot gets (ZSL - initial + 2) paced 50 MP captures, at most 32 - initial, and
  the X96_199 rule (ZSL paces only to replace lost frames) is lifted for that shot (X96ZP222). Before, GCam asked
  for frames 21.. and waited 3 s each, then got 12 MP frames, and the stuck shot kept 20 reader images, which
  starved the next shot. ZSL setting <= initial: unchanged (X96_199).
  x96_zslpace222_off.txt = old behaviour."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_222' in src: sys.exit('already patched for 222')
assert hashlib.sha256(src.encode()).hexdigest().startswith('9f01932c'), 'expected the exact X96_221 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# HDR+e: LMC's setting in GR modes too, max 30
rep("    a.cs(3, S('x96_gr30f221_off.txt')); a.inv(0x71, flag154, [3]); a.mr(3); a.b21(0x39, 3, 'cap221'); a.c16(2, 30); a.go('mfk')\n",
    "    a.c16(3, 30); a.b22(0x37, 2, 3, 'mfk'); a.c16(2, 30); a.go('mfk')   # X96_222: GR -> LMC's setting, max 30 (ImageReader 32)\n")
rep("    app(a, 10, 0, ' (LMC HDR+e frames, max 25; X96_221: GR3 / GR1 30)')\n",
    "    app(a, 10, 0, ' (LMC HDR+e frames; max 25, GR3 / GR1 max 30)')\n")

# ZSL: paced captures for LMC's ZSL frames above the initial burst
rep("    a.L('trimdone157'); a.inv(0x71,ivo,[1]); a.mro(1)\n",
    "    a.L('trimdone157'); a.c4(2,0)\n"
    "    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(3); a.b21(0x39,3,'zs222')   # X96_222: ZSL only\n"
    "    a.cs(3,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[3]); a.mr(3); a.c4(5,2); a.b22(0x34,3,5,'zs222')   # GR3 / GR1\n"
    "    a.c16(5,16); a.b22(0x34,4,5,'zs222')   # not legacy 12 / long manual\n"
    "    a.cs(3,S('x96_zslpace222_off.txt')); a.inv(0x71,flag154,[3]); a.mr(3); a.b21(0x39,3,'zs222')\n"
    "    a.inv(0x71,g.M('Lmod/add;','setZSLFrames','()I'),[]); a.mr(3)\n"
    "    a.raw(0x91|5<<8,3|4<<8); a.b21(0x3d,5,'zs222')   # need = ZSL - initial; <= 0 -> X96_199 as before\n"
    "    a.raw(0xd8|5<<8,5|2<<8); a.c16(7,32); a.raw(0x91|7<<8,7|4<<8); a.b22(0x37,5,7,'zc222'); a.raw(0x01|5<<8|7<<12)   # +2 spare, max 32 - initial\n"
    "    a.L('zc222'); a.raw(0x01|1<<8|5<<12); a.c4(2,1)\n"
    "    a.t21(0x22,6,tSB); a.inv(0x70,sbi,[6]); app(a,6,7,'X96_222 ZSL frames (LMC)='); a.inv(0x6e,sbI,[6,3]); app(a,6,7,' initial='); a.inv(0x6e,sbI,[6,4]); app(a,6,7,' paced on demand='); a.inv(0x6e,sbI,[6,1]); a.inv(0x6e,sbt,[6]); a.mro(6); a.inv(0x71,lg,[6])\n"
    "    a.L('zs222'); a.inv(0x71,ivo,[2]); a.mro(2); a.cs(3,S('X96ZP222')); a.inv(0x72,mput,[9,3,2])\n"
    "    a.inv(0x71,ivo,[1]); a.mro(1)\n")
rep("    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')\n",
    "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')\n"
    "    a.cs(5, S('X96ZP222')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.b21(0x38, 10, 'nz222'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(2); a.b21(0x39, 2, 'pace199'); a.L('nz222')   # X96_222: GCam's ZSL count above the initial burst\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
