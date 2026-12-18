#!/usr/bin/env python3
"""X96_277 helper part. Owner 14:06 (screenshot of the Experimental list): keep only 'Auto white balance in dark scenes
(250)' and 'RAW dump to Download (214)'. The other switches leave the list; their Download txt files still work. Old
app ticks of removed switches are ignored (marker153 reads the pref only for the two listed switches)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_277' in src: sys.exit('already patched for 277')
assert hashlib.sha256(src.encode()).hexdigest().startswith('0e30959886bf'), 'expected the exact X96_276 helper_gen.py'
i = src.index('    EXP275 = ['); j = src.index(']\n', src.index("('x96_rawdump214_on.txt'", i)) + 2
src = src[:i] + ("    EXP275 = [('x96_wb250_auto.txt', 'Auto white balance in dark scenes (250)'),   # X96_277: list trimmed\n"
                 "              ('x96_rawdump214_on.txt', 'RAW dump to Download (214)')]\n") + src[j:]
old = "    a.L('t2'); a.cs(1,S('x96x_'));"
assert src.count(old) == 1
src = src.replace(old, "    for nm_ in ('x96_wb250_auto.txt', 'x96_rawdump214_on.txt'): a.cs(1,S(nm_)); a.inv(0x6e,g.M(STR,'equals','('+OBJ+')Z'),[1,5]); a.mr(0); a.b21(0x39,0,'t2')   # X96_277: app prefs only for listed switches\n    a.go('t3')\n" + old)
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
