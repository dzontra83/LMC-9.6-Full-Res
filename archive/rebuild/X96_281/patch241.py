#!/usr/bin/env python3
"""X96_241 = X96_240 with GCam's own guide tensor as the GR1 default (helper_gen.py only).
Owner 15:42-15:47 marker set (log ea15f0e2): GR1 row streaks and softness disappear only with our guide rewrite off
(streak index 1.67 -> 1.00, lace detail clearly sharper); our merge with GCam's guide is clean. Our quad plane-fit guide
is isotropic on Mesa with the phone's exact shader blocks and uniforms, so the fault is phone-side (Mali; our guide is
the only Sabre shader with dynamically indexed local arrays). Now: s(mode) bit 4 (guide rewrite off) is set unless
x96_gr1guide241_on.txt (our quad guide back, for tests). Other 240 markers / capture unchanged."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_241' in src: sys.exit('already patched for 241')
assert hashlib.sha256(src.encode()).hexdigest().startswith('c687aee2'), 'expected the exact X96_240 helper_gen.py'
a = "    a.cs(0,S('x96_gr1guide240_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'m240_0'); a.raw(0xd6|1<<8|1<<12,16); a.L('m240_0')\n"
assert src.count(a) == 1
src = src.replace(a, "    # X96_241: GCam's guide by default (bit 16); x96_gr1guide241_on.txt = our quad guide\n"
                     "    a.cs(0,S('x96_gr1guide241_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'m240_0'); a.raw(0xd6|1<<8|1<<12,16); a.L('m240_0')\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
