#!/usr/bin/env python3
"""X96_237 = X96_236 + no ZSL EV offset (230 / 231) while GCam's manual shutter is set (helper_gen.py only).
Owner 11:00: 'Does it make sense to remove -ev in custom ss/iso mode?' - with a manual shutter the brightness is the
user's choice; the scene-light offset (-0.2 .. -0.7 main, -0.1 .. -0.3 tele) stays out (EXIF of the 10:56 / 10:58
manual 1/8 s shots: -0.67). Manual shutter = Properties X96MANUALNS (X96_144: GCam Pro shutter slider above 100 ms).
x96_manualev237_keep.txt keeps the offset in manual shots (236 behaviour)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_237' in src: sys.exit('already patched for 237')
assert hashlib.sha256(src.encode()).hexdigest().startswith('2dab32fc'), 'expected the exact X96_236 helper_gen.py'
a = "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8); a.b21(0x39, 8, 'aer')\n    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID'))"
assert src.count(a) == 1
src = src.replace(a, "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8); a.b21(0x39, 8, 'aer')\n"
    "    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96MANUALNS')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'nm237')   # X96_237: manual shutter -> no offset\n"
    "    a.cs(6, S('x96_manualev237_keep.txt')); a.inv(0x71, flag154, [6]); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.L('nm237')\n"
    "    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID'))", 1)
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
