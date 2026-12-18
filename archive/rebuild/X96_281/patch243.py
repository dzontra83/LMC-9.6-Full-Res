#!/usr/bin/env python3
"""X96_243 = X96_242 + daylight noise model for HDR+ Enhanced (helper_gen.py only, ZSLNOISE=1 branch).
HDR+e kept GCam's noise model at S x0.5 O x0.5 in every light; 50 MP ZSL uses S x0.40 O x0.25 (X96_137). Owner's
friend: 50 MP ZSL daylight shots clearly keep more bark texture than HDR+e (ER / GR3 at ISO 50 look smeared). Now HDR+e
with a requested ISO < 200 (X96RISO, frozen at fire) gets the ZSL values; x96_hdrenoise243_off.txt restores x0.5."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_243' in src: sys.exit('already patched for 243')
assert hashlib.sha256(src.encode()).hexdigest().startswith('f86fdc85'), 'expected the exact X96_242 helper_gen.py'
a = """        a.L('nzh')
        nzloop('h', (0, 0, 0, 0x3FE0), (0, 0, 0, 0x3FE0),
               'X96_131 HDR+e noise model S x0.5 O x0.5 (unchanged)')
"""
assert src.count(a) == 1
src = src.replace(a, """        a.L('nzh')
        # X96_243: HDR+e in good light (requested ISO < 200) -> the ZSL values S x0.40 O x0.25 (less GCam smoothing)
        a.cs(6, S('x96_hdrenoise243_off.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzh243')
        a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.iof(6, 7, tINTc); a.b21(0x38, 6, 'nzh243'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(7)
        a.c16(6, 200); a.b22(0x35, 7, 6, 'nzh243')
        nzloop('243', (0x999A, 0x9999, 0x9999, 0x3FD9), (0, 0, 0, 0x3FD0),
               'X96_243 HDR+e daylight noise model S x0.40 O x0.25 (ZSL values, requested ISO < 200)')
        a.go('nzr')
        a.L('nzh243')
        nzloop('h', (0, 0, 0, 0x3FE0), (0, 0, 0, 0x3FE0),
               'X96_131 HDR+e noise model S x0.5 O x0.5 (unchanged)')
""")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
