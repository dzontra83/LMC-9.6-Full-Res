#!/usr/bin/env python3
"""X96_229 = X96_227 vf_gen.py + no dark mode on the tele (camera 5): stock GCam AF in the dark.
Owner 18:26 (log 1d12ac72, 228): 'Still shit, I had to tap 2 times ... can we do stock like AF for tele on the Dark,
without any changes'. 228's centre sweep is dropped (227 base). On the tele the X96_136 dark gate never opens (m stays
0): no AF mode / region / AE lock overrides and no re-sends, GCam's continuous-picture + tap AF only. The AF_VF log
stays. Main / UW unchanged (227). The X96_152 bright-scene AF experiment is already off on the tele (log:
'AF experiment=PICTURE/original (marker or other camera)'). x96_tele_dark229_on.txt = dark mode on the tele again."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'vf_gen.py'); src = p.read_text()
if 'X96_229' in src: sys.exit('already patched for 229')
assert hashlib.sha256(src.encode()).hexdigest().startswith('83e3d4206f2e'), 'expected the exact 227 vf_gen.py'
old = "    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('dark on: continuous-video AF, centre AF / AE regions')); a.go('gx')\n"
assert src.count(old) == 1
src = src.replace(old,
    "    # X96_229: tele (X96CAM 5) -> no dark mode, stock GCam AF (x96_tele_dark229_on.txt = dark mode on the tele)\n"
    "    a.inv(0x71, getp, []); a.mro(0); a.cs(13, S('X96CAM')); a.inv(0x72, mget, [0, 13]); a.mro(0)\n"
    "    a.cs(13, S('5')); a.inv(0x6e, oeq, [13, 0]); a.mr(13); a.b21(0x38, 13, 'ntl')\n"
    "    a.cs(0, S('x96_tele_dark229_on.txt')); a.inv(0x71, g.M(ME, 'flag154', '(' + STR + ')Z'), [0]); a.mr(13); a.b21(0x38, 13, 'gx')\n"
    "    a.L('ntl')\n" + old)
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
