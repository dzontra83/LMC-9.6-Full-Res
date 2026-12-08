#!/usr/bin/env python3
"""X96_270 helper part (native: tbin/finish.h, ER black estimate off by default).
269 logs (owner 06:49): the 50 MP frame's COLOR_CORRECTION_TRANSFORM is the identity, while the 12 MP frame of the same
moment has the real camera matrix ([163 -29 -5; -24 147 5; -5 -91 224] / 128); gains are equal. Since X96_153 the
wrapper handed GCam the 50 MP result's transform. Now COLOR_CORRECTION_TRANSFORM comes from the original 12 MP frame
(Download/x96_ccm270_off.txt -> the 50 MP frame's own, as before)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_270' in src: sys.exit('already patched for 270')
assert hashlib.sha256(src.encode()).hexdigest().startswith('1d11876b033e'), 'expected the exact X96_269 helper_gen.py'
old = "    a=A(); a.L('t0'); a.b21(0x38,5,'fallback')\n"
assert src.count(old) == 1
src = src.replace(old, old +
    "    a.raw(0x62|0<<8,g.Fd(C153,'COLOR_CORRECTION_TRANSFORM',CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x38,1,'ccm270')   # X96_270\n"
    "    a.cs(0,S('x96_ccm270_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'fallback'); a.L('ccm270')   # X96_270: 12 MP frame's matrix\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
