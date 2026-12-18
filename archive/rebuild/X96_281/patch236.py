#!/usr/bin/env python3
"""X96_236 = X96_235 + GR1 quad Sabre merge: half-cell read of GCam's rejection / flow / covariance maps and the 219
colour fit only for fully trusted frames (native x217gl.c / x217_merge.glsl; ideas credit MSL 2.55 / 2.70, own code).
Owner: GR1 sawtooth on horizontal edges (period 4 px, 6-33 % vs 2-5 %) in long manual exposures / wind.
Java (this patch): sq217 passes two more mode bits to the native s(): 4 = fit gate off (x96_gr1fitgate236_off.txt),
8 = half-cell shift off (x96_gr1halfcell236_off.txt); the GR1 SABRE_QUAD line gets mainEdits236 / flags236.
Shaders are rewritten when GCam compiles them (once per app start): restart the app after changing a marker."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_236' in src: sys.exit('already patched for 236')
assert hashlib.sha256(src.encode()).hexdigest().startswith('f4e4449f'), 'expected the exact X96_235 helper_gen.py'
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (src.count(a), a[:90]); src = src.replace(a, b)
rep("    a.L('nf'); a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc\n",
    "    a.L('nf'); a.cs(0,S('x96_gr1fitgate236_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'g236'); a.raw(0xde|1<<8,1|4<<8)   # X96_236\n"
    "    a.L('g236'); a.cs(0,S('x96_gr1halfcell236_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'h236'); a.raw(0xde|1<<8,1|8<<8)\n"
    "    a.L('h236'); a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc\n")
rep("(' granted=',22),(' hadPrio=',23),(' rc=',21)):",
    "(' granted=',22),(' hadPrio=',23),(' rc=',21),(' | X96_236 mainEdits236=',24),(' flags236=',25)):")
rep("' mode='); a.inv(0x6e,sbI,[0,1])\n    app(a,0,4,' (rc 1 installed on GCam glShaderSource / glCompileShader; mode 1 on, 2 force QUAD_BAYER, 0 off)')",
    "' mode='); a.inv(0x6e,sbI,[0,1])\n    app(a,0,4,' (rc 1 installed on GCam glShaderSource / glCompileShader; mode 1 on, 2 force QUAD_BAYER, 4 X96_236 fit gate off, 8 X96_236 half-cell off, 0 off)')")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
