#!/usr/bin/env python3
"""X96_230 = X96_229 + main camera ZSL exposure offset by scene light (helper_gen.py; vf_gen.py unchanged).
Owner 23:10 'I feel main ZSL is too bright, tele is spot on'; 23:16 after a slider test on the main camera
(EV 0 / -0.33 / -0.83, log e62199c9): 'Maybe -0.7 would be ok, and in daylight -0.2, but just where there is light,
when there is no light, to start the same'.
GCam's own exposure slider value (AeShotParams.g(F) -> acquire.apply, the X96_076 site; its old -1.0 EV is still off)
gets an offset on the main camera (X96ID 3), 50 MP mode, ZSL only (not HDR+e), from the viewfinder meter
T = exposure time (ns) x ISO (X96VET x X96VISO), log10 scale:
  T <= 1e9 (daylight, 10 ms @ ISO 100)  -0.2
  1e9 .. 1e10                           ramp -0.2 -> -0.7
  1e10 .. 1.2e11 (lit night scenes)     -0.7   (slider test 2e10, lit street 23:01 9.8e10)
  1.2e11 .. 3.5e11                      ramp -0.7 -> 0 (log scale; 2e11 -> -0.35)
  >= 3.5e11 (no light)                  0 (unchanged; darkest main shots in the logs 2.4e11 .. 6.4e11)
Same path as the slider: viewfinder and shot follow it. The mapping is continuous, so the viewfinder AE following the
offset cannot flip it back and forth. Tele, UW, front and HDR+e unchanged. Log 'X96_230 main ZSL EV offset' when the
offset changes by 0.01. x96_mainev230_off.txt = 229 behaviour."""
import hashlib, struct, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_230' in src: sys.exit('already patched for 230')
assert hashlib.sha256(src.encode()).hexdigest().startswith('b713f57978ec'), 'expected the exact X96_225 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:120])
    src = src.replace(old, new)

def dw(r, v):
    u = struct.unpack('<4H', struct.pack('<d', v)); return "a.raw(0x18 | %d << 8, %d, %d, %d, %d)" % ((r,) + u)
def fl(r, v):
    u = struct.unpack('<2H', struct.pack('<f', v)); return "a.raw(0x14 | %d << 8, %d, %d)" % ((r,) + u)
CMP = "a.raw(0x30 | 4 << 8, 0 | 2 << 8)"   # cmpg-double v4, v0, v2

# ev230(J)F: offset from T (v6:v7)
rep("    # X96_200: he200(): HDR+E flag stored at the burst start (X96HE200), else live he()\n",
    "    # X96_230: ev230(T) -> main ZSL EV offset from the viewfinder meter T = ET ns x ISO (log10 piecewise linear)\n"
    "    a = A(); a.raw(0x86 | 0 << 8 | 6 << 12); a.inv(0x71, g.M('Ljava/lang/Math;', 'log10', '(D)D'), [0, 1]); a.mrw(0)\n"
    "    " + dw(2, 9.0) + "; " + CMP + "; a.b21(0x3c, 4, 'a1'); " + fl(4, -0.2) + "; a.raw(0x0f | 4 << 8)\n"
    "    a.L('a1'); " + dw(2, 10.0) + "; " + CMP + "; a.b21(0x3b, 4, 'a2')\n"
    "    " + dw(2, -0.5) + "; a.raw(0xad | 2 << 8, 2 | 0 << 8); " + dw(4, 4.3) + "; a.raw(0xab | 2 << 8, 2 | 4 << 8); a.raw(0x8c | 4 << 8 | 2 << 12); a.raw(0x0f | 4 << 8)\n"
    "    a.L('a2'); " + dw(2, 11.079181246047625) + "; " + CMP + "; a.b21(0x3c, 4, 'a3'); " + fl(4, -0.7) + "; a.raw(0x0f | 4 << 8)\n"
    "    a.L('a3'); " + dw(2, 11.544068044350276) + "; " + CMP + "; a.b21(0x3b, 4, 'z')\n"
    "    " + dw(2, 1.505742908931318) + "; a.raw(0xad | 2 << 8, 2 | 0 << 8); " + dw(4, -17.382398598001053) + "; a.raw(0xab | 2 << 8, 2 | 4 << 8); a.raw(0x8c | 4 << 8 | 2 << 12); a.raw(0x0f | 4 << 8)\n"
    "    a.L('z'); a.c4(4, 0); a.raw(0x0f | 4 << 8); code_ev230 = (8, 2, 2, a.done())\n"
    "    # X96_200: he200(): HDR+E flag stored at the burst start (X96HE200), else live he()\n")
rep("('he200','()Z',0x9,code_he200),", "('he200','()Z',0x9,code_he200), ('ev230','(J)F',0x9,code_ev230),")

# the AeShotParams.g(F) site in apply(): v12 this, v13 AeShotParams, v14 Float ev; temps v0..v10 (v11 is the handler's StringBuilder)
rep("    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(8); a.b21(0x38, 8, 'aer'); a.go('aer')   # X96_076: no EV offset in HDR+e   # X96_076: EV offset only in 50 MP mode\n",
    "    # X96_230: main camera ZSL EV offset by scene light (the X96_076 -1.0 below stays off)\n"
    "    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8); a.b21(0x39, 8, 'aer')\n"
    "    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'aer')\n"
    "    a.cs(6, S('3')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.cs(6, S('x96_mainev230_off.txt')); a.inv(0x71, flag154, [6]); a.mr(8); a.b21(0x39, 8, 'aer')\n"
    "    a.cs(6, S('X96VET')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.iof(8, 7, tLNG); a.b21(0x38, 8, 'aer')\n"
    "    a.t21(0x1f, 7, tLNG); a.inv(0x6e, llv, [7]); a.mrw(0)\n"
    "    a.cs(6, S('X96VISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.iof(8, 7, tINTc); a.b21(0x38, 8, 'aer')\n"
    "    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8); a.raw(0x81 | 2 << 8 | 8 << 12); a.raw(0x9d | 0 << 8, 0 | 2 << 8)   # v0:v1 = T\n"
    "    a.raw(0x16 | 2 << 8, 0); a.raw(0x31 | 8 << 8, 0 | 2 << 8); a.b21(0x3d, 8, 'aer')   # T <= 0: no meter\n"
    "    a.inv(0x71, g.M(ME, 'ev230', '(J)F'), [0, 1]); a.mr(9)\n"
    "    a.t21(0x1f, 14, tFLT); a.inv(0x6e, fltv, [14]); a.mr(8); a.raw(0xa6 | 10 << 8, 8 | 9 << 8)\n"
    "    a.inv(0x71, g.M(FLTc, 'valueOf', '(F)' + FLTc), [10]); a.mro(14)\n"
    "    a.raw(0x15 | 8 << 8, 0x42c8); a.raw(0xa8 | 8 << 8, 8 | 9 << 8); a.inv(0x71, g.M('Ljava/lang/Math;', 'round', '(F)I'), [8]); a.mr(8)\n"
    "    a.inv(0x71, g.M(INT, 'valueOf', '(I)' + INT), [8]); a.mro(8)\n"
    "    a.cs(6, S('X96EV230')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.inv(0x6e, oeq, [8, 7]); a.mr(4); a.b21(0x39, 4, 'aer'); a.inv(0x72, mput, [5, 6, 8])\n"
    "    a.t21(0x22, 7, tSB); a.inv(0x70, sbi, [7]); app(a, 7, 6, 'X96_230 main ZSL EV offset x100='); a.inv(0x6e, sbo, [7, 8])\n"
    "    app(a, 7, 6, ' viewfinder TET='); a.inv(0x6e, sbj, [7, 0, 1]); app(a, 7, 6, ' ns*ISO, shot EV='); a.inv(0x6e, sbo, [7, 14])\n"
    "    a.inv(0x6e, sbt, [7]); a.mro(7); a.inv(0x71, lg, [7])\n"
    "    a.go('aer')\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
